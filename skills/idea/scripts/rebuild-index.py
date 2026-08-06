#!/usr/bin/env python3
"""Rebuild $IDEAS_HOME/INDEX.md from inbox/ and archive/ frontmatter.

Usage:
  python3 rebuild-index.py              # uses IDEAS_HOME or ~/.agents/ideas
  python3 rebuild-index.py /path/to/ideas
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path


def ideas_home() -> Path:
    if len(sys.argv) > 1:
        raw = sys.argv[1]
    else:
        raw = os.environ.get("IDEAS_HOME") or str(Path.home() / ".agents" / "ideas")
    return Path(os.path.expanduser(raw)).resolve()


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    block = text[3:end].strip()
    data: dict[str, str] = {}
    for line in block.splitlines():
        if ":" not in line:
            continue
        key, val = line.split(":", 1)
        data[key.strip()] = val.strip().strip('"').strip("'")
    return data


def fmt_list(raw: str) -> str:
    if not raw:
        return ""
    s = raw.strip()
    if s.startswith("[") and s.endswith("]"):
        inner = s[1:-1].strip()
        if not inner:
            return ""
        parts = [p.strip().strip('"').strip("'") for p in inner.split(",")]
        return ", ".join(p for p in parts if p)
    return s


def collect(root: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for folder in ("inbox", "archive"):
        d = root / folder
        if not d.is_dir():
            continue
        for path in sorted(d.glob("*.md")):
            fm = parse_frontmatter(path.read_text(encoding="utf-8"))
            if not fm:
                continue
            status = fm.get("status") or ("archive" if folder == "archive" else "inbox")
            rows.append(
                {
                    "id": fm.get("id") or path.stem,
                    "title": fm.get("title") or path.stem,
                    "status": status,
                    "tags": fmt_list(fm.get("tags", "")),
                    "projects": fmt_list(fm.get("projects", "")),
                    "focus": fm.get("focus", "") or "",
                    "updated": fm.get("updated") or fm.get("created") or "",
                }
            )
    # active first, then by updated desc, then id
    def sort_key(r: dict[str, str]) -> tuple:
        active = 0 if r["status"] in {"done", "parked"} or r["status"] == "archive" else 1
        return (-active, r["updated"], r["id"])

    rows.sort(key=sort_key, reverse=True)
    # stable: reverse on updated means we need careful sort
    rows.sort(key=lambda r: (r["updated"], r["id"]), reverse=True)
    return rows


def render(rows: list[dict[str, str]]) -> str:
    lines = [
        "# Ideas Index",
        "",
        "> Auto-generated from inbox/ and archive/ frontmatter.",
        "> Rebuild: `python3 <skill>/scripts/rebuild-index.py`",
        "> Do not hand-edit rows; edit idea files and rebuild.",
        "",
        "| id | title | status | tags | projects | focus | updated |",
        "|----|-------|--------|------|----------|-------|---------|",
    ]
    for r in rows:
        lines.append(
            "| {id} | {title} | {status} | {tags} | {projects} | {focus} | {updated} |".format(
                **{k: v.replace("|", "\\|") for k, v in r.items()}
            )
        )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    root = ideas_home()
    root.mkdir(parents=True, exist_ok=True)
    (root / "inbox").mkdir(exist_ok=True)
    (root / "archive").mkdir(exist_ok=True)
    rows = collect(root)
    index_path = root / "INDEX.md"
    index_path.write_text(render(rows), encoding="utf-8")
    print(f"Wrote {index_path} ({len(rows)} idea(s))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
