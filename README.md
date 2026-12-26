# alireza0.github.io

Documentation of the [x-ui](https://github.com/alireza0/x-ui) and [s-ui](https://github.com/alireza0/s-ui) panels, in English, Persian, Chinese and Russian: <https://docs.alireza0.dev/>

Built with [MkDocs](https://www.mkdocs.org/) and [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/).

## Preview on your computer

You need Python 3.11.5 or newer.

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

Then open <http://127.0.0.1:8000/>.

## Where things are

| Path | Content |
| --- | --- |
| `content/en/` | English pages, images, styles and fonts |
| `content/fa/`, `content/zh/`, `content/ru/` | Persian, Chinese and Russian pages, with the same file names as the English ones |
| `mkdocs.yml` | Menu, menu translations, theme and plugins |
| `overrides/` | Small changes to the theme, and the hook that separates the search of each language |

## Editing

- Edit a page with the pencil icon on the site, or change the file and open a pull request.
- Change all four languages. If a translated page is missing, visitors see the English one.
- Add new pages to `nav` in `mkdocs.yml`, and its menu name to the `nav_translations` of each translated language.
- Before you open a pull request, run `mkdocs build --strict`. It reports broken links and images.

After a merge into `main`, GitHub Actions builds the site and publishes it on the `gh-pages` branch.
