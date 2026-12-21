# Riichi Levels

A wiki, published at <https://alexeydergunov.github.io/riichi-levels>.

The pages are plain Markdown files in [`docs/`](docs/). Every push to the default
branch builds them with [MkDocs](https://www.mkdocs.org/) and the
[Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) theme and
publishes the result to GitHub Pages.

## Writing pages

| To add…       | …do this                                                                                                                                                          |
| ------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A page        | Create `docs/name.md` and start it with `# Title`. The title is what the side bar shows.                                                                          |
| A section     | Put its pages in a folder, e.g. `docs/level-1/`. The folder name becomes the section title.                                                                        |
| A picture     | Put the file in `docs/images/` and write `![Alt text](images/file.png)`. The path is relative to the page, so a page inside a folder writes `../images/file.png`.   |
| A link to a page | `[Title](other-page.md)`, also relative to the current page.                                                                                                    |

Loose pages come before folders, and both are sorted alphabetically. To order
them by hand or rename an entry, add a `nav:` section to `mkdocs.yml` and list
every page there, because pages left out of it are left out of the side bar:

```yaml
nav:
  - Home: index.md
  - Level 1:
    - Intro: level-1/intro.md
  - About: about.md
```

The home page lists every page automatically. Keep the `<!-- contents -->` line
in `docs/index.md` where the list should appear; it is filled in by
`hooks/contents.py` when the site is built.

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
refuses to publish a page with a broken link or a missing picture: open the failed
run under *Actions*, and the log names the file and the broken target.

## About the theme

Material for MkDocs is supported until 5 May 2027. Its successor
[Zensical](https://zensical.org/) builds this project from the same `mkdocs.yml`
and `docs/` folder (`pip install zensical`, then `zensical build`; add
`variant: classic` under `theme:` to keep the current look). It does not run the
hook, so the home page list would need a Zensical replacement first.
