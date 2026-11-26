# Structure

The law of Antigua and Barbuda, laid out by type and year. No folder holds more than 1,000 entries.

```
constitution/                         The Constitution (Cap. 23: the Antigua and Barbuda Constitution Order 1981,
                                      Constitution in Schedule 1), one file per section
revised-laws/cap-NNN-<slug>/          A chapter of the Revised Edition of the Laws of Antigua and Barbuda
                                      (Cap. 1 to Cap. 4xx), one file per section
revised-laws/cap-NNN-<slug>/subsidiary/<slug>/
                                      Subsidiary legislation printed under that chapter in the Revised Edition
acts/<year>/<NNN>-<slug>/             An Act of Parliament as enacted: Act No. NNN of <year>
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

## Corpus

global-law reads this repository as `ag/national/acts`.
