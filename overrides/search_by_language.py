"""Give each language its own search index, so a search finds pages in the same language."""

import json
import re
from pathlib import Path

from mkdocs.plugins import event_priority

TRANSLATIONS = ("fa", "zh", "ru")  # every language except the default

# The lunr languages of each index. The plugins give all indexes the same list,
# and the Chinese and Russian rules then drop every Persian letter.
LUNR = {"en": ["en"], "fa": ["en"], "zh": ["en", "zh"], "ru": ["en", "ru"]}


@event_priority(-100)  # after the i18n and search plugins
def on_post_build(config):
    site = Path(config.site_dir)
    index_file = site / "search" / "search_index.json"
    index = json.loads(index_file.read_text(encoding="utf-8"))
    docs = index["docs"]

    def save(path, items, language):
        path.parent.mkdir(parents=True, exist_ok=True)
        data = json.dumps({**index, "config": {**index["config"], "lang": LUNR[language]}, "docs": items}, ensure_ascii=False, separators=(",", ":"))
        path.write_text(data, encoding="utf-8")

    def only(language, items):
        path = site / language / "search" / "search_index.json"
        cut = len(language) + 1
        save(path, [{**d, "location": d["location"][cut:]} for d in items], language)

    prefixes = tuple(f"{language}/" for language in TRANSLATIONS)
    save(index_file, [d for d in docs if not d["location"].startswith(prefixes)], "en")

    for language in TRANSLATIONS:
        only(language, [d for d in docs if d["location"].startswith(f"{language}/")])

        # The theme loads the index from "base": point it to /<language>/ on these pages.
        for page in (site / language).rglob("*.html"):
            depth = len(page.parent.relative_to(site / language).parts)
            base = "/".join([".."] * depth) or "."
            html = page.read_text(encoding="utf-8")
            html, found = re.subn(r'("base":\s*)"[^"]*"', rf'\1"{base}"', html, count=1)
            if not found:
                raise RuntimeError(f"No theme config in {page}: check this hook against the theme version")
            page.write_text(html, encoding="utf-8")
