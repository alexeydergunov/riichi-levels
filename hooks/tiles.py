"""Replaces tile notation in the pages with tile pictures.

A tile or a hand is written in a page as an exclamation mark followed by the
tile notation: `!1m`, `!Wh`, `!123m456pEEE`, and `!0s` for a red five. When the
site is built, every mark is replaced with one picture per tile from
`docs/images/tiles/`. The pictures are Markdown images, so MkDocs makes their
paths relative to the page and reports a missing picture the same way as for
a picture written by hand. The pictures of one mark are wrapped in a span
that keeps them on the same line: a hand is never split, while separate
marks, as in `!5m, !5m, !5m`, may end up on different lines.

A mark inside code (in backticks) is left as written. An exclamation mark
followed by something that is not tile notation is reported as an error, so
that a typo fails the strict build instead of drawing a wrong tile.
"""

import logging
import posixpath
import re

from mkdocs.structure.pages import Page

log = logging.getLogger("mkdocs")

TILES = "images/tiles"

# A mark: `!` not glued to the word before it, then digits and letters. The
# pictures produced for a valid mark start with `![`, which this never matches.
_MARK = re.compile(r"(?<![\w\\])!([0-9A-Za-z]+)")
# A tile group: a run of digits with the suit of all of them (0 is the red
# five), or a single honor.
_GROUP = re.compile(r"[0-9]+[mps]|Wh|[ESWNGR]")
# The parts of a line where a mark is not looked for: a code span, a link
# destination, or an autolink.
_SKIP = re.compile(r"(?:(`+).*?\1|\]\([^() ]*\)|<[^<>]+>)")
# The first line of a fenced code block: three or more backticks or tildes.
_FENCE = re.compile(r" *(`{3,}|~{3,})")

_SUIT_FILE = {"m": "Man", "p": "Pin", "s": "Sou"}
_HONOR_FILE = {
    "E": "Ton",
    "S": "Nan",
    "W": "Shaa",
    "N": "Pei",
    "G": "Hatsu",
    "R": "Chun",
    "Wh": "Haku",
}


def on_page_markdown(markdown: str, *, page: Page, **kwargs) -> str:
    """Expands the marks in every page, before it is converted to HTML."""
    directory = posixpath.dirname(page.file.src_uri)
    path = posixpath.relpath(TILES, directory) if directory else TILES
    lines = []
    fence = None  # the character of the fence of the block we are inside
    for number, line in enumerate(markdown.split("\n"), start=1):
        match = _FENCE.match(line)
        if fence is not None:
            if match and match[1][0] == fence:
                fence = None
        elif match:
            fence = match[1][0]
        else:
            line = _expand(line, path, page, number)
        lines.append(line)
    return "\n".join(lines)


def _expand(line: str, path: str, page: Page, number: int) -> str:
    """Expands the marks in a line outside the skipped parts."""

    def marks(text: str) -> str:
        return _MARK.sub(lambda mark: _pictures(mark[1], path, page, number), text)

    expanded = []
    end = 0
    for skip in _SKIP.finditer(line):
        expanded.append(marks(line[end : skip.start()]))
        expanded.append(skip[0])
        end = skip.end()
    expanded.append(marks(line[end:]))
    return "".join(expanded)


def _pictures(notation: str, path: str, page: Page, number: int) -> str:
    """The Markdown for the tiles of a notation, or the text as it was written."""
    tiles = _tiles(notation)
    if tiles is None:
        log.error(
            f"Doc file '{page.file.src_uri}' contains '!{notation}' on line {number}, "
            f"which is not tile notation"
        )
        return f"!{notation}"
    pictures = "".join(_picture(tile, path) for tile in tiles)
    # The span keeps the tiles of one mark on the same line (see extra.css).
    return f'<span class="tiles">{pictures}</span>'


def _tiles(notation: str) -> list[str] | None:
    """Splits a notation into tiles, in order, or returns None if it is not one."""
    groups = _GROUP.findall(notation)
    if "".join(groups) != notation:
        return None
    tiles = []
    for group in groups:
        if group[-1] in _SUIT_FILE:
            tiles += [digit + group[-1] for digit in group[:-1]]
        else:
            tiles.append(group)
    return tiles


def _picture(tile: str, path: str) -> str:
    """The Markdown for one tile picture, with the class that sets its size."""
    if tile in _HONOR_FILE:
        name = _HONOR_FILE[tile]
    else:
        name = f"{_SUIT_FILE[tile[1]]}{int(tile[0]) or 5}" + ("-Dora" if tile[0] == "0" else "")
    return f"![{tile}]({path}/{name}.svg){{.tile}}"
