#!/usr/bin/env python3
"""Convert the claude.ai project export into chats/*.md (stdlib only).
Usage: python3 tools/chats_to_md.py   (run from the repo root; re-runnable)
Reads  context/claude-project/_raw/claude-project-export.json
       tools/chats_meta.json  (hand-written per-chat summary, session, takeaways; keyed by conversation uuid)
Writes chats/YYYY-MM-DD-<slug>.md, chats/<name>.parts/NN-part.md for transcripts over 30 KB, chats/INDEX.md."""
import json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = "context/claude-project/_raw/claude-project-export.json"
OUT = os.path.join(ROOT, "chats")
META = os.path.join(ROOT, "tools", "chats_meta.json")
UPDATED = "2026-12-11"
ATT_MAX, FILE_LIMIT, PART_SIZE, TURN_MAX = 1500, 16 * 1024, 12 * 1024, 10000
# Hand-written notes for the Claude Code sessions (their transcripts live in context/claude-code-sessions/).
CODE = [("2026-10-01", "2026-10-01-claude-code-group-project-first-draft", "Claude Code: group project first draft", 5,
         "Claude Code built the Oct 1 Ghana research notes, first-draft report and deck from the brief and the group outline; HANDOFF lists four brief corrections."),
        ("2026-10-01", "2026-10-01-claude-code-sections-2-4-in-my-voice", "Claude Code: sections 2-4 in my voice", 5,
         "Rewrote report Sections 2 to 4 in the user's own writing style as a separate file, leaving the original untouched."),
        ("2026-12-16", "2026-12-16-claude-code-exam-prep-study-docs-and-mindmap", "Claude Code: exam study docs, framework, keyword bank, mind map (Dec 2026)", "all",
         "Dec 2026 session that built the ten study docs, the case framework, keyword bank, recall drills, practice case and the interactive mind map for the closed-book exam.")]
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
PHONE = re.compile(r"\+?\d?[\s.-]?\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}")


def scrub(s):
    return PHONE.sub("[phone]", EMAIL.sub("[email]", s))


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "chat"


def ts(s):
    return f"{s[:10]} {s[11:16]}" if s else "unknown time"


def trunc(s, n=ATT_MAX):
    return s if len(s) <= n else s[:n] + f"\n\n[truncated: {len(s) - n} more characters omitted]"


def quote(s):
    return "\n".join("> " + l if l else ">" for l in s.splitlines())


def main_branch(msgs, leaf):
    by = {m["uuid"]: m for m in msgs}
    if leaf in by and any("parent_message_uuid" in m for m in msgs):
        chain, cur = [], leaf
        while cur in by:
            chain.append(by[cur])
            cur = by[cur].get("parent_message_uuid")
        chain.reverse()
    else:
        chain = sorted(msgs, key=lambda m: m.get("index", 0))
    return chain, len(msgs) - len(chain)


def render_block(x, files):
    t = x.get("type")
    if t == "text":
        return x.get("text", "").strip()
    if t == "tool_use":
        # Tool calls and their outputs are noise for study notes: keep only the tool's name.
        return f"\x00TOOL:{x.get('name')}"
    if t == "tool_result":
        return ""
    if t == "image":
        nm = next((f["file_name"] for f in files if f.get("file_uuid") == x.get("file_uuid")), "image")
        return f"> [image: {nm}]"
    return ""  # thinking blocks are hidden/empty in the export


def render_msg(m):
    who = "Afraaz" if m["sender"] == "human" else "Claude"
    out = [f"### {who} ({ts(m.get('created_at'))})", ""]
    blocks = [render_block(x, m.get("files") or []) for x in m.get("content") or []]
    tools = [b[6:] for b in blocks if b.startswith("\x00TOOL:")]
    blocks = [b for b in blocks if b and not b.startswith("\x00TOOL:")]
    if tools:
        counts = {}
        for n in tools:
            counts[n] = counts.get(n, 0) + 1
        blocks.append("> [tools used: " + ", ".join(f"{n} x{k}" if k > 1 else n for n, k in counts.items()) + "]")
    text = "\n\n".join(blocks) or (m.get("text") or "").strip()
    text = trunc(text, TURN_MAX)
    if text:
        out += [text, ""]
    for a in m.get("attachments") or []:
        out.append(f"> [attachment: {a.get('file_name')}]")
        ec = a.get("extracted_content")
        if ec:
            out += ["", "```", trunc(ec), "```"]
        out.append("")
    att_names = {a.get("file_name") for a in m.get("attachments") or []}
    for f in m.get("files") or []:
        if f.get("file_name") not in att_names and f.get("file_kind") != "image":
            out += [f"> [file: {f.get('file_name')}]", ""]
    return scrub("\n".join(out).rstrip() + "\n")


