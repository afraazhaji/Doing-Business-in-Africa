#!/usr/bin/env python3
"""Create a Markdown text sibling next to each source file (PDF, notebook, docx, pptx,
spreadsheet/CSV data card, HTML). Page marker everywhere: <!-- p.N --> (slides: <!-- slide N -->).
Large outputs (>30 KB) are chunked into X.<ext>.parts/NN-slug.md. Safe to re-run: a sibling
newer than its source is skipped. Source files are only read, never executed or imported."""
import argparse, json, os, re, shutil, subprocess, sys
from collections import Counter
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _formats import ROWCAP, cell, do_data, do_docx, do_html, do_pptx, md_table  # noqa: E402

MAX_SRC, CHUNK_AT, PART = 60 * 1024 * 1024, 30 * 1024, 25 * 1024
SKIP_DIRS = {"_raw", ".git"}
EXTS = {".pdf", ".ipynb", ".docx", ".pptx", ".xlsx", ".xls", ".csv", ".html", ".htm"}


def ranges(nums):
    out, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        out.append(str(nums[i]) if i == j else f"{nums[i]}-{nums[j]}")
        i = j + 1
    return ", ".join(out)


def fence(t, lang=""):
    f = "```"
    while f in t:
        f += "`"
    return f"{f}{lang}\n{t}\n{f}"


def capline(t, w=2000):
    """Cap very long lines (embedded base64 images, data blobs) so one cell can't bloat the export."""
    return "\n".join(l if len(l) <= w else l[:w] + f" ... [{len(l) - w:,} more chars truncated]" for l in t.split("\n"))


def trunc(t, n=40):
    lines = capline(t).rstrip("\n").split("\n")
    if len(lines) > n:
        lines = lines[:n] + [f"... [{len(lines) - n} more lines truncated]"]
    return "\n".join(lines)


# each returns (header_lines, body, info)
OCR = {"on": False}
OCR_MAX_PAGES = 150


def ocr_page(path, n, tmp):
    base = os.path.join(tmp, f"p{n}")
    subprocess.run(["pdftoppm", "-r", "200", "-f", str(n), "-l", str(n), "-png", path, base],
                   capture_output=True, timeout=300, check=True)
    png = next(os.path.join(tmp, f) for f in sorted(os.listdir(tmp)) if f.startswith(f"p{n}-") and f.endswith(".png"))
    r = subprocess.run(["tesseract", png, "-"], capture_output=True, timeout=300,
                       env={**os.environ, "OMP_THREAD_LIMIT": "1"})  # 4 workers x 1 thread; default threading thrashes
    os.remove(png)
    return "\n".join(l.rstrip() for l in r.stdout.decode("utf-8", "replace").split("\n")).strip("\n")


def do_pdf(path):
    r = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, timeout=900)
    if r.returncode:
        raise RuntimeError(r.stderr.decode("utf-8", "replace").strip()[:200] or "pdftotext failed")
    pages = r.stdout.decode("utf-8", "replace").split("\f")
    if len(pages) > 1 and not pages[-1].strip():
        pages.pop()
    pages = ["\n".join(l.rstrip() for l in p.split("\n")).strip("\n") for p in pages]
    # ignore running headers/footers (a normalised line on >=40% of pages) when judging the text layer
    norm = lambda l: re.sub(r"\d+", "#", " ".join(l.split()))
    seen = Counter(x for p in pages for x in {norm(l) for l in p.split("\n") if l.strip()})
    boiler = {k for k, v in seen.items() if len(pages) >= 5 and v >= 0.4 * len(pages)}
    sizes = [len("".join("".join(l.split()) for l in p.split("\n") if norm(l) not in boiler)) for p in pages]
    n, info = len(pages), {}
    head = [f"<!-- extracted from {os.path.basename(path)}, {n} pages, pdftotext -->"]
    empty = [i + 1 for i, s in enumerate(sizes) if s < 50]
    ocr_done = {}
    if OCR["on"] and empty and n > OCR_MAX_PAGES:
        info["ocr_skipped"] = f"{n} pages"
    elif OCR["on"] and empty:
        import tempfile
        from concurrent.futures import ThreadPoolExecutor
        with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(4) as ex:
            def one(pg):
                try:
                    return pg, ocr_page(path, pg, tmp)
                except Exception:
                    return pg, None
            for pg, t in ex.map(one, empty):
                if t is not None:
                    ocr_done[pg] = t
        info["ocr"] = len(ocr_done)
        info["ocr_failed"] = len(empty) - len(ocr_done)
        for pg, t in ocr_done.items():
            pages[pg - 1] = "<!-- ocr -->\n" + t if t else ""
        head[0] = head[0][:-4] + f" + tesseract OCR on {len(ocr_done)} pages (p.{ranges(sorted(ocr_done))}) -->"
    if ocr_done:
        pass
    elif sum(sizes) < 200:
        head.append("<!-- no text layer: scanned PDF, needs OCR -->" + (" <!-- ocr skipped: over 150 pages -->" if "ocr_skipped" in info else ""))
        info["scanned"] = True
    elif len(empty) * 2 > n:
        head.append(f"<!-- needs OCR: {len(empty)} of {n} pages have no text layer (p.{ranges(empty)}) -->"
                    + (" <!-- ocr skipped: over 150 pages -->" if "ocr_skipped" in info else ""))
        info["partial"] = f"{len(empty)}/{n} pages empty"
    body = "\n".join(f"<!-- p.{i} -->\n" + (p + "\n" if p else "") for i, p in enumerate(pages, 1))
    return head, body, info


