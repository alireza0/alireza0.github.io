"""Give each language its own search index, so Persian pages find Persian pages."""

import json
import re
from pathlib import Path

from mkdocs.plugins import event_priority


@event_priority(-100)  # after the i18n and search plugins
def on_post_build(config):
    site = Path(config.site_dir)
    index_file = site / "search" / "search_index.json"
    index = json.loads(index_file.read_text(encoding="utf-8"))
    docs = index["docs"]

    def save(path, items):
        path.parent.mkdir(parents=True, exist_ok=True)
        data = json.dumps({**index, "docs": items}, ensure_ascii=False, separators=(",", ":"))
        path.write_text(data, encoding="utf-8")

    save(index_file, [d for d in docs if not d["location"].startswith("fa/")])
    save(
        site / "fa" / "search" / "search_index.json",
        [{**d, "location": d["location"][3:]} for d in docs if d["location"].startswith("fa/")],
    )

    # The theme loads the index from "base": point it to /fa/ on the Persian pages.
    for page in (site / "fa").rglob("*.html"):
        depth = len(page.parent.relative_to(site / "fa").parts)
        base = "/".join([".."] * depth) or "."
        html = page.read_text(encoding="utf-8")
        html, found = re.subn(r'("base":\s*)"[^"]*"', rf'\1"{base}"', html, count=1)
        if not found:
            raise RuntimeError(f"No theme config in {page}: check this hook against the theme version")
        page.write_text(html, encoding="utf-8")
