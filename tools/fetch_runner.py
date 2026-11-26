"""Download the PDFs in catalogue.json from laws.gov.ag, up to 5 in flight (net.py), in order: the Constitution,
Revised Laws chapters, Acts, then subsidiary instruments. Bills, images and Word files are skipped.
Records each file's pages, text-layer size, scanned pages and a word-quality score in state/fetched.json.
Re-runnable: skips URLs already recorded. Stop: touch state/fetch.stop."""
import os, sys, json, time, hashlib, re, threading
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import net
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.path.join(ROOT, "pdf"); os.makedirs(PDF, exist_ok=True)
IDX = os.path.join(ROOT, "state", "fetched.json")
LOG = os.path.join(ROOT, "progress.log")
LK = threading.Lock()


def log(m):
    with LK, open(LOG, "a", encoding="utf8") as f:
        f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + "fetch " + m + "\n")


def load(p, d):
    try:
        return json.load(open(p, encoding="utf8"))
    except Exception:
        return d


WORD = re.compile(r"[A-Za-z]+")
COMMON = set("""the of and to in a be or any by for shall such as is on under this act with person may which section that
not from any other an at by it all made order minister where his provided under court any shall be time paragraph""".split())


def textinfo(fn):
    try:
        import pymupdf
        d = pymupdf.open(fn)
        chars, scanned, words, good = 0, 0, 0, 0
        for p in d:
            t = p.get_text()
            chars += len(t.strip())
            if p.get_images():
                # a page whose area is mostly an image: a scan (any text on it is an OCR layer)
                for img in p.get_image_info():
                    x0, y0, x1, y1 = img["bbox"]
                    if (x1 - x0) * (y1 - y0) > 0.5 * p.rect.width * p.rect.height:
                        scanned += 1; break
            for w in WORD.findall(t):
                words += 1
                lw = w.lower()
                if lw in COMMON or (len(w) > 2 and (w.islower() or w.istitle() or w.isupper()) and re.search(r"[aeiouy]", lw)):
                    good += 1
        return d.page_count, chars, scanned, round(good / words, 3) if words else 0
    except Exception:
        return 0, -1, 0, 0


def kind(e):
    fn = e["url"].rsplit("/", 1)[-1].lower(); t = e["title"]
    if e["mime"] != "application/pdf" or fn.endswith((".doc", ".docx")):
        return None
    if re.search(r"\bbill\b", fn + " " + t, re.I) and not re.search(r"\bact\b", t, re.I):
        return None
    if fn == "cap-23.pdf":
        return 0
    if re.match(r"cap-?\d", fn):
        return 1
    if re.match(r"a(19|20)\d\d-\d+", fn):
        return 2
    if re.search(r"\bAct\b", t) and not re.search(r"Regulations?|Order|Rules|Notice|Proclamation|By-?laws?|Resolution", t):
        return 2
    return 3


def one(e, idx):
    u = e["url"]
    st, b, h = net.fetch(net.quote_url(u))
    rec = {"id": e["id"], "title": e["title"], "status": st, "bytes": len(b), "at": time.strftime("%Y-%m-%dT%H:%M:%S")}
    if st == 200 and b[:5] == b"%PDF-":
        sha = hashlib.sha256(b).hexdigest(); fn = os.path.join(PDF, sha[:16] + ".pdf")
        if not os.path.exists(fn):
            open(fn, "wb").write(b)
        pages, chars, scanned, q = textinfo(fn)
        rec.update(sha256=sha, file=os.path.basename(fn), pages=pages, text_chars=chars, scanned_pages=scanned, word_q=q)
    with LK:
        idx[u] = rec
    return st


def main():
    idx = load(IDX, {})
    cat = load(os.path.join(ROOT, "catalogue.json"), [])
    todo = [e for e in cat if e["url"] not in idx and kind(e) is not None]
    todo.sort(key=lambda e: (kind(e), e["id"]))
    log(f"start: {len(todo)} to fetch, {len(idx)} recorded")
    fails = [0]; n = [0]; last_save = [time.time()]

    def save():
        tmp = IDX + ".tmp"
        with LK:
            json.dump(idx, open(tmp, "w", encoding="utf8"), ensure_ascii=False, indent=0)
        os.replace(tmp, IDX)

    def work(e):
        if fails[0] >= 3 or os.path.exists(os.path.join(ROOT, "state", "fetch.stop")):
            return
        st = one(e, idx)
        r = idx[e["url"]]
        if st in (403, 429, -1):
            fails[0] += 1; log(f"HTTP {st} {e['url']}")
            with LK:
                idx.pop(e["url"], None)
        else:
            fails[0] = 0
        n[0] += 1
        log(f"{n[0]}/{len(todo)} {st} {r.get('pages')}p {r.get('text_chars')}ch scan{r.get('scanned_pages')} q{r.get('word_q')} {e['title'][:70]}")
        if time.time() - last_save[0] > 30:
            last_save[0] = time.time(); save()

    with ThreadPoolExecutor(5) as ex:
        list(ex.map(work, todo))
    save()
    if fails[0] >= 3:
        log("STOP: repeated block/unreachable"); sys.exit(2)
    log("DONE")


if __name__ == "__main__":
    main()
