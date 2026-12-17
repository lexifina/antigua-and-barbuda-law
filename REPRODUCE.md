# How this repository was made (Antigua and Barbuda)

Rebuilt on 26 November 2026 into the type/year layout described in [`STRUCTURE.md`](STRUCTURE.md). The history
before commit `529f198` (nine acts in flat folders, built from a corpus file by `tools/build.py`) is kept as it was
published; `529f198` removed those folders, and everything after it is appended by `tools/ab_build.py`. Two more
flat act folders from that corpus stayed at the top level until 17 December 2026, when they moved to `acts/2013/electronic-evidence-act/`
and `acts/2025/constitution-schedule-3/` (`data/paths.json`).

## Source

| Source | Address | Retrieved | Licence |
| --- | --- | --- | --- |
| Laws of Antigua and Barbuda (Government of Antigua and Barbuda) | <https://laws.gov.ag> | 2026-11-26 | No licence or terms stated; robots.txt restricts only `/wp-admin/` |

The site is WordPress. Its media library (`/wp-json/wp/v2/media`, 3,803 files on 26 November 2026) lists every PDF it
serves: the Revised Edition of the Laws (`cap-N.pdf`), the subsidiary legislation printed under each chapter
(`CAP-N-<title>.pdf`), Acts (`aYYYY-N.pdf` to 2016, `No.-N-of-YYYY-<title>.pdf` after) and statutory instruments.
Bills, images, Word files and the "No subsidiary legislation" placeholder pages are not taken.

## Steps

1. `list_media.py`: the media library, 100 entries a request, into `catalogue.json`.
2. `fetch_runner.py`: each PDF, up to 5 requests in flight with a 0.3 s gap and back-off on 429/5xx (the site states
   no crawl delay); pages, text-layer size and a word-quality score are recorded for each file. Order: the
   Constitution, the Revised Edition, Acts, then statutory instruments.
3. `ab_build.py`: one commit per instrument, appended to `main` with `git fast-import` in batches of 300 and pushed
   after each batch (fast-forward only; checked with `git ls-remote`).

No OCR is run. The text is the PDF's own text layer. The Revised Edition PDFs were made with Adobe Acrobat's Paper
Capture (the publisher's OCR of the 1992 page scans); they are taken as served, with their recognition errors, and
tagged `Text-source: publisher OCR`. PDFs with no text layer (page scans only) are not committed; they are listed in
[`data/held.json`](data/held.json) with the reason, as are duplicate uploads and instruments with no date.

## Splitting and dating

- Running heads ("LAWS OF ANTIGUA AND BARBUDA", chapter heads, page numbers) are removed where they recur at the
  top or foot of pages. Marginal notes stay where the text layer places them, often inside a sentence.
- Sections are found as numbered paragraphs at the start of a line ("12. ", "12A. "); the longest ascending run of
  substantial sections is taken, so the arrangement of sections stays in `preamble.md`. Section numbers the text layer
  misreads are not recovered: such a section stays inside the one before it. Schedules follow the last section.
- In-force day, in order: a commencement day stated in the text; the date of commencement printed in brackets under
  the long title; the Gazette day; the Governor-General's assent; the day the Act passed Parliament; the day an
  instrument was made. Each commit's `In-force-basis` trailer says which. Where no day is found, 31 December of the
  instrument's year is used and the trailer says it is a placeholder.
- The Revised Edition is dated 1 January 1992, a placeholder: its PDFs state no date. A chapter whose text cites
  amending laws after 1992 is dated 31 December of the latest such year.

## Corrections

95 texts committed in the first batch were re-split by `tools/resplit.py` after the splitter was corrected (it had
taken the arrangement of sections for the body in some chapters). Each correction is its own commit with
`Kind: correction` and a `Corrects:` trailer naming the commit it corrects, dated like it; the wording is unchanged.
