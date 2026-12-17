# Structure

The law of Antigua and Barbuda, laid out by type and year. No folder holds more than 1,000 entries.

```
constitution/                         The Constitution (Cap. 23: the Antigua and Barbuda Constitution Order 1981,
                                      Constitution in Schedule 1), one file per section
revised-laws/cap-NNN-<slug>/          A chapter of the Revised Edition of the Laws of Antigua and Barbuda
                                      (Cap. 1 to Cap. 4xx), one file per section
revised-laws/cap-NNN-<slug>/subsidiary/<slug>/
                                      Subsidiary legislation printed under that chapter in the Revised Edition
acts/<year>/<NNN>-<slug>/             An Act of Parliament as enacted: Act No. NNN of <year>; <slug>/ alone where
                                      the folder name carries no number
                                      (acts/2013/electronic-evidence-act/, acts/2025/constitution-schedule-3/)
subsidiary/<year>/<NNN>-<slug>/       A statutory instrument (order, regulations, rules, notice, proclamation,
                                      resolution): S.I. No. NNN of <year>; <slug>/ alone where the number is not known
```

Files in each folder: `preamble.md` (title, enacting words and anything before section 1), `section-NNN.md` (one per
section, `section-012a.md` for section 12A), `schedule-NN.md` (one per schedule, in order). Where the text layer has no
section numbering to split on, the whole text is in `text.md`.

## Commits

One commit per version, dated noon America/Antigua (UTC-04:00) on the day the version took effect. Every commit carries:

- `In-force:` the day (YYYY-MM-DD) and `In-force-basis:` how it was found (commencement day in the text, date of
  commencement printed under the long title, Gazette day, assent day, day made; or a stated placeholder);
- `Text-source:` `PDF text layer` (born-digital) or `publisher OCR` (the text layer the publisher made over page scans;
  no OCR is run for this repository);
- `Source:` the laws.gov.ag PDF and `Source-sha256:` its hash.

The author is the law that made the version (`Act No. 16 of 1998`, `S.I. No. 7 of 2009`); Revised Edition texts are
credited to `Revised Edition of the Laws 1992` and dated 1 January 1992 (a placeholder: the PDFs state no date), or to
31 December of the latest year whose amending laws a chapter cites.

Instruments with no text layer (page scans only), with no date, or duplicated uploads are not committed; they are
listed with the reason in `data/held.json`.

## Layout changes

On 17 December 2026 the last two law folders at the top of the repository moved into `acts/`, beside the
other Acts of their year: `electronic-evidence-act/` (Act No. 11 of 2013) to `acts/2013/electronic-evidence-act/`
and `constitution-schedule-3/` (Act No. 22 of 2025, which replaces Schedule 3 of the Constitution) to
`acts/2025/constitution-schedule-3/`. The move is one commit of pure renames (`Kind: documentation`); commits before
it hold the two Acts at their old paths. `data/paths.json` maps each old folder (the act id) to its folder now;
`tools/on.py` reads a law by either name and follows its history across the move.

## Corpus

global-law reads this repository as `ag/national/acts`.
