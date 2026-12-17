"""Brings Schedule 3 of the Constitution of Antigua and Barbuda (the oaths) up to date in the antigua-and-barbuda-law
repository, as one new commit on top of main (append-only; the working tree is never checked out).

    python -X utf8 tools/constitution/append.py --repo DIR --src DIR [--date ISO] [--dry-run]

What it does:

1. Reads from --src (downloads them from laws.gov.ag when missing) and checks their sha256 (SOURCES below):
   - the Constitution of Antigua and Barbuda (Amendment) Act, 2025 (No. 22 of 2025; passed 15 and 17 December
     2025, published in the Official Gazette Vol. XLV No. 66 of 18 December 2025), whose section 2 repeals
     Schedule 3 to the Constitution and replaces it with new oaths of allegiance, office and secrecy: allegiance
     to the State of Antigua and Barbuda, its Constitution and laws, in place of the Crown;
   - S.I. No. 1 of 2026, the Act's Date of Commencement Order (made 8 January 2026), which appoints 1 January 2026.
2. Takes the new Schedule 3 from the repository's own copy of the Act (acts/2025/constitution-schedule-3/schedule-01.md,
   built from the same PDF's text layer by tools/ab_build.py), drops the PDF's running page header and blank lines,
   and checks that, after whitespace normalisation, it equals the Act's PDF text (pdftotext).
3. In constitution/schedule-02.md, which holds Schedule 3 followed by the transitional provisions, replaces the
   old Schedule 3 (from its heading to the line before "Transitional provision") with the new one, and commits it
   with this script. Author: the Act, at an address that cannot exist, dated noon Antigua time (UTC-4) on
   1 January 2026. Committer: Lexifina <antigua-and-barbuda-law@lexifina.com> at --date (default now). main is
   moved to the new commit locally; nothing is pushed.

Only the Python standard library is used (plus git and pdftotext).
"""
import argparse
import datetime as dt
import hashlib
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ACT_URL = 'https://laws.gov.ag/wp-content/uploads/2026/02/No.-22-of-2025-Constitution-of-Antigua-and-Barbuda-Amendment-Act-2025.pdf'
SRO_URL = ('https://laws.gov.ag/wp-content/uploads/2026/07/No.-1-of-2026-The-Constitution-of-Antigua-and-Barbuda-'
           'Amendment-Act-2025-Date-of-Commencment-Order-2026.pdf')
SOURCES = {
    'act-22-2025.pdf': (ACT_URL, 'f41be893052501c8580a55fae2400704015c8f2af575bcf2761fda4a0c5b295c'),
    'sro-1-2026.pdf': (SRO_URL, 'fa8ebf6d99f767dee9d291540027ec86f42f4c90874d965e321b7c9d2899adf1'),
}
ACT_COPY = 'acts/2025/constitution-schedule-3/schedule-01.md'
TARGET = 'constitution/schedule-02.md'
COMMITTER = ('Lexifina', 'antigua-and-barbuda-law@lexifina.com')
AUTHOR = ('Act No. 22 of 2025', 'act-22-of-2025@laws-gov-ag.invalid')


