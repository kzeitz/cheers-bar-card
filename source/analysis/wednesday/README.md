# Wednesday analysis: the backing material

These scripts produce every number and chart in [the Wednesday write-up](../../../CHEERS_WEDNESDAY_LEAGUE_EXPERIMENT.md). Run from a clean copy of the repo, they reproduce every table in the write-up and the same three charts.

## What is stored, and what isn't

| Material | Where | Note |
|---|---|---|
| The ADA reports, typed in as numbers | `source/data/ada_reports/slice_1.md` to `slice_7.md` | Weeks 1 to 18. The screenshots themselves are not stored. |
| DartConnect match data (turns, handicaps, winners) | **Not stored.** `fetch_season.py` downloads it from DartConnect's public pages | About 1.1 MB for 90 matches, 4 minutes. It lands in `matches/`, which is ignored by git. DartConnect could change or remove pages later, so a re-run may differ slightly. |
| Results (`facts.json`) | **Not stored.** `facts.py` writes it in about a minute | It gathers the numbers behind the write-up's tables and charts. |
| The older Wednesday data (weeks 1 to 17, a different format) | `source/data/wednesday/` | Kept as it was; the scripts here use the freshly downloaded format. |

## How to run

Needs Python 3 and numpy.

1. `python fetch_season.py` downloads all 90 matches into `matches/`.
2. `python facts.py` runs the analysis and writes `facts.json` (a local results file, ignored by git).
3. `python charts.py` redraws the three charts into `out/docs/img/` (copy them to `docs/img/` to publish).

Any script can also be run on its own. Each one prints lines with its own prefix so they are easy to find: `>>` motw_fit, `##` rating_groups, `@@` alpr_constants, `%%` rating_source_checks, `&&` check_ada_transcription.

## What each script backs

| Script | What it does | Where it shows in the write-up |
|---|---|---|
| `fetch_season.py` | Downloads every Wednesday match from DartConnect | The data table |
| `load.py` | Reads the matches; counts a makeup in the week it was played; matches the few names spelled differently by DartConnect and the ADA | Method notes |
| `ada.py` | Reads the typed-in ADA reports: weekly lists, running totals, standings | Everything that uses ADA ratings or MOTW points |
| `check_ada_transcription.py` | Cross-checks the typed-in reports (running totals, team points) | "The data" |
| `hcp.py` | Tests the ADA handicap rule against every starting score and free-mark count | "How Wednesday handicaps work" (693 of 869 legs) |
| `rating_source_checks.py` | Which rating counts on the night: previous week or same week; doubles round-up; one fixed rating | The same section's "two more checks" |
| `skill_and_gaps.py` | Misses that vanish with a one-point rating change; how often the weaker side wins, by skill gap | "How well do the handicaps level the field?" and the first chart |
| `heads_and_parts.py` | Team skill against points; head starts against Monday's rule; the parts of the score by group; the six-player table | The same section and "Why a high rating still helps" |
| `motw_fit.py` | The fit of the ADA's Member of the Week points; points by rating group; the cricket check | "How Wednesday points work" |
| `score.py` | Scoring v2 on Wednesday: weekly winners and the season standings. It reproduces the table published on Dec 4 for weeks 1 to 17 exactly | "The Wednesday season under Monday's Scoring v2" |
| `winners_and_agreement.py` | ADA weekly winners; how closely the standings agree with the ADA's (rank correlation) | The same section |
| `rating_groups.py` | The corrected winner split by ADA rating group (3 / 1 / 14), and the average points by group | The same section, the second chart, and the correction in DECISIONS.md |
| `alpr_fit.py`, `alpr_constants.py` | ALPR against the ADA's ratings; the effect of the constant (1.25, 1, 0.75); head starts built from ALPR; Monday players whose ALPR changed | "Can we reproduce the ADA's player rating?" |
| `facts.py` | Gathers the numbers into `facts.json` | Feeds the tables and charts |
| `charts.py` | Draws the three charts from `facts.json` | The three charts |
| `scoring_v1_recreation.py` | An attempt to re-create the original scoring rule | **Does not reproduce the Dec 4 figures**; see below |

## Caveats

- **The original scoring rule (Scoring v1) could not be re-created** from its written definition: the ranks and the winner split in the Dec 4 analysis don't come out. That is why the write-up keeps its Scoring v1 figures as history, from the first analysis, and says so. `scoring_v1_recreation.py` is kept to show the attempt.
- **Two groupings appear in the scripts.** `winners_and_agreement.py` groups players in thirds by season 3DA; the write-up uses the ADA rating groups in `rating_groups.py` (13 or less, 14–15, 16 or more), because only those reproduce the ADA's own 0 / 0 / 17.
- **The ADA's reports are only as good as their transcription.** The checks in `check_ada_transcription.py` catch typing slips; they cannot catch an error in the ADA's own report (a few exist, noted in the write-up).
- **Monday's numbers** in DECISIONS.md ("For consideration") come from a separate set of one-off calculations that are not stored here.
