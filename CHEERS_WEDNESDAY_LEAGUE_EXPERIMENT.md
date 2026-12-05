# Cheers Wednesday League: an experiment

Dec 4, 2026 · @Karlton Zeitz

## Summary

The Wednesday Cheers doubles league is handicapped, but the stronger side still wins most legs, and its Member of the Week points mostly reward raw scoring. We pulled the whole Summer/Fall 2026 season from DartConnect (17 nights, 85 matches, 918 legs), matched it against 31 ADA report screenshots, and rescored it with the Monday rules.

1. **Handicaps:** Wednesday uses the ADA Neutralizer: 501 × (lower ÷ higher) with whole-number PPDA ratings that change weekly, and cricket marks from the same PPDA ratings. This reproduces about 4 in 5 head starts exactly.
2. **Leg results:** the weaker side won 35% of cricket legs, 47% of 501 legs and 29% of 701 legs. Fair would be 50%.
3. **Team standings follow skill:** team average and legs won per match correlate at 0.69.
4. **Member of the Week (MOTW) favours stronger players:** points rise about 7 per point of 01 points-per-dart, and the higher-rated third averages 113 a week against 78 for the lower third (38% apart).
5. **Monday rules applied to Wednesday:** spread the weekly wins across all levels (Joseph Chavez won 3 weeks), but as written they penalise a high average: Wednesday's MOTW leader, Bleu Patino, finishes last. Scoring each turn by the player's own percentile removes the penalty in both leagues, and whether the MVP should reward a high average is now an open question.

## The data

