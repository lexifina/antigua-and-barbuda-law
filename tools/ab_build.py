"""Append the law of Antigua and Barbuda to the antigua-and-barbuda-law repository as git fast-import commits on main.

python -I tools/ab_build.py <repo> [--limit N] [--dry]
Source: laws.gov.ag PDFs (state/fetched.json + pdf/), the text layer only (no OCR is run here; a text layer the
publisher recovered from page scans is taken and tagged "publisher OCR").
Layout (STRUCTURE.md): constitution/; revised-laws/cap-NNN-<slug>/; acts/<year>/<NNN>-<slug>/;
subsidiary/<year>/<NNN>-<slug>/ -- one file per section. One commit per version, dated noon America/Antigua on its
in-force day. Instruments already committed (Source trailer) are skipped."""
import json, os, re, subprocess, sys, datetime, unicodedata, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = datetime.date(2026, 11, 26)
REVISED = datetime.date(1992, 1, 1)
MONTHS = {m: i for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july", "august",
                                      "september", "october", "november", "december"], 1)}
MONTHS.update({m[:3]: i for m, i in list(MONTHS.items())}); MONTHS["sept"] = 9
HELD = []
CAPNAME = {}
LIMIT = None
EMAIL = "antigua-and-barbuda-law@lexifina.com"


def slug(s, n=70):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"^the\s+", "", s.strip())
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:n].strip("-") or "untitled"


def numkey(n):
    m = re.match(r"(\d+)([A-Z]*)", n)
    return (int(m.group(1)), m.group(2))


SEC = re.compile(r"^((?:\d{1,3}|\d \d{1,2}|\d\d \d)[A-Z]{0,2})\s?\.\s*(?:[-—–]+\s*)?(?=[(A-Z\"'“‘\d*])", re.M)
SCHED = re.compile(r"^[^\n]{0,20}?\b(?:(?:FIRST|SECOND|THIRD|FOURTH|FIFTH|SIXTH|SEVENTH|EIGHTH|NINTH|TENTH)\s+)?SCHEDULE(?:\s+[0-9IVX]+)?"
                   r"(?:\s+TO\s+THE\s+[A-Za-z ]+)?\s*\.?\s*$", re.M)


def split_sections(text, constitution=False):
    ms = list(SEC.finditer(text))
    starts = [i for i, m in enumerate(ms) if m.group(1) == "1"]
    if not starts:
        return None
    cands = []
    for s in starts:
        seq, last = [ms[s]], numkey("1")
        for m in ms[s + 1:]:
            k = numkey(m.group(1).replace(" ", ""))
            if k > last and k[0] <= last[0] + 3:
                seq.append(m); last = k
        cands.append(seq)
    top = max(len(c) for c in cands)

    def body(c):
        # sections of real length: an arrangement of sections gives one-line entries
        ends = [m.start() for m in c[1:]] + [len(text)]
        return sum(1 for m, e in zip(c, ends) if e - m.start() >= 120)

    seq = max((c for c in cands if len(c) >= 0.6 * top),
              key=lambda c: (body(c), c[-1].start() - c[0].start(), len(c)))
    if len(seq) < 2:
        return None
    files = []
    head = text[:seq[0].start()].strip()
    if head:
        files.append(("preamble.md", head))
    end_body = len(text)
    sm = [m for m in SCHED.finditer(text) if m.start() > seq[-1].start()]
    if sm:
        end_body = sm[0].start()
    seen = set()
    for i, m in enumerate(seq):
        e = seq[i + 1].start() if i + 1 < len(seq) else end_body
        n = m.group(1).replace(" ", "")
        name = f"section-{int(re.match(r'[0-9]+', n).group()):03d}{re.sub(r'^[0-9]+', '', n).lower()}.md"
        if name in seen:
            return None
        seen.add(name)
        files.append((name, text[m.start():e].strip()))
    for j, s in enumerate(sm):
        e = sm[j + 1].start() if j + 1 < len(sm) else len(text)
        files.append((f"schedule-{j + 1:02d}.md", text[s.start():e].strip()))
    return files


DAY = r"(\d{1,2})\s*(?:st|nd|rd|th)?\s*(?:day\s+)?(?:of\s+)?([A-Za-z]{3,9})\.?,?\s+(\d{4})"


def mkdate(dd, mm, yy):
    mm = mm.lower()
    if mm not in MONTHS:
        return None
    try:
        return datetime.date(int(yy), MONTHS[mm], int(dd))
    except ValueError:
        return None