def split_parts(turns):
    parts, cur, size = [], [], 0
    for t in turns:
        if cur and size + len(t) > PART_SIZE:
            parts.append(cur); cur, size = [], 0
        cur.append(t); size += len(t) + 1
    if cur:
        parts.append(cur)
    return parts


def fm(d):
    lines = ["---"]
    for k, v in d.items():
        if v is None:
            continue
        if isinstance(v, list):
            v = "[" + ", ".join(map(str, v)) + "]"
        elif isinstance(v, str) and (":" in v or v.startswith(("[", "{", "#"))) and k in ("title", "summary"):
            v = json.dumps(v, ensure_ascii=False)
        lines.append(f"{k}: {v}")
    return "\n".join(lines + ["---"])


def main():
    data = json.load(open(os.path.join(ROOT, SRC), encoding="utf-8"))
    meta = json.load(open(META)) if os.path.exists(META) else {}
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for c in sorted(data["conversations"], key=lambda c: c["created_at"]):
        chain, dropped = main_branch(c["chat_messages"], c.get("current_leaf_message_uuid"))
        mt = meta.get(c["uuid"], {})
        name = f"{c['created_at'][:10]}-{slug(c['name'])}"
        turns = [render_msg(m) for m in chain]
        head = {"type": "chat", "title": c["name"], "summary": mt.get("summary", "TODO"),
                "session": mt.get("session"), "source": SRC, "updated": UPDATED,
                "started": ts(c["created_at"]), "messages": len(chain), "model": c.get("model")}
        body = [fm(head), "", f"# {c['name']}", "",
                f"Main branch only: {len(chain)} messages shown, {dropped} alternate-branch message(s) dropped.", "",
                "## Takeaways", ""]
        body += [f"- {t}" for t in mt.get("takeaways", ["TODO"])]
        body.append("")
        transcript = "\n".join(turns)
        if len(transcript) + sum(len(b) for b in body) > FILE_LIMIT:
            pdir = os.path.join(OUT, name + ".parts")
            shutil.rmtree(pdir, ignore_errors=True); os.makedirs(pdir)
            body += ["## Transcript parts", "", "| Part | Turns | Size |", "|---|---|---|"]
            n = 0
            for i, p in enumerate(split_parts(turns), 1):
                fn = f"{i:02d}-part.md"
                txt = f"# {c['name']}: transcript part {i}\n\nParent: [{name}.md](../{name}.md)\n\n" + "\n".join(p)
                open(os.path.join(pdir, fn), "w", encoding="utf-8").write(txt)
                body.append(f"| [{fn}]({name}.parts/{fn}) | {n + 1}-{n + len(p)} | {len(txt) // 1024} KB |")
                n += len(p)
            body.append("")
        else:
            shutil.rmtree(os.path.join(OUT, name + ".parts"), ignore_errors=True)
            body += ["## Transcript", "", transcript]
        path = os.path.join(OUT, name + ".md")
        open(path, "w", encoding="utf-8").write("\n".join(body))
        rows.append((c["created_at"][:10], name, c["name"], mt.get("session"), mt.get("summary", "TODO"), os.path.getsize(path)))
    proj = data.get("memory") or {}
    mem = (proj.get("memory") or "").strip()
    pt = (data.get("project") or {}).get("prompt_template") or ""
    idx = [fm({"type": "index", "title": "Claude project chats",
               "summary": "Thirteen claude.ai chats of the Doing Business in Africa project and three Claude Code sessions, oldest first, takeaways before the transcript.",
               "updated": UPDATED}), "", "# Claude project chats", "",
           "| Date | Chat | Session | Summary |", "|---|---|---|---|"]
    for d, n, t, s, summ in CODE:
        rows.append((d, n, t, s, summ, 0))
    rows.sort(key=lambda r: (r[0], r[1]))
    for d, n, t, s, summ, _ in rows:
        sess = ", ".join(map(str, s)) if isinstance(s, list) else (s or "")
        idx.append(f"| {d} | [{t}]({n}.md) | {sess} | {summ} |")
    idx += ["", "## Project memory and instructions", "",
            f"Project memory: {'`' + mem[:300] + '`' if mem else 'empty (the export has no memory text)'}. "
            f"Custom instructions (prompt template): {'`' + pt[:300] + '`' if pt else 'none set'}.", "",
            "## Knowledge docs", "", "None: the project has no knowledge docs or uploaded files.", "",
            "Emails and phone numbers inside transcripts are masked as [email] and [phone]."]
    open(os.path.join(OUT, "INDEX.md"), "w", encoding="utf-8").write("\n".join(idx) + "\n")
    for r in rows:
        print(r[5], r[1])


main()
