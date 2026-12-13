#!/usr/bin/env python3
"""Create a project archive from the self-contained template (standard library only)."""
import argparse
import datetime
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FILES = ("specification.md", "revision.md", "tasks.md", "index.html")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("domain", help="Canonical domain, e.g. box.openaa.com")
    p.add_argument("--name", help="Project display name")
    p.add_argument("--repo", default="待填写", help="Business repository owner/name")
    p.add_argument("--branch", default="main")
    p.add_argument("--description", default="待核查并填写网站简介")
    p.add_argument("--family", action="store_true", help="Create inside OpenAA family")
    p.add_argument("--group", choices=("openaa", "fengshizupu"), help="Create inside a site family")
    args = p.parse_args()
    if args.family and args.group and args.group != "openaa":
        p.error("--family conflicts with --group")
    group = args.group or ("openaa" if args.family else None)
    domain = args.domain.lower()
    if len(domain) > 253 or not re.fullmatch(r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z](?:[a-z0-9-]{0,61}[a-z0-9])?", domain):
        p.error("use a domain only, without scheme, port, path or spaces")
    name = args.name or domain
    for value in (name, args.repo, args.branch, args.description):
        if not value.strip() or "\n" in value or "\r" in value or "{{" in value:
            p.error("metadata must be non-empty single-line text without template tokens")
    target = (ROOT / group if group else ROOT) / domain
    home = ROOT / group / "index.html" if group else ROOT / "center.html"
    original = home.read_text(encoding="utf-8")
    if target.exists() or target.is_symlink() or f'data-task-count="{domain}"' in original or f'href="{domain}/index.html"' in original:
        p.error("project already exists; refusing to overwrite")
    marker = '<p id="empty"'
    if original.count(marker) != 1:
        p.error("homepage insertion point is missing or ambiguous")
    day = datetime.date.today().isoformat()
    values = {"NAME": name, "DOMAIN": domain, "REPO": args.repo,
              "BRANCH": args.branch, "DATE": day, "DESCRIPTION": args.description}
    def fill(text, escape=False):
        return re.sub(r"\{\{([A-Z]+)\}\}", lambda m: html.escape(values[m[1]]) if escape else values[m[1]], text)
    # Validate existing archive consistency before making changes.
    subprocess.run([sys.executable, str(ROOT / "sync.py"), "--check"], check=True)
    source = ROOT / "template"
    for filename in FILES:
        if not (source / filename).is_file():
            p.error(f"template file missing: {filename}")
    created = False
    try:
        target.mkdir()
        created = True
        for filename in FILES:
            raw = (source / filename).read_text(encoding="utf-8")
            if filename == "index.html":
                raw = raw.replace("commits/main/template/", "commits/main/" + (group + "/" if group else "") + domain + "/")
                if group:
                    raw = raw.replace('href="../center.html"', 'href="../index.html"')
                # The embedded JSON will be rebuilt by sync.py; only replace HTML metadata here.
                raw = re.sub(r'(<script type="application/json" id="archive-data">).*?(</script>)', r'\1{}\2', raw, flags=re.S)
            (target / filename).write_text(fill(raw, filename == "index.html"), encoding="utf-8")
        card = (f'<article><h2>{html.escape(name)}</h2>'
                f'<p>{domain} · {html.escape(args.description)}</p>'
                f'<p><small>V1.0 · {day} · 待填写</small></p>'
                f'<p><a href="{domain}/index.html">查看开发档案</a>　'
                f'<a href="{domain}/index.html#tasks" data-task-count="{domain}">待开发任务：<span class="task-number zero">0项</span></a></p></article>')
        home.write_text(original.replace(marker, card + marker, 1), encoding="utf-8")
        subprocess.run([sys.executable, str(ROOT / "sync.py")], check=True)
        subprocess.run([sys.executable, str(ROOT / "sync.py"), "--check"], check=True)
    except (Exception, KeyboardInterrupt):
        if created:
            shutil.rmtree(target)
            home.write_text(original, encoding="utf-8")
        raise
    print(f"Created {target.relative_to(ROOT.parent)}; fill real project content before publishing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