def run(repo, *args, data=None, env=None):
    r = subprocess.run(['git', '-C', str(repo), *args], input=data, capture_output=True,
                       env={**os.environ, **(env or {})})
    if r.returncode:
        sys.exit(f'git {args[0]} failed: {r.stderr.decode(errors="replace")[:500]}')
    return r.stdout.decode('utf-8')


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def put(repo, tree, parts, oid):
    """A new tree with blob `oid` at path `parts`; only the trees along the path are read and written."""
    rows = {}
    for line in (run(repo, 'ls-tree', '-z', tree) if tree else '').split('\0'):
        if line:
            meta, name = line.split('\t', 1)
            rows[name] = meta
    name = parts[0]
    if len(parts) == 1:
        rows[name] = f'100644 blob {oid}'
    else:
        sub = rows[name].split()[2] if name in rows else None
        rows[name] = f'040000 tree {put(repo, sub, parts[1:], oid)}'
    data = ''.join(f'{meta}\t{n}\0' for n, meta in rows.items()).encode('utf-8')
    return run(repo, 'mktree', '-z', '--missing', data=data).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True, type=Path)
    ap.add_argument('--src', required=True, type=Path)
    ap.add_argument('--date', help='committer date, ISO 8601 (default now)')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    a.src.mkdir(parents=True, exist_ok=True)
    for name, (url, sha) in SOURCES.items():
        p = a.src / name
        if not p.exists():
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=180) as r:
                p.write_bytes(r.read())
        got = hashlib.sha256(p.read_bytes()).hexdigest()
        if got != sha:
            sys.exit(f'{name}: sha256 {got} differs from {sha}')
    act = subprocess.run(['pdftotext', '-enc', 'UTF-8', str(a.src / 'act-22-2025.pdf'), '-'],
                         capture_output=True, check=True).stdout.decode('utf-8')
    sro = subprocess.run(['pdftotext', '-enc', 'UTF-8', str(a.src / 'sro-1-2026.pdf'), '-'],
                         capture_output=True, check=True).stdout.decode('utf-8')
    if 'The 1st day of January, 2026 is hereby appointed' not in norm(sro):
        sys.exit('commencement day not found in S.I. No. 1 of 2026')

    repo = a.repo
    parent = run(repo, 'rev-parse', 'HEAD').strip()
    new = [l.rstrip() for l in run(repo, 'show', f'{parent}:{ACT_COPY}').split('\n')]
    end = max(i for i, l in enumerate(new) if l.startswith('So help me God'))
    new = [l for l in new[:end + 1] if l.strip() and not l.startswith('Constitution of Antiguaand Barbuda')]
    act_n = norm(act).replace('Constitution of Antiguaand Barbuda (Amendment) Act, 2025. 6 No. 22 of 2025. ', '')
    start, last = 'Oath (or Affirmation) of Allegiance', 'So help me God (To be omitted in affirmation).'
    seg = act_n[act_n.find(start):act_n.rfind(last) + len(last)]
    # From the first oath heading on. pdftotext joins a word broken by a hyphen at a line end, so the comparison
    # does too; the Act prints the three heading lines in another order, so they are checked word by word.
    ours = norm(re.sub(r'-\n', '', '\n'.join(new[3:])))
    heads = norm(' '.join(new[:3]))
    ok = ours == seg and all(w in act_n for w in heads.split(' '))
    print(f'new Schedule 3: {len(new)} lines; oaths text {"equals" if ours == seg else "DIFFERS from"} the Act '
          f'({len(ours)} characters)')
    if not ok:
        for i, (x, y) in enumerate(zip(ours, seg)):
            if x != y:
                sys.exit(f'differs at {i}: ours {ours[i-40:i+40]!r} act {seg[i-40:i+40]!r}')
        sys.exit('new Schedule 3 does not match the Act')

    old = run(repo, 'show', f'{parent}:{TARGET}').split('\n')
    if not old[0].startswith('SCHEDULE 3 TO THE CONSTITUTION'):
        sys.exit(f'{TARGET} does not start with Schedule 3')
    cut = next(i for i, l in enumerate(old) if l.startswith('Transitional'))
    text = '\n'.join(new + [''] + old[cut:])
    oid = run(repo, 'hash-object', '-w', '--stdin', data=text.encode('utf-8')).strip()
    tree = run(repo, 'rev-parse', f'{parent}^{{tree}}').strip()
    tree = put(repo, tree, TARGET.split('/'), oid)
    script = run(repo, 'hash-object', '-w', '--stdin', data=Path(__file__).read_bytes()).strip()
    tree = put(repo, tree, ['tools', 'constitution', 'append.py'], script)
    msg = (
        'Constitution: Schedule 3 (oaths) replaced by the Constitution of Antigua and Barbuda (Amendment) Act, 2025\n\n'
        'Section 2 of Act No. 22 of 2025 repeals Schedule 3 to the Constitution (section 127(1)) and replaces it: the\n'
        'oath of allegiance is now to the State of Antigua and Barbuda, its Constitution and laws, no longer to the\n'
        'Crown; the oaths of office and secrecy are reworded. constitution/schedule-02.md, which holds Schedule 3\n'
        'before the transitional provisions, now carries the new text; the transitional provisions are unchanged.\n'
        'Passed by the House on 15 and the Senate on 17 December 2025; published in the Official Gazette Vol. XLV\n'
        'No. 66 of 18 December 2025; in operation from 1 January 2026 under S.I. No. 1 of 2026 (made 8 January 2026).\n\n'
        'Law: Constitution of Antigua and Barbuda (Amendment) Act, 2025 (No. 22 of 2025)\n'
        'Kind: constitution\n'
        'Enacted: 2025-12-17\n'
        'Published: 2025-12-18\n'
        'In-force: 2026-01-01\n'
        'In-force-basis: S.I. No. 1 of 2026, the Date of Commencement Order, appoints 1 January 2026\n'
        f'Source: {ACT_URL}\n'
        f'Commencement-source: {SRO_URL}\n')
    cdate = a.date or dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()
    env = {'GIT_AUTHOR_NAME': AUTHOR[0], 'GIT_AUTHOR_EMAIL': AUTHOR[1], 'GIT_AUTHOR_DATE': '2026-01-01T12:00:00-04:00',
           'GIT_COMMITTER_NAME': COMMITTER[0], 'GIT_COMMITTER_EMAIL': COMMITTER[1], 'GIT_COMMITTER_DATE': cdate}
    commit = run(repo, '-c', f'user.name={COMMITTER[0]}', '-c', f'user.email={COMMITTER[1]}', 'commit-tree', tree,
                 '-p', parent, data=msg.encode('utf-8'), env=env).strip()
    print(commit)
    if not a.dry_run:
        run(repo, 'update-ref', 'refs/heads/main', commit)
        print('main ->', commit)


if __name__ == '__main__':
    main()