def find(pat, t, lim=8000):
    for m in re.finditer(pat, t[:lim], re.I | re.S):
        d = mkdate(*m.groups()[-3:])
        if d:
            return d
    return None


def dating(text, year, is_act):
    ok = lambda d: d and (year is None or -1 <= d.year - year <= 3) and d <= TODAY
    c = find(r"(?:come|comes|came)\s+into\s+(?:operation|force|effect)\s+on\s+(?:the\s+)?" + DAY, text, 30000)
    if ok(c):
        return c, "commencement day stated in the text"
    # the date of commencement printed in brackets under the long title: "[ 7th November, 2013 ]"
    b = find(r"\[\s*" + DAY + r"\s*\]", text, 6000)
    if ok(b):
        why = "date of commencement printed under the long title"
        return b, why
    g = find(r"(?:Gazetted|Published in the Official Gazette|Official Gazette)\D{0,40}?" + DAY, text, 8000)
    if ok(g):
        why = "day of publication in the Official Gazette printed in the text"
        if re.search(r"(?:come|comes)\s+into\s+(?:operation|force)\s+on\s+(?:such|a)\s+(?:date|day)", text[:30000], re.I):
            why += " (the text commences on a day to be appointed; that day is not recorded here)"
        return g, why
    if is_act:
        a = find(r"(?:I\s+Assent|Assent(?:ed)?)\W.{0,250}?" + DAY, text, 6000)
        if ok(a):
            return a, "day of the Governor-General's assent printed at the head of the Act (no commencement or Gazette day found)"
        p = find(r"Passed\s+the\s+(?:House\s+of\s+Representatives|Senate).{0,80}?" + DAY, text, 400000)
        if ok(p):
            return p, "day the Act passed Parliament, printed at its end (no commencement, Gazette or assent day found)"
    mde = find(r"(?:MADE|Dated)\s+(?:by.{0,200}?)?(?:this\s+)?" + DAY, text, 400000)
    if ok(mde):
        return mde, "day the instrument was made or dated, as printed in it (no commencement or Gazette day found)"
    if year:
        return datetime.date(year, 12, 31), f"31 December {year}, a placeholder: no day was found in the text layer"
    return None, None


def ident(url, title):
    """(kind, number, year, cap) from the file name and title. kind: cap, act, si, None."""
    fn = url.rsplit("/", 1)[-1]
    m = re.match(r"(?i)cap-?(\d{1,3})([a-z]?)(?:\.pdf|-)", fn)
    if m:
        cap = f"{int(m.group(1)):03d}{m.group(2).lower()}"
        if re.search(r"(?i)no\s+subsidiary\s+legislation", title + " " + fn.replace("-", " ")):
            return "none", None, None, cap
        if fn.lower() == "cap-23.pdf" or not (fn.startswith("CAP-") or fn.startswith("Cap-")
                                              or re.search(r"\b(Order|Regulations?|Rules|Notice)\b", title)):
            return "cap", None, None, cap
        return "capsub", None, None, cap
    is_act = bool(re.search(r"\bAct\b", title)) and not re.search(
        r"Regulations?|Order|Rules|Notice|Proclamation|By-?laws?|Resolution|Declaration|Guidelines|Direction", title)
    m = re.match(r"(?i)a((?:19|20)\d\d)-(\d{1,3})\b", fn)
    if m:
        return "act", int(m.group(2)), int(m.group(1)), None
    m = re.search(r"(?i)(?:^|[^a-z])no\.?[-_ ]*(\d{1,3})[-_ ]+(?:of[-_ ]*)?((?:19|20)\d\d)", fn) or \
        re.search(r"(?i)\bNo\.?\s*(\d{1,3})\s+(?:of\s+)?((?:19|20)\d\d)", title)
    if m:
        return ("act" if is_act else "si"), int(m.group(1)), int(m.group(2)), None
    m = re.search(r"(?i)statutory_ins\w*?_no_(\d{1,3})\w*?_((?:19|20)\d\d)", fn)
    if m:
        return "si", int(m.group(1)), int(m.group(2)), None
    return ("act" if is_act else "si"), None, None, None


HEAD = re.compile(r"^(?:LAWS OF ANTIGUA AND BARBUDA|\d{1,4}|[-–—. ]*\d{1,4}[-–—. ]*|\(?CAP\.?\s*\d+[A-Z]?\)?\.?)$", re.I)


