"""Format readers for extract.py: docx, pptx, spreadsheets/CSV data cards, HTML. Each do_* returns
(header_lines, body, info). Stdlib + pandas/openpyxl only; input files are parsed, never executed."""
import os, re, warnings, zipfile
from html.parser import HTMLParser
from xml.etree import ElementTree as ET

ROWCAP = 200_000
warnings.filterwarnings("ignore")


def zread(z, name, limit=100 * 1024 * 1024):
    if z.getinfo(name).file_size > limit:
        raise ValueError(f"{name} too large")
    return z.read(name)


# ---------------------------------------------------------------- extractors


W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def do_docx(path):
    with zipfile.ZipFile(path) as z:
        doc = ET.fromstring(zread(z, "word/document.xml"))
        names = {}
        if "word/styles.xml" in z.namelist():
            for s in ET.fromstring(zread(z, "word/styles.xml")).iter(W + "style"):
                n = s.find(W + "name")
                names[s.get(W + "styleId")] = n.get(W + "val") if n is not None else ""

    def ptext(p):
        return "".join((e.text or "") if e.tag == W + "t" else "\t" if e.tag == W + "tab"
                       else "\n" if e.tag in (W + "br", W + "cr") else "" for e in p.iter())

    out = []

    def walk(el):
        for ch in el:
            if ch.tag == W + "p":
                t = ptext(ch).strip()
                if not t:
                    continue
                ps = ch.find(W + "pPr")
                st = ps.find(W + "pStyle") if ps is not None else None
                sname = names.get(st.get(W + "val"), st.get(W + "val")) if st is not None else ""
                m = re.match(r"heading\s*(\d)", sname.lower())
                if m:
                    out.append("\n" + "#" * min(int(m.group(1)), 6) + " " + t + "\n")
                elif sname.lower() == "title":
                    out.append("\n# " + t + "\n")
                elif (ps is not None and ps.find(W + "numPr") is not None) or "list" in sname.lower():
                    out.append("- " + t)
                else:
                    out.append(t + "\n")
            elif ch.tag == W + "tbl":
                rows = [[" ".join(ptext(p).strip() for p in tc.iter(W + "p")).replace("|", "\\|").replace("\n", " ")
                         for tc in tr.findall(W + "tc")] for tr in ch.iter(W + "tr")]
                if rows:
                    w = max(map(len, rows))
                    rows = [r + [""] * (w - len(r)) for r in rows]
                    out.append("| " + " | ".join(rows[0]) + " |\n|" + "---|" * w)
                    out.extend("| " + " | ".join(r) + " |" for r in rows[1:])
                    out.append("")
            elif ch.tag in (W + "sdt", W + "sdtContent"):
                walk(ch)

    walk(doc.find(W + "body") if doc.find(W + "body") is not None else doc)
    return [f"<!-- extracted from {os.path.basename(path)}, paragraphs, stdlib -->"], "\n".join(out).strip() + "\n", {}


A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"


def paras(root):
    for p in root.iter(A + "p"):
        t = "".join(x.text or "" for x in p.iter(A + "t")).strip()
        if t:
            yield t


def do_pptx(path):
    out = []
    with zipfile.ZipFile(path) as z:
        nl = z.namelist()
        slides = sorted((int(m.group(1)), n) for n in nl if (m := re.fullmatch(r"ppt/slides/slide(\d+)\.xml", n)))
        for num, name in slides:
            out.append(f"<!-- slide {num} -->")
            out.extend(paras(ET.fromstring(zread(z, name))))
            rel = f"ppt/slides/_rels/slide{num}.xml.rels"
            if rel in nl:
                for r in ET.fromstring(zread(z, rel)):
                    tgt = r.get("Target", "")
                    if "notesSlide" in tgt and f"ppt/notesSlides/{os.path.basename(tgt)}" in nl:
                        nroot = ET.fromstring(zread(z, f"ppt/notesSlides/{os.path.basename(tgt)}"))
                        notes = [t for sp in nroot.iter(P + "sp")
                                 if any(ph.get("type") == "body" for ph in sp.iter(P + "ph")) for t in paras(sp)]
                        if notes:
                            out.append("\nNotes:")
                            out.extend(notes)
            out.append("")
    return [f"<!-- extracted from {os.path.basename(path)}, {len(slides)} slides, stdlib -->"], "\n".join(out), {}


def cell(v, n=40):
    s = str(v).replace("\n", " ").replace("|", "\\|")
    return s[:n] + ("…" if len(s) > n else "")