The league is a division of the American Darters Association on DartConnect: **802 SF26 WED CHEERS DBLS 5NEUT**, season Summer/Fall 2026 ([DartConnect TV](https://tv.dartconnect.com/league/ada/matches/24394)). It is unlisted under its own name, so it does not show in a search for "Cheers".

| What | Count |
|---|---|
| Teams | 10 |
| League nights played (Aug 5 – Dec 2) | 17 of 18 |
| Matches with turn-by-turn data | 85 |
| Legs (cricket / 501 / 701) | 918 (335 / 500 / 83) |
| Players (regulars and subs) | 33 |
| ADA report screenshots transcribed | 31 |

The format is the same 11 legs as Monday: cricket in legs 1, 2, 5 and 9, 501 doubles in 3 and 7, 501 singles in 4, 6, 8 and 10, and 701 in leg 11. Every leg's turns, handicap and winner came from the public DartConnect recaps. Players' averages were worked out from those turns because DartConnect's season leaderboard for this division is incomplete.

The ADA screenshots cover weeks 9 to 17: weekly MOTW lists with each player's PPDA rating, running MOTW totals, and division standings with team points per week. They were cross-checked against each other: summaries rise by exactly each week's points, and team points per week add to the totals.

## How Wednesday handicaps work

Wednesday uses the ADA Neutralizer®, driven by one whole-number rating per player: their **PPDA** (points per dart average), recalculated every week from all their 01 and cricket games ([ADA rulebook](https://www.adadarters.com/wp-content/uploads/2017/03/ADA-Rulebook.pdf), Section IV). Using the ratings printed on the weekly ADA reports, the rule below reproduces the head start entered at the board exactly in most legs.

| Game | What is compared | Head start for the lower side | Exact matches |
|---|---|---|---|
| 501 singles | Each player's PPDA | Starts at 501 × (lower ÷ higher), rounded; no cap | 142 of 173 (82%) |
| 501 doubles | Each team's PPDA total (an odd total goes up to the next even number) | Same formula | 66 of 87 (76%) |
| Cricket | Each team's PPDA total, rounded up to even | 21 × (1 − lower ÷ higher) free marks, rounded | 131 of 175 (75%) |
| 701 | – | Scratch | – |

Most misses are whole matches where one player's rating was a point different from the report, which points to the rating being updated mid-week, not to a different rule. Because ratings move every week, no single fixed rating per player fits the season (that version matched only about 1 in 4).

Two differences from Monday matter:

- **Cricket is handicapped from 01 skill, not cricket skill.** A pair who are stronger at cricket than at 01 gets more help than it needs, and the reverse.
- **There is no cap.** Wednesday head starts reached 240 points; Monday caps at 175.

## How Wednesday points work

**Team points = legs won**, 1 per game, as on Monday. The ADA standings' points per week match the legs each team won in DartConnect, apart from makeup nights.

**Member of the Week (MOTW)** is the individual award. The ADA publishes its shape but deliberately not its values ([ADA Member of the Week](https://americandartsassociation.rsportz.com/pages/memberoftheweek)):

```latex
\text{MOTW} = A\cdot\frac{\text{games won}}{\text{games played}} + B\cdot(\text{game PPDA} - \text{starting PPDA}) + \text{hat tricks} + \text{ton-80s} + \text{nine-marks}
```

We fitted that against 164 player-weeks (weeks 9 to 17) using each player's own turns. What the numbers show:

- **Raw 01 scoring drives it.** A player's 01 points per dart that night, mostly from the singles games, explains about 80% of the weekly MOTW points: roughly 7 points per point of PPD.
- **The "minus your rating" part is weak.** Each rating point costs only about 0.8 MOTW points, nowhere near the 7 that each PPD point earns. So a high-rated player throwing their normal game still scores far more than a low-rated player throwing above theirs.
- **Winning counts little.** Going from no games won to all nine games is worth about 23 points.
- **Cricket barely registers** once 01 scoring is known.

The season MOTW table is a running total, so players who miss nights or sub fall behind regardless of how they throw.

We could not reproduce MOTW to the decimal: the ADA's values are secret and its inputs come from the paper scoresheets, which differ slightly from DartConnect. The remaining error is about ±11 points a week.

## Is the Wednesday league fair?

Not for big skill gaps. With a handicap on, a fair system would give the weaker side about half the legs; overall it won 35% of cricket legs, 47% of 501 legs and 29% of 701 legs (701 is scratch).

*[Embedded chart not included in this export: DartConnect recaps, 835 handicapped and scratch legs; skill gap from season averages.]*

- **501 is fair for close matches and falls away for big gaps:** 54% with a gap under 4 points of 3DA, 32% at 14 or more. Wednesday's head starts at those gaps average 158 points, the same as Monday's rule would give, so the 501 × (lower ÷ higher) formula itself falls short for large gaps.
- **Cricket is under-handicapped:** at a 0.4–0.7 MPR gap Wednesday gave about 3.4 free marks where Monday's rule gives 5.5, and the weaker side won 27%.
- **Team standings follow skill:** team average and legs won per match correlate at 0.69. Duck Farts leads with 7.2 legs a match; the three weakest teams (Caress of Steel, Cognitive Dissonance, Rogue One) are the bottom three.
- **MOTW favours stronger players:** weekly points average 113 for players rated 17 or more, 91 for 14–16 and 78 for 13 or less. Every weekly MOTW from week 9 to 17 went to a player rated 16 or higher.

## The Wednesday season under Monday rules

Under Monday's rules, 13 different players would have won Player of the Week, and the MVP top 5 includes four players averaging under 39 3DA. We used Monday's scoring exactly: points for every turn above your own average, weighting 0.65, 19 points a mark, closing turns doubled, per 80 turns. As the Monday rules say, the league averages come from Wednesday's own week 1 (45.6 3DA, 2.03 marks a turn).

| Week | Night | Player of the Week | Team | Score | Best turn |
|---|---|---|---|---|---|
| 17 | Dec 2 | Joseph Chavez | Rogue One | 1,233 | 126 |
| 16 | Nov 18 | Kevin Tenorio | Bandoleros | 1,287 | 180 |
| 15 | Nov 11 | Larry Shattuck Jr. | Cold Steel | 1,241 | 6 marks to close |
| 14 | Nov 4 | Megan Depperschmidt | Gotta Mark 'Em | 1,172 | 4 marks to close |
| 13 | Oct 28 | Lori Hartley | Spicy Balls | 1,370 | 6 marks |
| 12 | Oct 21 | Ben Newman | Beauty & the Brit | 1,226 | 9 marks |
| 11 | Oct 14 | April Lapthorne | Beauty & the Brit (sub) | 1,429 | 3 marks to close |
| 10 | Oct 7 | Joseph Chavez | Rogue One | 1,370 | 4 marks to close |
| 9 | Sep 30 | Karlton Zeitz | Bandoleros | 1,321 | 5 marks to close |
| 8 | Sep 23 | Jacob Shaw | Rogue One | 1,322 | 5 marks to close |
| 7 | Sep 16 | Kurt Schmelzel | Caress of Steel | 1,293 | 7 marks |
| 6 | Sep 9 | Kevin Tenorio | Bandoleros | 1,487 | 7 marks |
| 5 | Sep 2 | Tim Dalla | Cognitive Dissonance | 1,158 | 5 marks to close |
| 4 | Aug 26 | Joseph Chavez | Rogue One | 1,222 | 100 |
| 3 | Aug 19 | Beth Davis | Beauty & the Brit | 1,603 | 5 marks |
| 2 | Aug 12 | Nathan Markham | Spicy Balls | 1,084 | 180 |
| 1 | Aug 5 | Nathan Markham | Spicy Balls | 986 | out of 130 |

For weeks 9 to 17, where we have both, the ADA's MOTW went to a player rated 16 or higher every week (Bleu Patino four times). Under Monday rules the same nine weeks went to players from 37 to 53 3DA.

**Most Valuable Player standings** (average of best 10 nights, regulars only, at least 9 of 17 nights):

| Rank | Player | Team | Nights | Season 3DA | Standing |
|---|---|---|---|---|---|
| 1 | Kurt Schmelzel | Caress of Steel | 14 | 36.4 | 1,072 |
| 2 | Beth Davis | Beauty & the Brit | 12 | 38.8 | 1,043 |
| 3 | Megan Depperschmidt | Gotta Mark 'Em | 14 | 37.4 | 1,039 |
| 4 | Kevin Tenorio | Bandoleros | 16 | 47.4 | 1,022 |
| 5 | Joseph Chavez | Rogue One | 13 | 37.4 | 1,012 |
| 6 | Tammy Bieber | Cognitive Dissonance | 17 | 37.0 | 998 |
| 7 | Larry Shattuck Jr. | Cold Steel | 14 | 50.4 | 992 |
| 8 | Ryan Quist | Duck Farts | 13 | 39.3 | 980 |
| 9 | Peyton Markham | Gotta Mark 'Em | 14 | 53.2 | 979 |
| 10 | Lori Hartley | Spicy Balls | 13 | 39.2 | 976 |

**The two systems disagree most about Wednesday's current MVP.** Bleu Patino leads the ADA's season MOTW (2,348 points through week 17) but ranks last of the 20 ranked regulars under Monday rules as written (893). Bleu has the third-highest average among regulars (56.7 3DA, 2.41 MPR), so a strong night is measured against a very high bar. With the weighting tuned to 0.4 for this field, Bleu moves up to 9th (958).

**But the weighting needs re-tuning for this field.** At Monday's 0.65 the lower-average players come out ahead: groups average 963 / 905 / 841 (under 36 / 36–45 / 45+ 3DA), 13.5% apart. Lowering the weighting to 0.4 brings the three groups within 2% of each other. At 0.4 the MVP top 5 becomes Peyton Markham, Kevin Tenorio, Larry Shattuck Jr., Nathan Markham and Tim Dalla.

## Does a high average count against you?

Under Monday's scoring as written, yes, and it shouldn't. The Wednesday experiment shows it most clearly: the league's three highest averages finish 17th, 19th and 20th of the 20 ranked regulars.

| Player | Season 3DA | ADA MOTW season rank | Monday MVP rank, weighting 0.65 | Monday MVP rank, weighting 0.4 |
|---|---|---|---|---|
| Bleu Patino | 56.7 | 1st | 20th | 9th |
| Nathan Markham | 58.9 | 2nd | 17th | 4th |
| Peyton Markham | 53.2 | 4th | 9th | 1st |
| Joshua Satrom | 56.8 | 5th | 19th | 13th |
| Ben Newman | 53.2 | 6th | 14th | 6th |

**Why it happens.** Each turn earns (turn − your own average) × (league average ÷ your average)^0.65. A high average is hit twice: a higher bar to beat, and a weighting below 1. On Monday's field the two balance (groups 823 / 803 / 822). On Wednesday's stronger field the same 0.65 over-corrects and the best players sink. A rule that only works once someone tunes a number for each league is fragile.

**Two ways to remove the penalty without tuning.** We rescored both leagues with two alternatives. "Spread" is how far apart the lower, middle and higher-average groups finish (lower is fairer).

| How each turn is scored | Spread, Monday | Spread, Wednesday | Wednesday MVP rank: Nathan / Joshua / Bleu / Peyton |
|---|---|---|---|
| Current: points above your average, weighting 0.65 | 3.5% | 11.6% | 15 / 19 / 20 / 10 |
| How many standard deviations above your own average | 2.8% | 5.2% | 17 / 15 / 20 / 2 |
| Your own percentile: how rare the turn is for you | 1.7% | 2.2% | 3 / 5 / 16 / 2 |

The percentile version is even in both leagues with no per-league setting. A 140 from a 57-average player is judged against that player's own range, not a fixed bar. (These runs score Monday and Wednesday from turn data alone, so the current-rule figures differ slightly from the published fairness check.)

**Bleu still finishes 16th under the percentile version.** That is not a penalty; two other things put Bleu there. Bleu's own history started very high (64.6 and 63.9 3DA on the first two nights, settling near 56), so later excellent nights look ordinary for Bleu. And percentile scoring gives everyone the same expected night score, so the gaps are small: Bleu's best-10 is 2,162 against 2,317 for 2nd place, about half of one player's normal night-to-night swing. Places 2 to 16 come down to form, streakiness and improvement over the season. Any award built only on beating your own normal rewards those, never consistently excellent darts, so the deeper question is what the award should measure.

**Should a high average be an advantage?** Being the better player should count for something. That changes what the awards mean, and the Monday goal of giving lower-average players a real chance has to be weighed against it. Three ways to do it:

1. **Split the awards' jobs.** Player of the Week stays "beat your own normal", so anyone can win a week. MVP becomes "best player of the season": raw scoring plus wins, like the ADA's MOTW. Bleu would lead it.
2. **Blend them for MVP.** MVP standing = half your Player of the Week standing + half your season average, each as a rank. Strong, steady players rise; lower-average players still compete through big nights.
3. **A tilt toward skill.** Score turns by your own percentile, then multiply by (your average ÷ league average) to a small power, so better players carry a modest edge every night.

**Why our fairness check missed it.** The check was meant to stop exactly this, but it had four blind spots:

1. **Three averaged buckets hide a slope.** It compared the average night score of three groups (under 36, 36–45, 45+ 3DA). On Monday those looked level, yet scores still fell 26 points for every 10 points of 3DA. The 45+ bucket lumps a 46 average in with a 59.
2. **It was tuned on too little data.** The 0.65 weighting was picked from Monday weeks 1–2, about 40 player-nights with 11 in the 45+ group, and then checked on that same data.
3. **It checked night scores, not the awards.** Standings average your best 10 nights, which favours players whose nights vary most. On Monday higher averages are much steadier (correlation −0.57), so level night scores can still tilt the standings.
4. **It never looked at the extremes.** On Wednesday the five highest averages score below the league on both average night (859 v 895) and best-10 standing (954 v 991).

| Check | Monday, current | Wednesday, current | Wednesday, percentile |
|---|---|---|---|
| Night score change per +10 3DA | −26 | −49 | −16 |
| Correlation of best-10 standing with average | −0.19 | −0.64 | +0.45 |
| Five highest averages, best-10 v everyone | 850 v 864 | 954 v 991 | 2,261 v 2,234 |

**A better fairness check** would report, every week: the trend line of night score against average (flag it beyond about 5% per 10 points of 3DA); the same for MVP standings, not just night scores; the five highest and five lowest averages against everyone; and any tuning tested on data it was not fitted to, such as the other league.

**No look-back tuning.** The current rule depends on numbers set from early results: the league averages (40.7 3DA, 1.55 marks), the 0.65 weighting and the 19-points-a-mark conversion. Whether they were right only shows after weeks of play, and a different league needs different values. Percentile scoring has none of these. Each turn is ranked against the player's own earlier turns, and percentiles compare across 01 and cricket. Its few fixed numbers (beat your own median, the scale, closing turns doubled) were set once and came out even on both leagues without being fitted to either. The fairness check then becomes a monitor that confirms the rule, not a dial we turn after the fact. A player's first nights still have no history; until they have about two nights, their turns can be compared with the pooled turns of league players at a similar average.

**Credit for skill: points for turns below your own average.** Percentile scoring makes a high average neutral, not an advantage. One idea: also give points for turns below a player's own average that are still good by league standards. A 60 from a 57-average player is a weak turn for them but better than most turns in the league. The reference is the league's own turns so far ("better than X% of this league's turns"), not a fixed league average, so nothing needs tuning. We tested two ways to add it.

**Blend every turn with the league.** Each turn is scored partly against the player's own history and partly against the league. Even a small league share hands the weekly award to the strongest players:

| League share | Change per +10 3DA (Wed) | Wednesday weekly winners, low / mid / high average | Bleu's MVP rank |
|---|---|---|---|
| 0% (percentile only) | −0.8% | 5 / 7 / 5 | 16th |
| 25% | +10.0% | 0 / 4 / 13 | 5th |
| 50% | +20.7% | 0 / 2 / 15 | 2nd |
| 100% (league only) | +42.0% | 0 / 2 / 15 | 2nd |

The reason: a strong player beats the league median on most turns, so league credit piles up every turn, not just on good ones.

**Cushion only the below-average turns.** Turns at or above the player's own median score as now. A turn below it earns a share of what it would earn against the league, and nothing if it is also below the league median. Low- and mid-average players rarely have such turns, so they lose nothing; high-average players get a floor under their off turns:

| Cushion share | Change per +10 3DA (Wed) | Wednesday weekly winners, low / mid / high | Bleu's MVP rank |
|---|---|---|---|
| 0 (percentile only) | −0.8% | 5 / 7 / 5 | 16th |
| ¼ | +0.8% | 5 / 7 / 5 | 13th |
| ½ | +2.3% | 4 / 6 / 7 | 6th |
| 1 | +5.2% | 3 / 4 / 10 | 5th |

A half-share cushion gives the gentle tilt the committee asked for: about 2% more per 10 points of average, Bleu moves to 6th, and every average group still wins weeks. It adds one number (the share) but that number is a policy choice, "how much should skill count", not a value fitted to past results. Monday's three weeks move the same direction but are too few to judge. A third option keeps Player of the Week purely personal and applies a skill credit only to the MVP standing (a 25% blend puts Bleu 5th); that splits the rules between the two awards, which is harder to explain.

Our suggestion is option 1: the easiest to explain, with one award for the night and one for the season. Whichever is chosen, switch Player of the Week to percentile scoring so a high average stops being a penalty, and add the half-share cushion if the committee wants a high average to be a small advantage. This is open for the rules committee to decide.

## What this means for Monday

Monday's approach holds up, with two changes worth taking to the rules committee:

1. **Give more help at large 501 gaps.** Wednesday shows that 501 × (lower ÷ higher) leaves the weaker side at 32% once the gap reaches 14 points of 3DA, and Monday uses the same formula. Options: raise the 175 cap, or add a few points per point of gap above about 10. Monday's own weekly check (leg win rates by gap) will show whether this happens there too.
2. **Stop a high average counting against you.** Score each turn by the player's own percentile instead of the 0.65 weighting: even in both leagues (1.7% Monday, 2.2% Wednesday) with nothing to tune. Then decide what MVP should reward (see the previous section).

Three things Wednesday confirms Monday got right:

- **Cricket handicaps from MPR, not 01 skill.** Wednesday's cricket marks come from PPDA ratings and are about 2 marks short at a 0.4–0.7 MPR gap; the weaker side won 27%.
- **Giving everyone a real chance at Player of the Week.** The ADA's MOTW tracks raw 01 scoring, and every weekly winner from week 9 on was rated 16 or higher.
- **Average of best nights, not a running total.** MOTW's running total penalises byes, missed nights and subs.

## Method notes and caveats

- **Skill measure for fairness:** each side's season average from the turn data (team = average of the two players). It is the best estimate of true skill, but it includes the night being judged.
- **Makeups:** a makeup is counted on the Wednesday of the week it was played. The ADA reports place a few of them in a different week, so weeks 4, 5, 8, 10 and 11 differ slightly between the two.
- **Missing data:** two matches are only partly recorded on DartConnect (4 legs and 1 leg). Player-weeks with fewer than 8 legs were left out of the MOTW fit.
- **ADA reports:** we had weeks 9 to 17 only. Joshua Satrom's running total is off by exactly 3 points in three weeks, and four week-10 scores were entered late; both are in the ADA's own reports.
- **MOTW fit:** a least-squares fit on 164 player-weeks; the remaining error is about ±11 points a week.

Sources: [DartConnect TV, ADA Summer/Fall 2026](https://tv.dartconnect.com/league/ada/matches/24394) · [DartConnect recaps](https://recap.dartconnect.com/) · [ADA League Rules (Neutralizer®)](https://www.adadarters.com/wp-content/uploads/2017/03/ADA-Rulebook.pdf) · [ADA Member of the Week](https://americandartsassociation.rsportz.com/pages/memberoftheweek) · ADA MOTW and Division Standings reports, weeks 9–17 (screenshots).
