# Source files

Everything needed to rebuild the Bar Card and the Google Sheet workbook.

| Folder | What it is |
|---|---|
| `card/bar_card_template.html` | The Bar Card page: layout, rules text, `VERSION` and the handicap math. |
| `card/card.css` | The card's styles. |
| `card/card.js` | Everything the card does on the phone: lineup, Swap, stats panel, Compare, update banner. |
| `card/teams.json` | Team rosters and captains (captain first). Edit this when a captain or roster changes. |
| `card/data.json` | Stats snapshots, schedule, subs, chart settings, player stats. Rewritten by the weekly update. |
| `card/build_card.py` | Puts the pieces together: `index.html` at the top of the repo (the live card) and `report/index.html` (the live report). |
| `report/report_template.html` | The weekly report page. |
| `report/weeks.json` | The report's data, one entry per week. Rewritten by the weekly update. |
| `card/test_calc.js` | Quick check that the math still matches the workbook (Rensch 433, Dirks 485, Cordrey 413, Dirks 461). |
| `workbook/build_workbook.py` | Builds `Cheers_Monday_Handicap_and_Ranking.xlsx` (needs Python + openpyxl). |
| `workbook/setup_sheet.gs` | Apps Script that adds hover notes and dropdowns after importing into Google Sheets. |
| `weekly/weekly_update.py` | The Tuesday update: DartConnect results -> stats snapshot, Player of the Week, report, Sheet CSV, audit, Beth's draft. Run by `.github/workflows/weekly-update.yml`. |
| `data/matches/` | Saved DartConnect match data (names, turns, handicaps), one file per match. A saved match is read again automatically if DartConnect's legs won change. For any other correction, delete that match's file and press Run workflow. |
| `data/` | DartConnect League Portal exports (stats, schedule, rosters/captains; no contact info). |
| `analysis/wednesday/` | The scripts and notes behind the Wednesday write-up: they download the season from DartConnect, rescore it with Monday's rules, check the ADA handicap rule and rating, and redraw the three charts. See its README. |

## Rules (card and workbook must agree)
See DECISIONS.md for the full rules. In short:
- 501, singles and doubles: the lower side starts at 501 x (lower / higher), rounded, no lower than 326. Doubles use team average 3DA.
- Cricket: the lower team gets 21 x (1 - lower / higher team average MPR) free marks, rounded, up to 7.
- 701: scratch.
- Players with any league stats use them. New players need 3DA and MPR entered.
- ALPR (display only): 3DA / 4 + 1.75 x MPR + 1, rounded. It never sets a handicap or a score.
- Makeup matches use the stats snapshot from before their scheduled night.
- League format: SISO.
