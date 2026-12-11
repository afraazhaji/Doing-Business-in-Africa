#!/usr/bin/env python3
"""Lint the repo's Markdown layer against the conventions in CLAUDE.md. Exit code 1 if any ERROR.
ERROR: broken relative links; wikilinks outside context/; bad/missing frontmatter (type/title/summary).
WARN: summary >25 words; page not in its folder INDEX.md; folder without INDEX.md; orphan pages; text >30 KB
without .parts; INDEX.md >100 lines; CLAUDE.md >80 lines; secret-looking strings.
--fix-index regenerates INDEX.md in the main content folders from each page's frontmatter."""
import argparse, os, re, sys
from collections import defaultdict
from urllib.parse import unquote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_manifest import describe, is_text, kind_of, list_files, split_frontmatter  # noqa: E402

TYPES = {"session", "assignment", "concept", "reading", "notebook", "dataset", "project", "recording", "chat", "agent-session", "index"}
FOLDERS = ["course", "concepts", "readings", "notebooks", "data", "project", "recordings", "chats", "agent-context"]
ROOT_FILES = {"CLAUDE.md", "AGENTS.md", "STATUS.md", "README.md", "PLAN.md", "EXPORT-NOTES.md"}
NO_FM_ROOT = {"CLAUDE.md", "AGENTS.md", "README.md", "PLAN.md", "EXPORT-NOTES.md"}  # router/pointer files carry no frontmatter
MARKER = "<!-- generated below -->"
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)|!\[[^\]]*\]\(\s*<?([^)\s>]+)>?")
WIKI = re.compile(r"\[\[[^\]\n]+\]\]")
SECRETS = [
    ("verifier/download_frd value", re.compile(r"(?:verifier|download_frd)=(?!REDACTED\b|1\b)[^\s&\"')\]]+")),
    ("access_token value", re.compile(r"access_token=(?!REDACTED)[^\s&\"')\]]+")),
    ("sk- key", re.compile(r"(?<![A-Za-z0-9])sk-(?:ant-|proj-)?[A-Za-z0-9]{32,}")),
    ("Bearer token", re.compile(r"Bearer [A-Za-z0-9._~+/=-]{20,}")),
]


def strip_code(text):
    text = re.sub(r"^(\s*)(`{3,}|~{3,}).*?^\s*\2[^\n]*$", "", text, flags=re.S | re.M)
    return re.sub(r"`[^`\n]*`", "", text)


def is_derived(rel, fset):
    return ".parts/" in rel or (rel.endswith(".md") and rel[:-3] in fset)  # extractor output, not authored


def top(rel):
    return rel.split("/", 1)[0] if "/" in rel else ""


def resolve(src, target, root):
    t = unquote(target.split("#", 1)[0].split("?", 1)[0])
    base = root if t.startswith("/") else os.path.join(root, os.path.dirname(src))
    return os.path.normpath(os.path.join(base, t.lstrip("/") if t.startswith("/") else t))


def links_of(text, src, root):
    for m in LINK.finditer(strip_code(text)):
        t = (m.group(1) or m.group(2) or "").strip()
        if t and not t.startswith("#") and not re.match(r"[A-Za-z][A-Za-z0-9+.-]*:", t):
            yield t, resolve(src, t, root)