def clean_pdf_text(fn):
    import pymupdf
    d = pymupdf.open(fn)
    pages = [[ln.rstrip() for ln in p.get_text().replace("\r", "").split("\n")] for p in d]
    # running heads: a line among the first or last five of a page that recurs on many pages
    freq = collections.Counter()
    for pg in pages:
        for ln in set(x.strip() for x in pg[:5] + pg[-3:] if x.strip()):
            freq[ln] += 1
    n = len(pages)
    rh = {ln for ln, c in freq.items() if n >= 3 and c >= 3 and c >= 0.25 * n and len(ln) < 90}
    out = []
    for pg in pages:
        keep = []
        for i, ln in enumerate(pg):
            s = ln.strip()
            edge = i < 6 or i >= len(pg) - 3
            if edge and (HEAD.fullmatch(s) or s in rh or re.fullmatch(r"(?:CAP\.\s*\d+[A-Z]?\)|\(CAP\.\s*\d+[A-Z]?)", s)):
                continue
            keep.append(ln)
        out.append("\n".join(keep))
    t = "\n".join(out)
    t = re.sub(r"[ \t]+\n", "\n", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    meta = " ".join(str(v) for v in (d.metadata or {}).values() if v)
    return t.strip() + "\n", d.page_count, meta


OCR_META = re.compile(r"(?i)paper capture|abbyy|finereader|omnipage|readiris|\bocr\b|scan|capture|clearscan|tesseract")


def git_when(d, seq):
    t = int(datetime.datetime(d.year, d.month, d.day, 16, 0, tzinfo=datetime.timezone.utc).timestamp())
    if t < 0:
        t = 16 * 3600 + seq
    return f"{t} -0400"


def done_sources(repo):
    r = subprocess.run(["git", "-C", repo, "log", "--format=%(trailers:key=Source,valueonly,separator=%x0A)", "main"],
                       capture_output=True, text=True, encoding="utf-8")
    return {x.strip() for x in r.stdout.split("\n") if x.strip()}


def short_title(title, kind):
    t = re.sub(r"\s+", " ", title).strip()
    t = re.sub(r"(?i)^(?:cap[-. ]*\d+[a-z]?\s*[-:]?\s*)", "", t)
    t = re.sub(r"(?i)^(?:SI\s*)?No\.?\s*\d{1,3}\s*(?:of\s*)?(?:(?:19|20)\d\d)?\s*", "", t)
    t = re.sub(r"(?i)\s*\((?:\d+|copy)\)\s*$", "", t)
    t = re.sub(r"(?i),?\s*The$", "", t).strip(" ,-")
    t = re.sub(r"(?i)^The\s+", "", t)
    return t or title


def plan(have, used_dirs):
    rows = []
    idx = json.load(open(os.path.join(ROOT, "state", "fetched.json"), encoding="utf-8"))
    groups = collections.defaultdict(list)
    for url, r in idx.items():
        title = re.sub(r"\s+", " ", r["title"]).strip()
        kind, num, year, cap = ident(url, title)
        if r.get("status") != 200 or not r.get("file"):
            HELD.append((url, title, f"not fetched (HTTP {r.get('status')})")); continue
        if kind == "none" or (re.search(r"(?i)\bbill\b", title) and not re.search(r"\bAct\b", title)):
            continue
        if kind == "cap" and cap not in CAPNAME:
            CAPNAME[cap] = slug(short_title(title, kind), 60)
        key = ("cap", cap) if kind == "cap" else ("capsub", cap, slug(short_title(title, kind))) if kind == "capsub" \
            else (kind, year, num) if num else ("sha", r["sha256"])
        groups[key].append((url, r, title, kind, num, year, cap))
    pri = {"cap": 1, "capsub": 2, "act": 3}
    made = 0
    for key, items in sorted(groups.items(), key=lambda kv: (0 if kv[0] == ("cap", "023") else pri.get(kv[0][0], 4),
                                                             min(i[1]["id"] for i in kv[1]))):
        items.sort(key=lambda x: (x[1].get("text_chars") or 0, x[1]["id"]), reverse=True)
        seen_sha = set()
        if key[0] != "cap":
            items = items[:1] + [(i[0], None, i[2], None, None, None, None) for i in items[1:]]
        for url, r, title, kind, num, year, cap in items:
            if r is None:
                if url not in have:
                    HELD.append((url, title, "duplicate upload of the same instrument (the copy with the fuller text layer is used)"))
                continue
            if r["sha256"] in seen_sha:
                continue
            seen_sha.add(r["sha256"])
            if url in have:
                continue
            pages = max(1, r.get("pages") or 1)
            if (r.get("text_chars") or 0) < 60 * pages:
                HELD.append((url, title, f"no text layer ({r.get('pages')} pages, {r.get('text_chars')} characters): page scans, not OCRed")); continue
            if (r.get("word_q") or 0) < 0.8:
                HELD.append((url, title, f"text layer unreadable (word score {r.get('word_q')})")); continue
            if LIMIT and made >= LIMIT:
                continue
            row = make_row(url, r, title, kind, num, year, cap, used_dirs)
            if row:
                rows.append(row); made += 1
    return rows


def make_row(url, r, title, kind, num, year, cap, used_dirs):
    text, npages, meta = clean_pdf_text(os.path.join(ROOT, "pdf", r["file"]))
    ocr = bool(OCR_META.search(meta))
    tsrc = ("publisher OCR (the publisher's text layer over page scans, as served; no OCR was run here)" if ocr
            else "PDF text layer")
    short = short_title(title, kind)
    if kind == "cap" and cap == "023":
        d, basis = REVISED, ("placeholder: 1 January 1992, the Revised Edition of the Laws of Antigua and Barbuda; "
                             "the Constitution itself came into effect on 1 November 1981")
        files = split_sections(text) or [("text.md", text)]
        folder = "constitution"
        author, email = "Revised Edition of the Laws 1992", "revised-edition-1992@laws.gov.ag.invalid"
        subject = "The Constitution of Antigua and Barbuda (Cap. 23, Revised Edition 1992 text)"
        lines = ["The Antigua and Barbuda Constitution Order 1981 (S.I. 1981 No. 1106 (U.K.)), with the Constitution in",
                 "Schedule 1, as printed in the Revised Edition of the Laws of Antigua and Barbuda (Cap. 23).",
                 "Later amendments (among them Act No. 22 of 2025, replacing Schedule 3) are not applied here."]
        k = "publisher"
    elif kind == "cap":
        cited = [int(y) for y in re.findall(r"\b(?:No\.?\s*\d{1,3}\s+of\s+|\d{1,3}/)((?:19[5-9]|20[0-2])\d)\b", text)]
        late = max([y for y in cited if 1993 <= y <= TODAY.year] or [0])
        if late:
            d = datetime.date(late, 12, 31)
            basis = (f"placeholder: 31 December {late}; the text cites amending laws up to {late} and states no date of "
                     f"its own consolidation")
        else:
            d, basis = REVISED, "placeholder: 1 January 1992, the Revised Edition of the Laws; the PDF states no date of its own"
        files = split_sections(text) or [("text.md", text)]
        pre = f"revised-laws/cap-{cap}-"
        folder = next((u for u in used_dirs if u.startswith(pre) and u.count("/") == 1), None) or pre + slug(short, 60)
        author, email = "Revised Edition of the Laws 1992", "revised-edition-1992@laws.gov.ag.invalid"
        subject = f"{short} (Cap. {int(cap[:3])}{cap[3:].upper()}): Revised Edition text"
        lines = [f"{short}, Chapter {int(cap[:3])}{cap[3:].upper()} of the Laws of Antigua and Barbuda, as published on laws.gov.ag."]
        k = "publisher"
    elif kind == "capsub":
        d, basis = REVISED, ("placeholder: 1 January 1992, the Revised Edition of the Laws (subsidiary legislation); "
                             "the PDF states no date of its own")
        files = split_sections(text) or [("text.md", text)]
        pre = f"revised-laws/cap-{cap}-"
        parent = next((u for u in used_dirs if u.startswith(pre) and u.count("/") == 1), None) or \
            pre + CAPNAME.get(cap, "subsidiary")
        sub = slug(re.sub(r"(?i)^cap\s*\d+\s*[a-z]?\s*", "", short), 60)
        folder = f"{parent}/subsidiary/{sub}"
        author, email = "Revised Edition of the Laws 1992", "revised-edition-1992@laws.gov.ag.invalid"
        subject = f"{short} (under Cap. {int(cap[:3])}{cap[3:].upper()}): Revised Edition subsidiary legislation"
        lines = [f"{title}: subsidiary legislation under Chapter {int(cap[:3])}{cap[3:].upper()}, as published on laws.gov.ag."]
        k = "publisher"
    else:
        fy = re.search(r"/uploads/((?:19|20)\d\d)/", url)
        yr = year or (int(re.search(r"\b((?:19|20)\d\d)\b", title).group(1)) if re.search(r"\b((?:19|20)\d\d)\b", title) else None)
        d, basis = dating(text, yr, kind == "act")
        if d is None:
            HELD.append((url, title, "no date or year found")); return None
        if d > TODAY:
            HELD.append((url, title, f"in force {d} after the build day")); return None
        top = "acts" if kind == "act" else "subsidiary"
        y = yr or d.year
        folder = f"{top}/{y}/" + (f"{num:03d}-" if num else "") + slug(short, 60)
        files = split_sections(text) or [("text.md", text)]
        if kind == "act":
            author = f"Act No. {num} of {year}" if num else short
            email = f"act-{year}-{num}@laws.gov.ag.invalid" if num else f"{slug(short, 40)}@laws.gov.ag.invalid"
        else:
            author = f"S.I. No. {num} of {year}" if num else short
            email = f"si-{year}-{num}@laws.gov.ag.invalid" if num else f"{slug(short, 40)}@laws.gov.ag.invalid"
        subject = f"{short}: as {'enacted' if kind == 'act' else 'made'}, in force {d.isoformat()}"
        lines = [f"{title}, as published on laws.gov.ag" + (f" ({author})." if num else ".")]
        k = "enactment"
    lines.append(f"{npages} pages. The text is the PDF's text layer as served; marginal notes and running heads are mixed in "
                 "where the layer places them" + (" (a text layer the publisher made from page scans, with its "
                                                  "recognition errors)." if ocr else "."))
    lines.append("One file: no section numbering was found to split on." if len(files) == 1 else
                 f"{len(files)} files: the front matter, one per section and each schedule.")
    if folder in used_dirs and kind != "cap":
        base, j = folder, 2
        while folder in used_dirs:
            folder = f"{base}-{j}"; j += 1
    used_dirs.add(folder)
    order = 0 if folder == "constitution" else 1 if kind in ("cap", "capsub") else 2 if kind == "act" else 3
    return dict(order=order, date=d, folder=folder, files=files, author=author, email=email, kind=k, subject=subject,
                lines=lines, replace=kind == "cap",
                trailers=[("In-force", d.isoformat()), ("In-force-basis", basis), ("Text-source", tsrc),
                          ("Source", url), ("Source-sha256", r["sha256"])])


def main():
    repo = sys.argv[1]
    global LIMIT
    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
    LIMIT = limit
    have = done_sources(repo)
    ls = subprocess.run(["git", "-C", repo, "ls-tree", "-d", "--name-only", "-r", "main"], capture_output=True, text=True).stdout
    used = set(ls.split())
    rows = plan(have, used)
    rows.sort(key=lambda r: (r["order"], r["date"], r["folder"]))
    if limit:
        rows = rows[:limit]
    json.dump(HELD, open(os.path.join(ROOT, "held.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if "--dry" in sys.argv:
        c = collections.Counter((r["order"], r["trailers"][1][1][:40]) for r in rows)
        for k, v in sorted(c.items()):
            print(v, k)
        print(len(rows), "rows;", len(HELD), "held", collections.Counter(h[2][:25] for h in HELD))
        for r in rows[:: max(1, len(rows) // 25)]:
            print(r["date"], r["folder"], len(r["files"]), r["subject"][:60])
        return
    if not rows:
        print("nothing new"); return
    parent = subprocess.run(["git", "-C", repo, "rev-parse", "main"], capture_output=True, text=True).stdout.strip()
    p = subprocess.Popen(["git", "-C", repo, "fast-import", "--quiet", "--done"], stdin=subprocess.PIPE)
    w = p.stdin

    def data(b):
        w.write(f"data {len(b)}\n".encode()); w.write(b); w.write(b"\n")
    for seq, r in enumerate(rows):
        msg = r["subject"] + "\n\n" + "\n".join(r["lines"]) + "\n\n" + f"Kind: {r['kind']}\n" + \
            "".join(f"{k}: {v}\n" for k, v in r["trailers"])
        when = git_when(r["date"], seq)
        w.write(b"commit refs/heads/main\n")
        w.write(f"author {r['author']} <{r['email']}> {when}\ncommitter Lexifina <{EMAIL}> {when}\n".encode("utf-8"))
        data(msg.encode("utf-8"))
        if seq == 0:
            w.write(f"from {parent}\n".encode())
        if r["replace"]:
            w.write(f"D {r['folder']}\n".encode("utf-8"))
        for name, txt in r["files"]:
            w.write(f"M 100644 inline {r['folder']}/{name}\n".encode("utf-8")); data((txt.strip() + "\n").encode("utf-8"))
        w.write(b"\n")
    w.write(b"done\n"); w.close(); p.wait()
    print(f"committed {len(rows)}; held {len(HELD)}; fast-import rc {p.returncode}")


if __name__ == "__main__":
    main()
