# Antigua and Barbuda: law history in git

<picture>
<source media="(prefers-color-scheme: dark)" srcset="data/effort-dark.svg">
<img alt="Antiguan and Barbudan law in this repository: what it holds, changes by the year they took effect, completeness against the official sources, and the correctness of what is held" src="data/effort-light.svg" width="880">
</picture>

The law of Antigua and Barbuda as a git history: one file per section, one commit per version on the day it took effect, and the law that made each change as the commit's author. `git blame` names the law behind every line; `git log` lists every change to a section; picking a date gives the text in force that day.

Part of [lexifina/global-law](https://github.com/lexifina/global-law), one git history for every country's law: this is Antigua and Barbuda's national law, which global-law reads at `antigua-and-barbuda/national/acts/`.

**What is in it now:** the Constitution (Cap. 23), 464 chapters of the Revised Edition of the Laws, 723 Acts of 1993 to 2026 as enacted and 979 statutory instruments, from laws.gov.ag, each in the version the site publishes. Layout in [`STRUCTURE.md`](STRUCTURE.md); how it was built in [`REPRODUCE.md`](REPRODUCE.md).

Folders by type and year: `constitution/`, `revised-laws/cap-NNN-<slug>/`, `acts/<year>/<NNN>-<slug>/` and `subsidiary/<year>/<NNN>-<slug>/`, one file per section (`constitution/section-001.md` is section 1 of the Constitution), with `preamble.md` and `schedule-NN.md`.

The text is in English, the official language, as the PDFs' own text layer gives it. The Revised Edition layer is the publisher's OCR of the 1992 page scans, taken as served with its recognition errors; marginal notes sit inside the section text.

## Questions as git commands

| Question | Command |
| --- | --- |
| Every change to section 1 of the Constitution | `git log -p --word-diff -- constitution/section-001.md` |
| Which law wrote each line of it? | `git blame constitution/section-001.md` |
| Every Act of 2025, with the day each took effect | `git log --format="%h %(trailers:key=In-force,valueonly,separator=) %an" -- acts/2025` |
| Section 1 of the Constitution as recorded on 1 June 2026 | `git show $(git rev-list -1 --before=2026-06-01 main):constitution/section-001.md` |

**Outside git**, we also host this record publicly, for free:

- **[Ask Claude about the law of Antigua and Barbuda](https://global-law.lexifina.com/v1/try_claude?country=antigua-and-barbuda)**: opens Claude with a first question ready.
- **[Ask ChatGPT](https://global-law.lexifina.com/v1/try_chatgpt?country=antigua-and-barbuda)**: the same question in ChatGPT.
- **[Search the law of Antigua and Barbuda on our site](https://lexifina.com/law?country=antigua-and-barbuda&q=electronic+record)**: a search for "electronic record", with each provision's text and its versions, no account needed.
- **[Developer REST API](https://global-law.lexifina.com/v1/search_law?query=electronic+record&jurisdiction=antigua-and-barbuda)**: the same search as JSON, with no key. See the [documentation here](https://lexifina.com/api/global-law).

Both assistants read the record through the free Global law connector (MCP, `https://global-law.lexifina.com/mcp`); the first time, the chat gives you the link that adds it. Ask in English.

**Host it yourself easily.** All it takes is git and Python, and the tools run on your machine:

```sh
git clone --depth 1 https://github.com/lexifina/global-law && cd global-law
python3 tools/countries.py add antigua-and-barbuda/national/acts
python3 tools/law.py show 2026-01-01 antigua-and-barbuda/national/acts/constitution/section-001.md
```

Opened in Claude Code, Cursor, VS Code or Codex, the clone also starts a local MCP server with the same tools ([MCP.md](https://github.com/lexifina/global-law/blob/main/MCP.md)).

## Dates

Each commit is dated at noon, America/Antigua, on the day the version took effect, and carries it in its `In-force:` trailer, with `In-force-basis:` saying how it was found:

- an Act: the commencement day it states, else the date of commencement printed under its long title, else the Gazette day, the Governor-General's assent or the day it passed Parliament;
- a statutory instrument: the commencement day it states, else the Gazette day or the day it was made;
- the Revised Edition (and the Constitution as printed in it): 1 January 1992, a placeholder, as its PDFs state no date; a chapter that cites amending laws after 1992 is dated 31 December of the latest such year;
- where no day is found, 31 December of the instrument's year, marked as a placeholder (55 commits).

Acts are credited to themselves (`Act No. 16 of 1998`), instruments likewise (`S.I. No. 7 of 2009`), and the Revised Edition to `Revised Edition of the Laws 1992`.

## How it is checked

- Every commit names its source PDF and its sha256 (`Source:`, `Source-sha256:`) and how its text was read (`Text-source:`).
- 95 texts first committed with a faulty section split were re-split; each correction is its own commit with `Kind: correction` and `Corrects:` naming the commit it corrects.
- History is append-only: `tools/ab_build.py` adds new instruments on top and never rewrites a published commit.
- [vulnerabilities/](vulnerabilities/): possible drafting mistakes in this law, found by global-law's detectors and checked by hand. Not run yet.

## What it does not show

- **Instruments with no text layer.** 1,080 PDFs on the site are page scans with no text; no OCR is run here, so they are not included. They, the 74 links that return 404, duplicate uploads and the rest are listed with the reason in [`data/held.json`](data/held.json).
- **Amendments applied.** Each Act is as enacted and each Revised Edition chapter as the site prints it; later amendments are separate Acts in `acts/`, not applied to the text. The Constitution is the Revised Edition text: the 2025 replacement of Schedule 3 is in `acts/2025/` but not applied.
- **A proofread Revised Edition.** Its text is the publisher's OCR, with misread letters and numbers; a section whose number was misread sits inside the section before it (in the Constitution, sections 110 to 127 sit in section 109).
- **Case law.** Judgments are kept separately.

## Sources

| Source | Kind | Past versions | Notes |
| --- | --- | --- | --- |
| [Laws of Antigua and Barbuda](https://laws.gov.ag) (Government of Antigua and Barbuda) | Official legislation site | no dated versions: Acts and instruments as made, and the 1992 Revised Edition, as PDF | Read on 26 November 2026 through its media library; Revised Edition PDFs carry the publisher's OCR text layer; many older instruments are scans with no text |

## Licence

See [`LICENSE`](LICENSE). The site states no licence for the legal text, and the Government of Antigua and Barbuda does not endorse this repository; Lexifina's own contributions (the arrangement of the history, the commit messages and the tools) are dedicated to the public domain under CC0 1.0.

No AI model wrote, translated or corrected legal text, and none runs at build time; the scripts were written by an AI model, which also chose the sources and some of the acts and reviewed their dates and scope. No OCR is run here.

## Visualisations

- [visualisations/](visualisations/): charts drawn from this repository. Not drawn yet.

## More

From [lexifina/global-law](https://github.com/lexifina/global-law):

- [FEATURES.md](https://github.com/lexifina/global-law/blob/main/FEATURES.md): every feature, and what every corpus must support (`git blame`, `law.py`, the MCP tools)
- [FAQ.md](https://github.com/lexifina/global-law/blob/main/FAQ.md): questions and answers · [CONTRIBUTING.md](https://github.com/lexifina/global-law/blob/main/CONTRIBUTING.md): proposing changes · [MCP.md](https://github.com/lexifina/global-law/blob/main/MCP.md): the MCP server · [REPRODUCE.md](https://github.com/lexifina/global-law/blob/main/REPRODUCE.md): how it was built · [CHANGELOG.md](https://github.com/lexifina/global-law/blob/main/CHANGELOG.md)
- [FRESHNESS.md](https://github.com/lexifina/global-law/blob/main/FRESHNESS.md): how current each corpus is · [Monitoring](https://github.com/lexifina/global-law/tree/main/monitoring): whether updates are running · [WATCHING.md](https://github.com/lexifina/global-law/blob/main/WATCHING.md): how each official source is watched for changes
- [performance/](https://github.com/lexifina/global-law/tree/main/performance): how fast the tools are, measured
- [visualisations/](https://github.com/lexifina/global-law/tree/main/visualisations): charts and bridges across the world's law
- [Vulnerabilities](https://github.com/lexifina/global-law/tree/main/vulnerabilities): mistakes in legislation as published
