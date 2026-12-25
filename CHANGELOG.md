# Changelog

Every release of the Bar Card, newest first. The version is shown at the bottom of the card, and each weekly handicap audit records which version the league was using.

To release: bump `VERSION` in `source/card/bar_card_template.html`, add an entry here, and use the version in the commit message.

## v0.12.9 beta – 24 Dec 2026
- **Stats panel, "How week N was scored":** the "each on average" figures now show two decimals (5.93, not 5.9), so multiplying them back by the number of turns gets close to the points shown. The footnote says averages are rounded. The Skill line now says what it counts: the turns where the league-median credit was more than the personal credit. The "How a turn earns points" note adds that a turn that beat your own median usually adds nothing under Skill, which mostly helps turns below your median that still beat the league's. The Big shots line now spells out its sum (for example "8 big turns: 7 worth 1 point each + 1 worth 2 points") instead of "7 × 1 + 1 × 2". The panel's wording follows whose stats are shown: it says "your" only on your own stats (after "This is me") and the player's first name otherwise, so looking up Matthew no longer shows "Your best turns". The Highlights list shows each week once, with all of that week's scores (for example "Week 6: 140, 125, 123") instead of a row per score.
- No change to handicaps or scores.

## v0.12.8 beta – 22 Dec 2026
- **Night list:** the card no longer offers nights that are over. A past night now appears, marked "(makeup)", only while it still has a match waiting for its score, and then lists only the matches still waiting. Played and settled matches are not offered. The next league night and later nights show as before.
- No change to handicaps or scores.

## v0.12.7 beta – 15 Dec 2026
- **Wording:** the stats panel's note about dividing by turns, and the same sentence in DECISIONS.md, no longer say "a long night of doubles and a short night of singles" (everyone plays the same 11 legs). They now say why turns differ: legs run to different lengths, so players throw about 55 to 110 turns a night, and dividing keeps extra turns from adding up to a higher score.
- No change to handicaps or scores.

## v0.12.6 beta – 15 Dec 2026
- **Disclaimer:** the end of "The rules in brief" now says the Bar Card is an independent league project, not affiliated with or endorsed by the ADA, NDA, DartConnect or DARTSLIVE, and that the names used belong to their owners. The same notice is in README.md, DECISIONS.md, the Scoring v2 proposal, the Wednesday write-up and (through update_2026-12-15.gs) the Sheet's How It Works tab.
- **Docs:** DECISIONS.md is restructured: the rules at a glance, then the decisions under "For consideration", then how each rule works, with background and history at the end. The Scoring v2 proposal was folded into DECISIONS.md and the Wednesday write-up and left as a short pointer. "Playing above your median" replaces "beat your own normal", with a plain explanation of median versus mean.
- No change to handicaps or scores.

## v0.12.5 beta – 15 Dec 2026
- **ALPR:** the constant is now 1 instead of 1.25 (ALPR = 3DA ÷ 4 + 1.75 × MPR + 1). On the full Wednesday season (261 weekly ADA ratings, 20 regulars) it matches the ADA's number exactly 47% of the time instead of 39%, and is within 1 point 92% of the time. Six of Monday's 23 players with stats show one point lower (for example Karlton Zeitz 18 to 17). Still display only: it never sets a handicap or a score.
- **Docs:** DECISIONS.md and the Scoring v2 proposal corrected: the earlier "3 / 5 / 9" split of Wednesday weekly winners could not be reproduced; the full-season figure is 3 / 1 / 14 by ADA rating group. The Wednesday write-up now covers all 18 weeks.
- **Sheet:** source/workbook/updates/update_2026-12-15.gs, run once at the laptop, changes the formula in the ALPR row of How It Works and adds an "About the names" row with the independence notice.
- No change to handicaps or scores.

## v0.12.4 beta – 15 Dec 2026
- **Byes:** the Match section shows "Bye this week: [team]" under the board line for the night you pick, so it is clear who isn't playing. If more than one team is on a bye it reads "Byes this week: [team], [team]". Nothing shows on a night with no bye.
- **Docs:** DECISIONS.md records, for discussion, the idea of Player of the Week and MVP awards based on skill with no handicap or personal achievement, and what it would change. It is not adopted.
- No change to handicaps or scores.

