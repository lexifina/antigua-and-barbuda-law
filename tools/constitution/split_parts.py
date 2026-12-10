"""Splits the parts of the Constitution of Antigua and Barbuda that the first build left run together, without
changing the wording of the law, and commits the result.

    python -X utf8 tools/constitution/split_parts.py [--commit]

What it does (reading the files from HEAD with git, writing them with LF line endings):

1. constitution/section-109.md holds sections 109 to 127 run together, because the publisher's text layer of
   Cap. 23 (https://laws.gov.ag/wp-content/uploads/2018/08/cap-23.pdf) prints several section numbers
   damaged ("0" for 110, "1" for 111, "2" for 112, "1"/"1" for 116). It is cut at the line where each section
   number stands, as the build cut sections 1 to 109 (marginal notes and chapter headings set before a number
   stay with the section before it), into section-109.md ... section-127.md. Each cut is checked: the cut line
   is the expected number, and the section's marginal note or opening words (ANCHORS) follow it.
   Sections 11, 92 and 101 are cut out of section-010.md, section-091.md and section-100.md in the same way
   (EXTRA); the text layer has lost the number and first words of section 92, so its file starts at the first
   surviving words of subsection (1).
2. constitution/schedule-01.md holds Schedule 1 followed by Schedule 2 to the Constitution (provisions of the
   Barbuda Local Government Act, 1976 referred to in section 123(3) to (7)), whose heading the text layer of
   page 122 lacks. Schedule 2 moves to schedule-02.md under the heading "SCHEDULE 2 TO THE CONSTITUTION", as
   the Arrangement (page 9) prints it; the running page header between the two ("CAP. 23) The Anti'ua and
   Barbuda Constitution") is dropped.
3. constitution/schedule-02.md holds Schedule 3 (the oaths, as replaced by Act No. 22 of 2025) followed by the
   transitional provisions, which are Schedule 2 to the Order. Schedule 3 moves to schedule-03.md and the
   transitional provisions to order-schedule-02.md, under the heading "SCHEDULE 2 TO THE ORDER" as the
   Arrangement prints it.
4. Checks that the new files, joined in order, equal the old files apart from the two added headings and the
   dropped page header, and prints "N/N match".
5. --commit: one commit (Kind: correction), author and committer Lexifina, dated now.
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / 'constitution'

# section -> (1-based line in the old section-109.md where its number stands, the number as printed there,
# words that must appear within the next 8 lines)
CUTS = {
    110: (52, '0', 'withhold'),
    111: (102, '1', 'On and after'),
    112: (109, '2', 'The following persons shall become citizens on'),
    113: (156, '113. The following persons shall become citizens at', 'after'),
    114: (188, '114. (1) Subject to the provisions of paragraph', ''),
    115: (249, '115. (1) A person, who on 1st November 1981', 'Dual citizenship'),
    116: (273, '1', 'Without prejudice to and subject'),
    117: (309, '117. Any person not already owing allegiance', ''),
    118: (314, '118. (1) Any reference in this Chapter', 'Interpretation'),
    119: (346, '119. (1)Subject to the provisions of sec-', ''),
    120: (394, '120. (1) Where any question as to the interpretation', 'Reference of'),
    121: (411, '121. Subject to the provisions of section 44', ''),
    122: (429, '122. (1) An appeal shall lie from decisions', ''),
    123: (470, '123. (1) There shall be a Council for Barbuda', ''),
    124: (518, '124. Where by this Constitution the Governor-', ''),
    125: (529, '125. (1) Any person who is appointed or elected', ''),
    126: (547, '126. (1) Where any person has vacated any office', 'Reappointments'),
    127: (564, '127. (1) In this Constitution, unless the context', 'Interpretation'),
}
# Three more sections the build left inside the section before them: (file, section, 1-based line, printed start)
EXTRA = [
    ('section-010.md', 11, 38, '1 . (1) Except with his own consent'),
    ('section-091.md', 92, 32, 'Minister for the time being responsible'),
    ('section-100.md', 101, 42, '0'),
]
HEADER = "CAP. 23) The Anti'ua and Barbuda Constitution"
SCH2 = 'SCHEDULE 2 TO THE CONSTITUTION'
ORDER2 = 'SCHEDULE 2 TO THE ORDER'


def show(path: str) -> str:
    return subprocess.run(['git', '-C', str(ROOT), 'show', f'HEAD:{path}'], capture_output=True,
                          check=True).stdout.decode('utf-8')


def lines_of(text: str) -> list[str]:
    return text.split('\n')


def put(name: str, lines: list[str]) -> None:
    text = '\n'.join(lines).rstrip('\n') + '\n'
    (C / name).write_text(text, encoding='utf-8', newline='\n')


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--commit', action='store_true')
    a = ap.parse_args()
    ok, total = 0, 0

    # 1. sections 109-127
    old = show('constitution/section-109.md')
    L = lines_of(old)
    starts = [1] + [CUTS[n][0] for n in sorted(CUTS)]
    for n, (ln, printed, words) in sorted(CUTS.items()):
        line = L[ln - 1].strip()
        if not line.startswith(printed):
            sys.exit(f'section {n}: line {ln} reads {line!r}')
        window = ' '.join(L[ln - 1:ln + 8])
        if words and words not in window:
            sys.exit(f'section {n}: {words!r} not near line {ln}')
    parts = []
    for k, n in enumerate(range(109, 128)):
        a0 = starts[k] - 1
        b0 = starts[k + 1] - 1 if k + 1 < len(starts) else len(L)
        parts.append(L[a0:b0])
        put(f'section-{n:03d}.md', L[a0:b0])
    total += 1
    joined = '\n'.join('\n'.join(p).rstrip('\n') for p in parts)
    ok += joined.rstrip('\n') == old.rstrip('\n') or _same_ws(joined, old)

    # 1b. sections 11, 92 and 101 (92's number and first words are lost in the text layer: its cut is at the
    # first surviving words of subsection (1), "Minister for the time being responsible ... shall cause")
    for f, n, ln, printed in EXTRA:
        src = show(f'constitution/{f}')
        L2 = lines_of(src)
        if not L2[ln - 1].strip().startswith(printed):
            sys.exit(f'section {n}: line {ln} of {f} reads {L2[ln - 1]!r}')
        put(f, L2[:ln - 1])
        put(f'section-{n:03d}.md', L2[ln - 1:])
        total += 1
        ok += _same_ws('\n'.join(L2[:ln - 1] + L2[ln - 1:]), src) and \
            _same_ws((C / f).read_text(encoding='utf-8') + (C / f'section-{n:03d}.md').read_text(encoding='utf-8'), src)

    # 2. schedule 1 / schedule 2
    s1 = lines_of(show('constitution/schedule-01.md'))
    h = s1.index(HEADER)
    sch1, sch2 = s1[:h], s1[h + 1:]
    if not sch2[0].startswith('Section 123(3) to (7)'):
        sys.exit('schedule 2 not where expected')
    put('schedule-01.md', sch1)
    put('schedule-02.md', [SCH2] + sch2)
    total += 1
    ok += _same_ws('\n'.join(sch1 + [HEADER] + sch2), '\n'.join(s1))

    # 3. schedule 3 / transitional provisions (Schedule 2 to the Order)
    s3 = lines_of(show('constitution/schedule-02.md'))
    t = next(i for i, l in enumerate(s3) if l.startswith('Transitional'))
    if not s3[0].startswith('SCHEDULE 3 TO THE CONSTITUTION'):
        sys.exit('schedule 3 not where expected')
    put('schedule-03.md', s3[:t])
    put('order-schedule-02.md', [ORDER2] + s3[t:])
    total += 1
    ok += _same_ws('\n'.join(s3[:t] + s3[t:]), '\n'.join(s3))

    # whole-text check: new files joined equal the old ones, minus the added headings and the dropped header
    new = ''.join((C / f'section-{n:03d}.md').read_text(encoding='utf-8') for n in range(109, 128))
    new_s = ''.join((C / f).read_text(encoding='utf-8') for f in
                    ('schedule-01.md', 'schedule-02.md', 'schedule-03.md', 'order-schedule-02.md'))
    old_s = show('constitution/schedule-01.md') + show('constitution/schedule-02.md')
    whole = _norm(new) == _norm(old) and \
        _norm(new_s.replace(SCH2, '', 1).replace(ORDER2, '', 1)) == _norm(old_s.replace(HEADER, '', 1))
    print(f'{ok}/{total} match; whole text equal: {whole}; sections now {len(list(C.glob("section-*.md")))}')
    if ok != total or not whole:
        return 1
    if a.commit:
        env = dict(os.environ, GIT_AUTHOR_NAME='Lexifina', GIT_AUTHOR_EMAIL='antigua-and-barbuda-law@lexifina.com',
                   GIT_COMMITTER_NAME='Lexifina', GIT_COMMITTER_EMAIL='antigua-and-barbuda-law@lexifina.com')
        env.pop('GIT_AUTHOR_DATE', None)
        env.pop('GIT_COMMITTER_DATE', None)
        msg = ('Constitution: sections 11, 92, 101, 110-127 and the schedules as separate files\n\n'
               'Sections 110 to 127 (run together in section-109.md) and 11, 92 and 101 get their own files;\n'
               'Schedule 2 to the\n'
               'Constitution leaves schedule-01.md for schedule-02.md; Schedule 3 moves to schedule-03.md and the\n'
               'transitional provisions (Schedule 2 to the Order) to order-schedule-02.md. The wording of the law\n'
               'is unchanged; the two schedule headings are the Arrangement\'s, and one running page header is\n'
               'dropped. Reproduce with tools/constitution/split_parts.py.\n\n'
               'Kind: correction\n'
               'Source: https://laws.gov.ag/wp-content/uploads/2018/08/cap-23.pdf\n')
        subprocess.run(['git', '-C', str(ROOT), 'add', '--sparse', '-A', '--', 'constitution',
                        'tools/constitution/split_parts.py'], check=True, env=env)
        subprocess.run(['git', '-C', str(ROOT), '-c', 'user.name=Lexifina', '-c',
                        'user.email=antigua-and-barbuda-law@lexifina.com', 'commit', '-q', '-F', '-'],
                       input=msg.encode('utf-8'), check=True, env=env)
    return 0


def _norm(s: str) -> str:
    return re.sub(r'\s+', ' ', s).strip()


def _same_ws(a: str, b: str) -> bool:
    return _norm(a) == _norm(b)


if __name__ == '__main__':
    sys.exit(main())