def md_table(headers, rows):
    return "\n".join(["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)] +
                     ["| " + " | ".join(r) + " |" for r in rows])


def card(df, title, trunc_note, formulas=None):
    import pandas as pd
    out = [f"## {title}", ""]
    out.append(f"{len(df):,} rows x {df.shape[1]} cols" + (f" ({trunc_note})" if trunc_note else ""))
    if formulas is not None:
        out.append(f"\nFormulas: {formulas[0]}" + ("" if formulas[0] else " (none)"))
        out.extend(f"- `{cell(e, 100)}`" for e in formulas[1])
    rows = []
    for col in df.columns[:60]:
        s = df[col]
        try:
            uniq = str(int(s.nunique(dropna=True)))
            ex = ", ".join(cell(v, 25) for v in s.dropna().drop_duplicates().head(3))
        except Exception:
            uniq, ex = "?", ""
        mm = ["", "", ""]
        if pd.api.types.is_numeric_dtype(s) and not pd.api.types.is_bool_dtype(s) and s.notna().any():
            mm = [f"{s.min():.6g}", f"{s.mean():.6g}", f"{s.max():.6g}"]
        rows.append([cell(col), str(s.dtype), str(int(s.notna().sum())), uniq, ex] + mm)
    out += ["", md_table(["column", "dtype", "non-null", "unique", "examples", "min", "mean", "max"], rows)]
    if df.shape[1] > 60:
        out.append(f"\n(+{df.shape[1] - 60} more columns not shown)")
    sample = df.iloc[:5, :15]
    out += ["", "Sample (first 5 rows" + (", first 15 cols" if df.shape[1] > 15 else "") + "):", "",
            md_table([cell(c, 25) for c in sample.columns],
                     [["" if pd.isna(v) else cell(v, 25) for v in r] for r in sample.itertuples(index=False)]), ""]
    return "\n".join(out)


def promote_header(df):
    """Excel sheets often start with titles: use the first row that is at least half filled as header."""
    import pandas as pd
    df = df.dropna(how="all").dropna(axis=1, how="all")
    need = max(1, df.shape[1] // 2)
    hit = next((i for i, (_, r) in enumerate(df.head(30).iterrows()) if r.notna().sum() >= need), None)
    if hit is None:
        return df, None
    names, seen = [], {}
    for j, v in enumerate(df.iloc[hit]):
        n = str(v) if pd.notna(v) else f"col{j + 1}"
        seen[n] = seen.get(n, 0) + 1
        names.append(n if seen[n] == 1 else f"{n}.{seen[n] - 1}")
    out = df.iloc[hit + 1:].copy()
    out.columns = names
    return out.infer_objects(), int(df.index[hit]) + 1


def do_data(path):
    import pandas as pd
    ext, name = os.path.splitext(path)[1].lower(), os.path.basename(path)
    frames, formulas = {}, {}
    if ext == ".csv":
        df = pd.read_csv(path, nrows=ROWCAP + 1, encoding_errors="replace", on_bad_lines="skip", low_memory=False)
        if df.shape[1] == 1:
            try:
                df = pd.read_csv(path, nrows=ROWCAP + 1, encoding_errors="replace", on_bad_lines="skip",
                                 sep=None, engine="python")
            except Exception:
                pass
        frames["csv"] = df
    else:
        frames = pd.read_excel(path, sheet_name=None, header=None, nrows=ROWCAP + 1)
        if ext == ".xlsx":
            import openpyxl
            wb = openpyxl.load_workbook(path, data_only=False, read_only=True)
            for ws in wb.worksheets:
                n, ex = 0, []
                for ri, row in enumerate(ws.iter_rows(), 1):
                    if ri > ROWCAP:
                        break
                    for c in row:
                        if isinstance(c.value, str) and c.value.startswith("="):
                            n += 1
                            if len(ex) < 10:
                                ex.append(f"{c.coordinate}: {c.value}")
                formulas[ws.title] = (n, ex)
    head = [f"<!-- extracted from {name}, data card, pandas{'+openpyxl' if ext == '.xlsx' else ''} -->"]
    body, trunc_any = [f"# Data card: {name}", ""], False
    for sh, df in frames.items():
        note = ""
        if ext != ".csv":
            df, hrow = promote_header(df)
            note = f"header taken from row {hrow}" if hrow and hrow > 1 else ""
        t = len(df) > ROWCAP
        trunc_any |= t
        if t:
            df = df.head(ROWCAP)
        body.append(card(df, f"Sheet: {sh}" if ext != ".csv" else "Table", "; ".join(x for x in (f"truncated, stats on first {ROWCAP:,} rows" if t else "", note) if x),
                         formulas.get(sh)))
    if ext != ".csv":
        body.insert(2, "Header = first half-filled row of each sheet; empty rows/cols dropped; formula cells show cached values (blank if never calculated).\n")
    return head, "\n".join(body), {"truncated": trunc_any}


class Strip(HTMLParser):
    BLOCK = {"p", "div", "br", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6", "table", "section", "article", "ul", "ol"}

    def __init__(self):
        super().__init__()
        self.out, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript", "template"):
            self.skip += 1
        if tag in self.BLOCK:
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "template") and self.skip:
            self.skip -= 1
        if tag in self.BLOCK:
            self.out.append("\n")

    def handle_data(self, d):
        if not self.skip:
            self.out.append(d)


def do_html(path):
    s = Strip()
    s.feed(open(path, encoding="utf-8", errors="replace").read())
    s.close()
    t = re.sub(r"[ \t\r\f\v]+", " ", "".join(s.out))
    t = re.sub(r"\n\s*\n+", "\n\n", "\n".join(l.strip() for l in t.split("\n"))).strip() + "\n"
    return [f"<!-- extracted from {os.path.basename(path)}, tag-stripped -->"], t, {}