def do_ipynb(path):
    nb = json.load(open(path, encoding="utf-8"))
    cells = nb.get("cells") or [c for ws in nb.get("worksheets", []) for c in ws.get("cells", [])]
    md = sum(c.get("cell_type") == "markdown" for c in cells)
    code = sum(c.get("cell_type") == "code" for c in cells)
    ks = (nb.get("metadata") or {}).get("kernelspec") or {}
    kernel = ks.get("display_name") or ks.get("name") or "unknown"
    lang = ks.get("language") or "python"
    text = lambda s: "".join(s) if isinstance(s, list) else str(s or "")
    head = [f"<!-- extracted from {os.path.basename(path)}: kernel {kernel}, {len(cells)} cells "
            f"({md} markdown, {code} code, {len(cells) - md - code} other), cells numbered from 1 -->"]
    out = []
    for i, c in enumerate(cells, 1):
        s = capline(text(c.get("source") if "source" in c else c.get("input")))
        if c.get("cell_type") == "markdown":
            out.append(s.strip("\n") + "\n")
        elif c.get("cell_type") == "code":
            out.append(fence(f"# [cell {i}]\n{s}", lang))
            for o in c.get("outputs", []):
                t, ot = None, o.get("output_type")
                if ot == "stream":
                    t = text(o.get("text"))
                elif ot in ("execute_result", "display_data"):
                    d = o.get("data") or {}
                    if any(k.startswith("image/") for k in d):
                        out.append("[image output omitted]")
                        continue
                    t = text(d.get("text/plain"))
                elif ot == "error":
                    t = f"{o.get('ename', '')}: {o.get('evalue', '')}"
                if t and t.strip():
                    out.append(fence(trunc(t), "text"))
            out.append("")
        else:
            out.append(fence(s, "text") + "\n")
    return head, "\n".join(out), {"kernel": kernel}



DISPATCH = {".pdf": do_pdf, ".ipynb": do_ipynb, ".docx": do_docx, ".pptx": do_pptx, ".xlsx": do_data,
            ".xls": do_data, ".csv": do_data, ".html": do_html, ".htm": do_html}

# ---------------------------------------------------------------- chunking
MARK = r"<!-- (?:p\.\d+|slide \d+) -->"
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")


def split_units(body, headings):
    bound = re.compile(rf"^({MARK}" + (r"|# \S.*" if headings else "") + ")$")
    units, fence_tok = [[]], None
    for line in body.split("\n"):
        m = FENCE.match(line)
        if m:
            tok = m.group(1)
            if fence_tok is None:
                fence_tok = tok
            elif tok[0] == fence_tok[0] and len(tok) >= len(fence_tok):
                fence_tok = None
        elif fence_tok is None and bound.match(line) and units[-1]:
            units.append([])
        units[-1].append(line)
    out = []
    for u in units:
        txt = "\n".join(u)
        if len(txt.encode()) <= PART or re.match(MARK, u[0]):
            out.append(txt)
            continue
        cur, size, ft = [], 0, None  # oversized heading section: cut at blank lines outside fences
        for line in u:
            m = FENCE.match(line)
            if m:
                ft = None if ft and m.group(1)[0] == ft[0] else (ft or m.group(1))
            cur.append(line)
            size += len(line.encode()) + 1
            if size >= PART * 0.8 and not line.strip() and ft is None:
                out.append("\n".join(cur))
                cur, size = [], 0
        if cur:
            out.append("\n".join(cur))
    return out


def chunk(sib, src_name, head, body, pdfish):
    """If body is big, write parts and return the replacement parent text; else None."""
    parts, cur, size = [], [], 0
    for u in split_units(body, headings=not pdfish):
        n = len(u.encode()) + 1
        if cur and size + n > PART:
            parts.append(cur)
            cur, size = [], 0
        cur.append(u)
        size += n
    parts.append(cur)
    pdir = sib[:-3] + ".parts"
    os.makedirs(pdir)
    rows, total = [], len(parts)
    for i, units in enumerate(parts, 1):
        text = "\n".join(units).strip("\n")
        nums = [int(x) for x in re.findall(r"<!-- (?:p\.|slide )(\d+) -->", text)]
        pg = "-" if not nums else (str(min(nums)) if min(nums) == max(nums) else f"{min(nums)}-{max(nums)}")
        lines = [l for l in text.split("\n") if l.strip() and not re.match(MARK + "$", l)]
        h = next((l for l in lines if re.match(r"#+ ", l)), None) or next((l for l in lines if not l.startswith("<!--")), "")
        h = h.lstrip("# ").strip()
        slug = re.sub(r"[^a-z0-9]+", "-", h.lower()).strip("-")[:40] if re.match(r"#+ ", next((l for l in lines if re.match(r"#+ ", l)), "")) else ""
        slug = slug or (f"pages-{pg}" if pg != "-" else "part")
        fn = f"{i:02d}-{slug}.md"
        with open(os.path.join(pdir, fn), "w", encoding="utf-8") as f:
            f.write(f"<!-- part {i:02d} of {total:02d}, pages {pg}, from {src_name} -->\n\n{text}\n")
        rows.append([f"[{fn}]({quote(os.path.basename(pdir))}/{quote(fn)})", pg, cell(h, 80)])
    return "\n".join(head) + f"\n\nLarge file ({len(body) // 1024} KB of text), split into {total} parts of about 25 KB. " \
        "Open only the part you need.\n\n" + md_table(["part file", "pages", "first heading or line"], rows) + "\n"