## Weekly update fix – 14 Dec 2026
- A match scheduled for today is no longer listed as "waiting". The update now counts a league night from the day after, so a run on match day (before or during the matches) can't put "Not yet played" lines or an amber banner on the card. The scheduled Tuesday runs are unaffected.
- No change to handicaps or scores.

## v0.12.3 beta – 13 Dec 2026
- **Stats panel, "How week N was scored":** the table is now short and shows the working for each part: how many turns beat your median and the average they earned (Personal achievement), how many earned extra for beating the league median (Skill), the big shots (for example 4 × 1 + 1 × 2), the leg-winning turns × 3 and the legs won × 10. The long rules, formulas and median turns moved into a collapsed "How a turn earns points" under the table.
- **Weekly update:** also saves how many turns earned Personal and Skill points and how many big shots of each size. Run it once after this release to fill in past weeks.
- No change to handicaps or scores.

## v0.12.2 beta – 11 Dec 2026
- **Stats panel, "How week N was scored":** rewritten so the numbers add up. Each part now shows its points (not points per 100 turns, which didn't match the explanations), in plain words, with a Total points row and the night score worked out underneath: total points ÷ turns × 100. The "best turns" list below uses the same points. "Personal" is now "Personal achievement", and the Personal and Skill explanations show the median turns being compared with (for example 45 points in 01, 2 marks in cricket). Finishing explains that it is the turn that wins a leg.
- **Weekly report:** the Player of the Week box lists each part on its own line (Personal achievement (vs player median), Skill (vs league median), Big shots, Finishing, Winning), then "Total 302.9 points ÷ 68 turns × 100 = 445". Player names in the report are links: tap one to open that player's stats panel on the card.
- **Card:** a link ending #stats=Player%20Name opens that player's stats panel, and a link ending #stats=Player%20Name&w=3 opens it on week 3's breakdown. In the panel, tap any week in the Player of the Week table to see how that week was scored.
- **Wording:** a cricket finish is now a "game shot" (for example "5-mark game shot") and a 01 finish a "checkout". The report's best turn shows the points it earned.
- **Weekly update:** also saves each night's points, turns and the median turns it compared with, so the report and panel can show them. Run it once after this release to fill in past weeks.
- No change to handicaps or scores.

## v0.12.1 beta – 10 Dec 2026
- **My stats button:** after you tap "This is me", the My stats button in the header is no longer greyed out and can be tapped. The header banner was sitting on top of it.
- **Stats panel on a phone:** the Close button stays visible at the top as you scroll, and the panel now fits the visible screen, so it can't open with Close off the top of the page.
- **Weekly report:** a checkout highlight reads "twice [first name]'s average", for example "twice Mary's average", on every week once the next update runs.
- No change to handicaps or scores.

## v0.12.0 beta – 9 Dec 2026
- **ALPR (ADA-like player rating):** a whole-number estimate of the ADA's PPDA rating, shown next to 3DA and MPR under each player in the lineup, on the stats screen and in comparisons. ALPR = 3DA ÷ 4 + 1.75 × MPR + 1.25, rounded. It is within 1 of the ADA's number about 9 times in 10 and exactly right about half the time. For information only: it never sets a handicap or a score. See DECISIONS.md ("ALPR") and the Wednesday write-up.
- **Rules in brief:** a new line explains ALPR.
- No change to handicaps or scores.

## v0.11.5 beta – 7 Dec 2026
- **Board assignments are live:** the card now reads the Sheet's published Boards Feed, so a drawn or typed board shows as "Match assigned Board-N". Sheet script fixes: the draw now reads the schedule's dates correctly.
- No change to handicaps or scores.

## v0.11.4 beta – 7 Dec 2026
- **Board assignments:** the card shows "Match assigned Board-3" (the venue's own board label) for the selected matchup when one is known, and otherwise keeps the "No board assignments yet" line. A board typed on the Sheet's Boards tab wins, then a board from DartConnect (if it ever provides one), then the Sheet's random draw.
- **Sheet:** a new Boards tab and menu (source/workbook/boards.gs). It lists each venue and its boards (Cheers: Board-1, 2, 3, 4, 6), draws the boards for the night with no repeats, and lets you type over any of them. More venues go in the same table.
- The card reads the Sheet's published Boards Feed tab (BOARDS_URL in source/card/card.js) and remembers the last boards it saw if the phone is offline.
- No change to handicaps or scores.

## v0.11.3 beta – 5 Dec 2026
- **Rules in brief:** a new first line says the handicap is the ADA Neutralizer's method, and names the two differences (cricket uses MPR; head starts are capped) with the reason for the cap. DECISIONS.md, the Sheet's How It Works tab and the Wednesday and Player of the Week write-ups now lead with how closely the rules follow the ADA's, and give a reason beside each difference.
- **Sheet:** the Players and Teams tabs, the Handicap tab's date and week, and the rule-status wording now update themselves from the weekly update (see source/workbook/sheet_automation.gs).
- No change to handicaps or scores.

## v0.11.2 beta – 5 Dec 2026
- **Version names:** rule versions are written "Handicap v1/v2" and "Scoring v1/v2", defined up front in DECISIONS.md. The rest of DECISIONS.md and the card's rules in brief just say handicap and scoring. The card's footer names the versions behind its numbers (Handicap v2 · Scoring v2).
- No change to handicaps or scores.

## v0.11.1 beta – 5 Dec 2026
- **Rule versions named:** rule sets now have numbers instead of "current", "old" or "new". Handicap v1 (weeks 1–2) and Handicap v2 (from week 3); Scoring v1 (weeks 1–3 as first published) and Scoring v2 (five-part, from 4 Dec). DECISIONS.md defines each one up front, with its status. The weekly report names the scoring version, and the Bar Card's footer names the handicap and scoring versions behind its numbers.
- **Weekly update:** reads every set of a DartConnect match (a resumed match is split into sets). No Monday scores changed.
- No change to handicaps or scores.

## v0.11.0 beta – 4 Dec 2026
- **New Player of the Week scoring** (DECISIONS.md item 3). Each night score is now points per 100 turns from five parts: personal (each turn ranked against your own earlier turns, 0–10), skill (a turn below your usual can still earn up to 3 for beating the league's usual turn), big shots (ton or 5 marks +1, 140 or 7 marks +2, 180 or 9 marks +4), finishing (+3 per checkout or cricket close) and winning (+10 per leg won). A high average is no longer a penalty, and no league averages or weighting need re-tuning.
- **Weeks 1–3 rescored** so the season is on one rule. Scores now run about 300–500 instead of about 1,000. Week 1: Josh Bieber (was April Lapthorne). Week 2: Karlton Zeitz (was Sierra Rensch). Week 3 (provisional): Larry Shattuck (was Mary Mejeur).
- **Stats panel** shows how your latest night was scored, part by part. The weekly report shows the winner's five parts, and the fair-play check now counts weekly winners by average group.
- No change to handicaps.

## v0.10.5 beta – 4 Dec 2026
- **Look:** the "Weekly report" button in the stats panel matches the card's (trophy graphic), and the report's "Bar Card" button has the faded dartboard.
- No change to handicaps.

## v0.10.4 beta – 4 Dec 2026
- **Look:** the Weekly report and DartConnect buttons have a title, a short description and a faded graphic (a trophy; a calendar with a dart), like the Player of the Week panel. The header dartboard on the card and the report is faded the same way.
- No change to handicaps.

## Source split – 4 Dec 2026
- The card's styles and scripts moved to `card.css` and `card.js`, rosters to `card/teams.json`, and the report's data to `report/weeks.json` (page: `report_template.html`). `build_card.py` puts them back together, so the live pages are unchanged. Smaller files make each update quicker.

## v0.10.3 beta – 4 Dec 2026
- **Most Valuable Player Season Standings:** the season standings have a new name; weekly winners are still Player of the Week.
- **Subs aren't ranked** in the MVP standings, however many nights they play. They can still win Player of the Week. The weekly report lists their averages under Subs, the card's stats panel says "not ranked (subs aren't ranked for MVP)", and the Sheet's Season Ranking tab shows them in a separate Subs list.
- No change to handicaps.

## v0.10.2 beta – 3 Dec 2026
- **Update banner:** the card and the weekly report check for a newer version or newer stats when you come back to them (and every 5 minutes while open). If there is one, the top banner shows "Updated stats are available" with a Refresh button. The card keeps your night, matchup and lineup through the refresh.
- No change to handicaps.

## v0.10.1 beta – 2 Dec 2026
- **Swap button:** "⇅ Swap" between Player 1 and Player 2 on each side switches them, so the singles order is easy to fix. Works with subs and new players.
- **Report:** the handicap check lists the games whose entered handicaps differed from the card, with a link to the full audit. The weekly pull request lists them too.
- No change to handicaps.

## v0.10.0 beta – 28 Nov 2026
- **Your stats:** tap any player's stat line for their panel: handicap numbers with trend arrows, week by week, Player of the Week standing and how the last score was worked out, highlights.
- **This is me / My stats:** remember yourself on your phone; a My stats button appears in the stats panel at the top.
- **Compare:** side by side with any player, season averages by week, head to head, and the handicaps if you played now.
- **Report:** Highlights and Player of the Week use the same row layout as the standings; title fits at phone width.
- **One handicap rule for every game** (DECISIONS item 1, the ADA Neutralizer method): 501 singles and doubles start at 501 × (lower ÷ higher), no lower than 326; cricket gets 21 × (1 − lower ÷ higher team average MPR) free marks, up to 7, placed anywhere with no more than 2 on one number. Replaces the worksheet charts for 501 doubles and cricket. 701 stays scratch. "How it's calculated" shows the math; the rules in brief are shorter and rewritten (option, cork).

## Weekly update + scoring fix – 28 Nov 2026
- **Weekly update** (`source/weekly/weekly_update.py`, run by a GitHub Action every Tuesday): reads results from DartConnect's public pages, adds the stats snapshot, scores Player of the Week, rebuilds the report and the Sheet's CSV, runs the handicap audit and drafts Beth's message. It opens a pull request; merging it publishes.
- **Makeups:** count in the week they were scheduled; that week's Player of the Week is provisional until the makeup is played, forfeited or dropped.
- **Scoring fix:** blank end-of-leg turns are no longer counted, and the cricket closing bonus goes to the turn that closed the leg. Weeks 1 and 2 corrected; week 2 Player of the Week is Sierra Rensch (was Karlton Zeitz).
- **Closing turns count double** (was 1.5×): a checkout in 01 or the turn that closes a cricket leg earns 2× its points if it beats the player's average.
- **Season standings:** average of your best 10 nights; until you've played 10, all your nights count. Ranked once you've played half the league nights so far (nights for any team count, so subs qualify too).

## v0.9.1 beta – 28 Nov 2026
- **Weekly report link:** a "Weekly report: Player of the Week & standings" button above the DartConnect button opens the report page.
- No change to handicaps.

## Weekly report (beta) – 28 Nov 2026
New page at /report/ (source in `source/report/`).

- Player of the Week, top 5 and every player's night score, with best turns.
- Highlights: 120+ turns, 6+ mark rounds (dart by dart) and checkouts.
- Season standings (best-N average) and team standings (legs won).
- Fair play check by average group, plus the weekly handicap check.
- Week picker with links to each week (?w=1, ?w=2). Weeks 1 and 2 included.

## v0.9.0 beta – 27 Nov 2026
First version for league use (Monday 30 Nov 2026).

- **Game order:** Cricket first, then 501 doubles, 501 singles and 701, each with "How it's calculated".
- **Lookup charts:** spot and marks charts with tonight's row highlighted.
- **Singles rule confirmed:** 501 × (lower 3DA ÷ higher 3DA), per the DartConnect worksheet.
- **New players:** enter name, 3DA (10–100) and MPR (0.10–6.00) in place; the old "assumed strong" handicap is removed.
- **Layout:** HOME/AWAY labels, captain marked (C), full names, uniform result tiles, collapsible rules, phone layout fixes, light/dark header.
- **Throwing order:** 'option' note in the Cricket panel, defined in the rules (cork; ties re-cork in reverse order).
- **Version and beta notice** shown on the card.
- Stats through Mon 23 Nov 2026 (2 nights).

## v0.1 beta – 26 Nov 2026 (unversioned)
First public test on GitHub Pages.

- Night and matchup from the DartConnect schedule; lineup with captain as Player 1.
- 501 doubles spot, cricket marks, singles starts; "How it's worked out" math.
- New players and subs treated as strong players (singles scratch).
- Dartboard header, light/dark mode, beta tag, QR code.

## Planned for v1.0
- Rules committee sign-off on the open items in DECISIONS.md.
- A few clean weekly handicap audits.
