# Riichi Levels

A wiki, published at <https://alexeydergunov.github.io/riichi-levels>.

The pages are plain Markdown files in [`docs/`](docs/). Every push to the default
branch builds them with [MkDocs](https://www.mkdocs.org/) and the
[Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) theme and
publishes the result to GitHub Pages.

## Writing pages

| To add…          | …do this                                                                                                                                                          |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A page           | Create `docs/name.md`, start it with `# Title`, and add the file to `nav:` in `mkdocs.yml`. The title is what the side bar shows, and `nav:` sets the order.      |
| A section        | In `nav:`, write a title and indent the pages that belong to it (see below).                                                                                      |
| A picture        | Put the file in `docs/images/` and write `![Alt text](images/file.png)`. The path is relative to the page, so a page inside a folder writes `../images/file.png`. |
| A tile or a hand | Write `!` and the tile notation: `!1m`, `!Wh`, `!0s` for a red five, `!123m456pEEE` for a hand (see below).        |
| A link to a page | `[Title](other-page.md)`, also relative to the current page.                                                                                                      |

The side bar shows the pages in the order of `nav:`. A page that is missing
from it fails the build instead of quietly dropping out of the side bar.

```yaml
nav:
  - Home: index.md
  - Level 1:            # a section: its pages are indented under a title
    - Intro: level-1/intro.md
  - About: about.md     # a title written here replaces the page's own
```

The home page lists every page automatically. Keep the `<!-- contents -->` line
in `docs/index.md` where the list should appear; it is filled in by
`hooks/contents.py` when the site is built.

A tile or a hand is written as an exclamation mark and the tile notation:
`!1m`, `!Wh`, `!0s` for a red five, `!123m456pEEE` for a hand. `hooks/tiles.py`
replaces it with one picture per tile, one and a half times as tall as the text;
the size is set in `docs/stylesheets/extra.css`. The pictures are the
[regular set](https://github.com/FluffyStuff/riichi-mahjong-tiles/tree/master/Regular)
of [riichi-mahjong-tiles](https://github.com/FluffyStuff/riichi-mahjong-tiles)
(public domain), kept in `docs/images/tiles/`. Inside code, the mark is left
as written; `!` followed by anything that is not tile notation fails the build.
The tiles of one mark always stay on the same line; separate marks can be split
between lines.

## Previewing locally

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/mkdocs serve
```

Then open <http://127.0.0.1:8000/riichi-levels/>. The preview rebuilds on every save.

## Publishing

1. Push the repository to GitHub.
2. In the repository, open *Settings → Pages* and set *Source* to **GitHub Actions**.

Every push from then on runs the workflow in `.github/workflows/pages.yml`. It
refuses to publish when a page has a broken link or a missing picture, or when a
page is missing from `nav:`: open the failed run under *Actions*, and the log
names the file and what is wrong with it.

## About the theme

Material for MkDocs is supported until 5 May 2027. Its successor
[Zensical](https://zensical.org/) builds this project from the same `mkdocs.yml`
and `docs/` folder (`pip install zensical`, then `zensical build`; add
`variant: classic` under `theme:` to keep the current look). It does not run the
hooks, so the home page list and the tile pictures would need a Zensical
replacement first.
