#!/usr/bin/env python3
"""Synchronize or verify embedded offline project documents."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PATTERN = re.compile(r'(<script type="application/json" id="archive-data">)(.*?)(</script>)', re.S)
FILES = ("specification.md", "revision.md", "tasks.md")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    failed = False
    counts = {}
    for folder in sorted([*ROOT.iterdir(), *(ROOT / "openaa").iterdir(), *(ROOT / "fengshizupu").iterdir()]):
        if not folder.is_dir() or folder.name.startswith(".") or (folder.name not in ("template", "openaa-ui", "fengshizupu") and "." not in folder.name):
            continue
        try:
            names = ("plan.md", "standard.md", *FILES) if folder.name == "fengshizupu" else FILES
            if (folder / "architecture.md").exists():
                names = (*names, "architecture.md")
            data = {name: (folder / name).read_text(encoding="utf-8") for name in names}
            counts[folder.name] = len(re.findall(r"^状态：(?:待讨论|待开发|开发中|待验收)\s*$", data["tasks.md"], re.M))
            payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
            updated = False
            for page in sorted(folder.glob("*.html")):
                html = page.read_text(encoding="utf-8")
                matches = list(PATTERN.finditer(html))
                if not matches:
                    continue
                if len(matches) != 1:
                    raise ValueError(f"{page.name}: expected exactly one archive-data block")
                match = matches[0]
                if json.loads(match[2]) == data:
                    continue
                if args.check:
                    raise ValueError(f"{page.name}: embedded documents differ from source")
                page.write_text(html[:match.start(2)] + payload + html[match.end(2):], encoding="utf-8")
                updated = True
            print(f"{'Updated' if updated else 'OK'} {folder.name}")
        except (OSError, ValueError) as error:
            failed = True
            print(f"ERROR {folder.name}: {error}")
    for home in (ROOT / "center.html", ROOT / "openaa" / "index.html", ROOT / "fengshizupu" / "index.html"):
      try:
        original = home.read_text(encoding="utf-8")
        def update_count(match):
            domain = match[2]
            if domain not in counts:
                return match[0]
            count = counts[domain]
            cls = "task-number zero" if count == 0 else "task-number"
            label = "待处理任务" if home == ROOT / "openaa" / "index.html" else "待开发任务"
            return match[1] + f'{label}：<span class="{cls}">{count}项</span>' + match[3]
        updated = re.sub(r'(<a\b[^>]*\bdata-task-count="([^"]+)"[^>]*>).*?(</a>)', update_count, original)
        if updated != original:
            if args.check:
                raise ValueError("homepage task counts differ from source")
            home.write_text(updated, encoding="utf-8")
      except (OSError, ValueError) as error:
        failed = True
        print(f"ERROR homepage: {error}")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