def write(sib, text):
    tmp = sib + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, sib)


def needs_ocr(sib):
    with open(sib, encoding="utf-8", errors="replace") as f:
        head = "".join(f.readline() for _ in range(4))
    return ("needs OCR" in head or "no text layer" in head) and "ocr skipped" not in head


def process(path, ext):
    head, body, info = DISPATCH[ext](path)
    sib, pdir = path + ".md", path + ".parts"
    if os.path.isdir(pdir):
        shutil.rmtree(pdir)
    text = "\n".join(head) + "\n\n" + body
    info["parts"] = 0
    if len(text.encode()) > CHUNK_AT:
        text = chunk(sib, os.path.basename(path), head, body, ext in (".pdf", ".pptx"))
        info["parts"] = len(os.listdir(pdir))
    write(sib, text)
    return info


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("roots", nargs="*", default=["context"], help="folders to walk (default: context/)")
    ap.add_argument("--ocr", action="store_true", help="OCR (pdftoppm + tesseract, 4 workers) PDF pages without a text layer; "
                    "re-extracts PDFs whose sibling was made without OCR; skips PDFs over 150 pages")
    ap.add_argument("--no-ocr", action="store_true", help="skip OCR even when tesseract is installed")
    ap.add_argument("--force", action="store_true", help="re-extract even if the sibling is newer")
    a = ap.parse_args()
    # OCR is on whenever tesseract exists, so a plain --force can't silently drop OCR text
    a.ocr = (a.ocr or shutil.which("tesseract") is not None) and not a.no_ocr
    OCR["on"] = a.ocr
    stats, done, up, scanned, partial, chunked, big, errs, trunc_f, ocrd = Counter(), 0, 0, [], [], [], [], [], [], []
    for root in a.roots:
        if not os.path.isdir(root):
            sys.exit(f"extract.py: not a folder: {root}")
        for dp, dns, fns in os.walk(root):
            dns[:] = sorted(d for d in dns if d not in SKIP_DIRS and not d.endswith(".parts"))
            for fn in sorted(fns):
                ext = os.path.splitext(fn)[1].lower()
                p = os.path.join(dp, fn)
                if ext not in EXTS or os.path.islink(p):
                    continue
                if os.path.getsize(p) > MAX_SRC:
                    big.append(p)
                    continue
                sib = p + ".md"
                stale = a.ocr and ext == ".pdf" and os.path.exists(sib) and needs_ocr(sib)
                if not a.force and not stale and os.path.exists(sib) and os.path.getmtime(sib) >= os.path.getmtime(p):
                    up += 1
                    continue
                try:
                    info = process(p, ext)
                except Exception as e:
                    errs.append(f"{p}: {type(e).__name__}: {str(e)[:120]}")
                    continue
                done += 1
                stats[ext.lstrip(".")] += 1
                if info.get("ocr") is not None:
                    ocrd.append(f"{p}: {info['ocr']} pages OCR'd" + (f", {info['ocr_failed']} failed" if info["ocr_failed"] else ""))
                if info.get("ocr_skipped"):
                    big.append(f"{p} (OCR skipped, {info['ocr_skipped']} > {OCR_MAX_PAGES})")
                if info.get("scanned"):
                    scanned.append(p)
                if info.get("partial"):
                    partial.append(f"{p} ({info['partial']})")
                if info["parts"]:
                    chunked.append(f"{p} -> {info['parts']} parts")
                if info.get("truncated"):
                    trunc_f.append(p)
    print(f"extract: {done} written, {up} up to date, {len(errs)} errors")
    print("  by type: " + (", ".join(f"{k} {v}" for k, v in sorted(stats.items())) or "none"))
    for label, items in (("OCR applied", ocrd), ("scanned PDFs, no text layer (need OCR)", scanned), ("partial text layer (need OCR)", partial),
                         ("chunked", chunked), (f"stats truncated at {ROWCAP:,} rows", trunc_f),
                         ("skipped (over 60 MB, or OCR over 150 pages)", big), ("ERRORS", errs)):
        if items:
            print(f"  {label}:")
            for i in items:
                print(f"    {i}")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