def fix_index(root, mds):
    for fold in FOLDERS:
        d = os.path.join(root, fold)
        if not os.path.isdir(d):
            continue
        idx = os.path.join(d, "INDEX.md")
        rows = []
        for rel in sorted(mds):
            if rel.startswith(fold + "/") and os.path.basename(rel) != "INDEX.md" and ".parts/" not in rel:
                e = describe(root, rel)
                rows.append(f"- [{e['title']}]({rel[len(fold) + 1:]})" + (f" — {e['summary']}" if e["summary"] else ""))
        if os.path.exists(idx):
            old = open(idx, encoding="utf-8").read()
            head = old.split(MARKER)[0].rstrip() if MARKER in old else old.rstrip()
        else:
            head = f"---\ntype: index\ntitle: {fold.capitalize()} index\nsummary: One line per page in {fold}/.\n---\n\n# {fold.capitalize()}"
        new = head + "\n\n" + MARKER + "\n\n" + "\n".join(rows) + "\n"
        if not os.path.exists(idx) or open(idx, encoding="utf-8").read() != new:
            open(idx, "w", encoding="utf-8").write(new)
            print(f"fix-index: wrote {fold}/INDEX.md ({len(rows)} entries)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    ap.add_argument("--fix-index", action="store_true", help="regenerate INDEX.md in the content folders first")
    ap.add_argument("--all", action="store_true", help="list every finding (default: first 25 per check)")
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    files = list_files(root)
    fset = set(files)
    mds = [f for f in files if f.endswith(".md")]
    if a.fix_index:
        fix_index(root, mds)
        files = list_files(root)
        fset = set(files)
        mds = [f for f in files if f.endswith(".md")]
    res = defaultdict(list)  # (level, check) -> messages
    add = lambda lvl, chk, msg: res[(lvl, chk)].append(msg)
    text = {f: open(os.path.join(root, f), encoding="utf-8", errors="replace").read() for f in mds}
    inbound, idx_links = defaultdict(set), {}
    for f in mds:
        fm, body = split_frontmatter(text[f])
        outside = not f.startswith("context/") and not f.startswith("tools/") and ".parts/" not in f
        derived = is_derived(f, fset)
        found = {r for _, r in links_of(text[f], f, root)}
        for t, r in links_of(text[f], f, root):
            if not derived and not os.path.exists(r):
                add("ERROR", "broken relative link", f"{f}: ({t})")
            if r.startswith(root):
                inbound[os.path.relpath(r, root).replace(os.sep, "/")].add(f)
        for l in (fm or {}).get("links") or []:  # frontmatter links count as inbound (root- or file-relative)
            for cand in (os.path.join(root, str(l)), resolve(f, str(l), root)):
                if os.path.exists(cand):
                    inbound[os.path.relpath(cand, root).replace(os.sep, "/")].add(f)
        if os.path.basename(f) == "INDEX.md":
            idx_links[f] = {os.path.relpath(r, root).replace(os.sep, "/") for r in found}
        if not f.startswith("context/") and not derived:
            for m in WIKI.finditer(strip_code(text[f])):
                add("ERROR", "wikilink outside context/", f"{f}: {m.group(0)}")
        if outside and f not in NO_FM_ROOT:
            if fm is None:
                add("ERROR", "frontmatter", f"{f}: missing frontmatter")
            else:
                for k in ("type", "title", "summary"):
                    if not fm.get(k):
                        add("ERROR", "frontmatter", f"{f}: missing {k}")
                if fm.get("type") and fm["type"] not in TYPES:
                    add("ERROR", "frontmatter", f"{f}: type '{fm['type']}' not in allowed set")
                if fm.get("summary") and len(str(fm["summary"]).split()) > 25:
                    add("WARN", "summary over 25 words", f"{f}: {len(str(fm['summary']).split())} words")
        n = text[f].count("\n") + 1
        if os.path.basename(f) == "INDEX.md" and n > 100:
            add("WARN", "size limits", f"{f}: {n} lines (INDEX.md max 100)")
        if os.path.basename(f) == "CLAUDE.md" and n > 80:
            add("WARN", "size limits", f"{f}: {n} lines (CLAUDE.md max 80)")
    for fold in FOLDERS:
        if os.path.isdir(os.path.join(root, fold)) and f"{fold}/INDEX.md" not in fset:
            add("WARN", "folder without INDEX.md", f"{fold}/")
    for f in mds:
        base = os.path.basename(f)
        if f.startswith(("context/", "tools/")) or ".parts/" in f or base == "INDEX.md" or f in ROOT_FILES or is_derived(f, fset):
            continue
        d = os.path.dirname(f)
        while d and f"{d}/INDEX.md" not in fset:
            d = os.path.dirname(d)
        if d and f not in idx_links.get(f"{d}/INDEX.md", set()):
            add("WARN", "not linked from its folder INDEX.md", f"{f} (expected in {d}/INDEX.md)")
        if not (inbound.get(f, set()) - {f}):
            add("WARN", "orphan (no inbound link)", f)
    for f in files:
        ab, k = os.path.join(root, f), kind_of(f)
        if f == "manifest.json" or not is_text(ab, k) or os.path.getsize(ab) > 50_000_000:
            continue
        if not f.startswith("context/") and os.path.getsize(ab) > 30 * 1024 and ".parts/" not in f \
                and not os.path.isdir(ab + ".parts") \
                and not os.path.isdir(re.sub(r"\.md$", "", ab) + ".parts"):
            add("WARN", "text >30 KB without .parts", f"{f}: {os.path.getsize(ab) // 1024} KB")
        src = text.get(f) or open(ab, encoding="utf-8", errors="replace").read()
        for name, rx in SECRETS:
            if f == "tools/lint.py":
                break  # its own patterns
            for m in rx.finditer(src):
                if "REDACTED" in m.group(0) or "`" in m.group(0):
                    continue
                add("WARN", "possible secret", f"{f}:{src.count(chr(10), 0, m.start()) + 1} {name} ({m.group(0)[:12]}...)")
    nerr = nwarn = 0
    for (lvl, chk), msgs in sorted(res.items(), key=lambda kv: (kv[0][0] != "ERROR", kv[0][1])):
        print(f"\n{lvl}: {chk} ({len(msgs)})")
        for m in msgs if a.all else msgs[:25]:
            print(f"  {m}")
        if not a.all and len(msgs) > 25:
            print(f"  ... {len(msgs) - 25} more (use --all)")
        nerr += lvl == "ERROR" and len(msgs)
        nwarn += lvl == "WARN" and len(msgs)
    print(f"\nlint: {nerr} errors, {nwarn} warnings, {len(mds)} markdown files checked")
    return 1 if nerr else 0


if __name__ == "__main__":
    sys.exit(main())
