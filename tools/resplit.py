"""Correct the files of instruments already on main whose split ab_build.py now makes differently (the section run
chosen from the arrangement of sections instead of the body). One correction commit per instrument, dated like the
version it corrects. python -I tools/resplit.py <repo>"""
import os, sys, subprocess, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ab_build as B

repo = sys.argv[1]
log = subprocess.run(["git", "-C", repo, "log", "--format=%H%x00%an%x00%ae%x00%ad%x00%B%x01", "--date=raw", "main"],
                     capture_output=True, text=True, encoding="utf-8").stdout
commits = {}
for rec in log.split("\x01"):
    rec = rec.strip("\n")
    if "\x00" not in rec:
        continue
    h, an, ae, ad, body = rec.split("\x00", 4)
    m = re.search(r"^Source: (\S+)", body, re.M)
    if m and m.group(1) not in commits:
        commits[m.group(1)] = (h, an, ae, ad, body)
idx = json.load(open(os.path.join(B.ROOT, "state", "fetched.json"), encoding="utf-8"))
tree = subprocess.run(["git", "-C", repo, "ls-tree", "-r", "--name-only", "main"], capture_output=True, text=True,
                      encoding="utf-8").stdout.split("\n")
fix = []
for url, (h, an, ae, ad, body) in commits.items():
    r = idx.get(url)
    if not r or not r.get("file"):
        continue
    files0 = subprocess.run(["git", "-C", repo, "show", "--name-only", "--format=", h], capture_output=True, text=True,
                            encoding="utf-8").stdout.split()
    if not files0:
        continue
    folder = os.path.dirname(files0[0])
    text, npages, meta = B.clean_pdf_text(os.path.join(B.ROOT, "pdf", r["file"]))
    files = B.split_sections(text) or [("text.md", text)]
    want = {f"{folder}/{n}": (t.strip() + "\n") for n, t in files}
    have = {p for p in tree if p.startswith(folder + "/") and p.count("/") == folder.count("/") + 1}
    if set(want) == have:
        same = True
        for p in want:
            cur = subprocess.run(["git", "-C", repo, "show", f"main:{p}"], capture_output=True).stdout.decode("utf-8")
            if cur != want[p]:
                same = False; break
        if same:
            continue
    fix.append((url, h, an, ae, ad, body, folder, want))
print(len(commits), "checked;", len(fix), "to correct")
if "--dry" in sys.argv or not fix:
    for f in fix[:20]:
        print(f[6], len(f[7]))
    sys.exit(0)
parent = subprocess.run(["git", "-C", repo, "rev-parse", "main"], capture_output=True, text=True).stdout.strip()
p = subprocess.Popen(["git", "-C", repo, "fast-import", "--quiet", "--done"], stdin=subprocess.PIPE)
w = p.stdin


def data(b):
    w.write(f"data {len(b)}\n".encode()); w.write(b); w.write(b"\n")


for seq, (url, h, an, ae, ad, body, folder, want) in enumerate(fix):
    subj = body.split("\n", 1)[0]
    trailers = [l for l in body.split("\n") if re.match(r"(In-force|In-force-basis|Text-source|Source|Source-sha256): ", l)]
    msg = (f"{subj}: files re-split\n\nThe same text as {h[:10]}, split again by the corrected tools/ab_build.py "
           f"({len(want)} files): the section run is taken from the body, not the arrangement of sections; section\n"
           f"numbers the text layer prints with a space (\"1 10.\") are recognised; page numbers set between dashes\n"
           f"are dropped. The wording of the law is unchanged.\n\nKind: correction\nCorrects: {h}\n" + "\n".join(trailers) + "\n")
    when = " ".join(ad.split()[:2])
    w.write(b"commit refs/heads/main\n")
    w.write(f"author {an} <{ae}> {when}\ncommitter Lexifina <{B.EMAIL}> {when}\n".encode("utf-8"))
    data(msg.encode("utf-8"))
    if seq == 0:
        w.write(f"from {parent}\n".encode())
    w.write(f"D {folder}\n".encode("utf-8"))
    for path, txt in want.items():
        w.write(f"M 100644 inline {path}\n".encode("utf-8")); data(txt.encode("utf-8"))
    w.write(b"\n")
w.write(b"done\n"); w.close(); p.wait()
print(f"corrected {len(fix)}; fast-import rc {p.returncode}")
