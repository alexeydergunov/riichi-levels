"""Fills the table of contents on the home page from the site navigation.

`docs/index.md` contains the marker below. When the site is built, the marker is
replaced with a nested list of links to the pages in the side bar, in the same
order, leaving out the page the marker is on.
"""

import html

from jinja2 import Environment
from mkdocs.config.defaults import MkDocsConfig
from mkdocs.structure.files import Files
from mkdocs.structure.nav import Navigation, StructureItem
from mkdocs.structure.pages import Page

MARKER = "<!-- contents -->"

_nav: Navigation | None = None


def on_nav(nav: Navigation, **kwargs) -> None:
    """Remembers the side bar structure; it is built before any page is rendered."""
    global _nav
    _nav = nav


def on_env(env: Environment, *, config: MkDocsConfig, files: Files) -> Environment:
    """Runs after every page has been read and before any of them is written."""
    assert _nav is not None
    for file in files.documentation_pages():
        page = file.page
        if page is not None and page.content and MARKER in page.content:
            page.content = page.content.replace(MARKER, _list(_nav.items, page))
    return env


def _list(items: list[StructureItem], page: Page) -> str:
    """Render navigation items as a nested HTML list."""
    entries = []
    for item in items:
        title = html.escape(str(item.title))
        if item.is_section:
            children = _list(item.children, page)
            if children:
                entries.append(f"<li>{title}{children}</li>")
        elif item.is_page and item != page:
            url = item.file.url_relative_to(page.file)
            entries.append(f'<li><a href="{url}">{title}</a></li>')
        elif item.is_link:
            entries.append(f'<li><a href="{html.escape(item.url)}">{title}</a></li>')
    return f"<ul>{''.join(entries)}</ul>" if entries else ""
