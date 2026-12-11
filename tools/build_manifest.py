#!/usr/bin/env python3
"""Write manifest.json at the repo root: one object per file (tracked or untracked, .git and
manifest.json excluded; extracted *.parts/* files are included). Deterministic, so re-running
without changes rewrites the same bytes. Fields: path, kind, bytes, approx_tokens (bytes/4 for
text, null for binaries), title, summary, type, session, text_sibling, source."""
import argparse, json, os, re, subprocess, sys
from collections import Counter

KINDS = {
    "pdf": {".pdf"}, "notebook": {".ipynb"}, "md": {".md", ".markdown"}, "text": {".txt", ".rst"},
    "data": {".csv", ".tsv", ".xlsx", ".xls", ".parquet", ".sav", ".dta", ".feather"},
    "doc": {".docx", ".doc", ".odt", ".rtf"}, "slides": {".pptx", ".ppt", ".key"}, "html": {".html", ".htm"},
    "code": {".py", ".r", ".sql", ".sh", ".js", ".ts"}, "json": {".json"}, "config": {".yml", ".yaml", ".toml", ".ini", ".cfg"},
    "image": {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp"}, "media": {".mp3", ".mp4", ".m4a", ".wav", ".mov", ".webm"},
    "archive": {".zip", ".gz", ".tar", ".7z"},
}
EXT_KIND = {e: k for k, v in KINDS.items() for e in v}
TEXT_KINDS = {"md", "text", "html", "code", "json", "config", "notebook"}
TEXT_EXTS = {".csv", ".tsv", ".svg"}
BINARY_KINDS = {"pdf", "doc", "slides", "image", "media", "archive"}


def split_frontmatter(text):
    """Return (dict, body). Frontmatter must start on line 1 with '---' and end at the next '---'."""
    lines = text.lstrip("﻿").split("\n")
    if not lines or lines[0].strip() != "---":
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() in ("---", "..."):
            return parse_yaml("\n".join(lines[1:i])), "\n".join(lines[i + 1:])
    return None, text


def scalar(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1].replace('\\"', '"') if v[0] == '"' else v[1:-1].replace("''", "'")
    if re.fullmatch(r"-?\d+", v):
        return int(v)
    if v.lower() in ("true", "false"):
        return v.lower() == "true"
    return None if v in ("", "~", "null") else v


def split_list(inner):
    items, cur, q = [], "", None
    for ch in inner:
        if q:
            cur += ch
            q = None if ch == q else q
        elif ch in "\"'":
            cur += ch
            q = ch
        elif ch == ",":
            items.append(cur)
            cur = ""
        else:
            cur += ch
    if cur.strip():
        items.append(cur)
    return [scalar(x) for x in items]


def parse_yaml(block):
    """Tiny YAML subset: 'key: value', 'key: [a, b]', quoted strings, ints, '>'/'|' blocks, '- item' lists."""
    out, lines, i = {}, block.split("\n"), 0
    while i < len(lines):
        m = re.match(r"([A-Za-z_][\w-]*)\s*:\s*(.*)$", lines[i])
        i += 1
        if not m:
            continue
        key, val = m.group(1), m.group(2).strip()
        if re.fullmatch(r"[>|][+-]?", val) or val == "":
            blk = []
            while i < len(lines) and (lines[i].startswith((" ", "\t")) or not lines[i].strip()):
                blk.append(lines[i].strip())
                i += 1
            if val == "" and any(b.startswith("- ") for b in blk):
                out[key] = [scalar(b[2:]) for b in blk if b.startswith("- ")]
            elif val == "":
                out[key] = None
            else:
                out[key] = (" " if val[0] == ">" else "\n").join(b for b in blk).strip()
        elif val.startswith("[") and val.endswith("]"):
            out[key] = split_list(val[1:-1])
        else:
            if " #" in val and val[0] not in "\"'":
                val = val.split(" #")[0]
            out[key] = scalar(val)
    return out


def list_files(root):
    """Tracked + untracked (not ignored) files via git when possible, else a plain walk."""
    try:
        r = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=root,
                           capture_output=True, check=True)
        files = [f for f in r.stdout.decode("utf-8", "replace").split("\0") if f and os.path.isfile(os.path.join(root, f))]
    except Exception:
        files = []
        for dp, dns, fns in os.walk(root):
            dns[:] = [d for d in dns if d != ".git"]
            files += [os.path.relpath(os.path.join(dp, f), root) for f in fns]
    return sorted({f.replace(os.sep, "/") for f in files if not f.startswith(".git/") and f != "manifest.json"})


def kind_of(path):
    return EXT_KIND.get(os.path.splitext(path)[1].lower(), "other")


def is_text(abspath, kind):
    if kind in TEXT_KINDS or os.path.splitext(abspath)[1].lower() in TEXT_EXTS:
        return True
    if kind in BINARY_KINDS or kind in ("data", "archive"):
        return False
    try:
        with open(abspath, "rb") as f:
            return b"\0" not in f.read(4096)
    except OSError:
        return False


def first_heading(body):
    fence = False
    for line in body.split("\n"):
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
        elif not fence and re.match(r"#\s+\S", line):
            return line.lstrip("# ").strip()
    return None


def describe(root, rel):
    ab = os.path.join(root, rel)
    kind, size = kind_of(rel), os.path.getsize(ab)
    text = is_text(ab, kind)
    e = {"path": rel, "kind": kind, "bytes": size, "approx_tokens": size // 4 if text else None,
         "title": os.path.basename(rel), "summary": None, "type": None, "session": None,
         "text_sibling": None, "source": None}
    if kind == "md" and size <= 5_000_000:
        raw = open(ab, encoding="utf-8", errors="replace").read()
        fm, body = split_frontmatter(raw)
        fm = fm or {}
        e["title"] = fm.get("title") or first_heading(body) or e["title"]
        for k in ("summary", "type", "session", "source"):
            e[k] = fm.get(k)
    return e


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."),
                    help="repo root (default: parent of tools/)")
    ap.add_argument("-o", "--output", help="output path (default: <root>/manifest.json)")
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    files = list_files(root)
    fset = set(files)
    entries = []
    for rel in files:
        try:
            e = describe(root, rel)
        except OSError as ex:
            print(f"warning: skipped {rel}: {ex}", file=sys.stderr)
            continue
        if rel + ".md" in fset:
            e["text_sibling"] = rel + ".md"
        entries.append(e)
    out = a.output or os.path.join(root, "manifest.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(entries, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(f"manifest-summary: {len(entries)} files -> {os.path.relpath(out, os.getcwd())}")
    by = Counter()
    sizes = Counter()
    for e in entries:
        by[e["kind"]] += 1
        sizes[e["kind"]] += e["bytes"]
    print("  totals by kind:")
    for k, n in sorted(by.items(), key=lambda kv: -kv[1]):
        print(f"    {k:<9}{n:>6} files {sizes[k] / 1024:>10.0f} KB")
    print("  largest 10 text files:")
    for e in sorted((x for x in entries if x["approx_tokens"] is not None), key=lambda x: -x["bytes"])[:10]:
        print(f"    {e['bytes'] / 1024:>8.0f} KB  ~{e['approx_tokens']:>7} tok  {e['path']}")


if __name__ == "__main__":
    main()
