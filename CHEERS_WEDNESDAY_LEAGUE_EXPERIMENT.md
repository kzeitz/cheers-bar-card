# Cheers Wednesday League: an experiment

Dec 4, 2026 (ALPR section added Dec 9) · Karlton Zeitz

> **Rule versions used in this doc** (defined in [DECISIONS.md, under Rule versions](DECISIONS.md#rule-versions))
>
> - **Scoring v1:** Monday's original Player of the Week rule. Points for each turn above your own average × (league average ÷ your average)^0.65, closing turns doubled, per 80 turns.
> - **Scoring v2:** the five-part scoring (personal, skill, big shots, finishing, winning), per 100 turns. Monday's rule from 4 Dec, awaiting committee approval.
> - **Handicap v1:** DartConnect's worksheet charts for doubles 501 and cricket (Monday weeks 1–2).
> - **Handicap v2:** one rule for every game: head start = the gap as a share of the game, capped. Monday's rule from Nov 30.
>
> Wednesday's own ADA handicaps and MOTW points are described in their own sections. Scoring and handicaps are versioned separately.

## Summary

Wednesday and Monday play the same game under closely related rules: the same 11-leg format, team points from legs won, and the same ratio rule for 501 head starts. This write-up uses the Wednesday season as a large test of Monday's rules. The two sets of rules agree on the core and differ in a few small ways, each explained below.

The Wednesday Cheers doubles league is handicapped, but the stronger side still wins most legs, and its Member of the Week points mostly reward raw scoring. We pulled the whole Summer/Fall 2026 season from DartConnect (17 nights, 85 matches, 918 legs), matched it against 67 ADA report screenshots (weeks 1 to 17), and rescored it with Monday's rules, including Scoring v2, the Player of the Week scoring Monday has used since 4 Dec.

1. **Handicaps:** Wednesday uses the ADA Neutralizer: 501 × (lower ÷ higher) with whole-number PPDA ratings that change weekly, and cricket marks from the same PPDA ratings. This reproduces about 3 in 4 head starts exactly (588 of 793 legs). That is the same ratio rule Monday uses for 501.
2. **Leg results:** the weaker side won 35% of cricket legs, 47% of 501 legs and 29% of 701 legs. Fair would be 50%.
3. **Team standings follow skill:** team average and legs won per match correlate at 0.69.
4. **Member of the Week (MOTW) follows raw scoring, so stronger players earn more:** points rise about 7 per point of 01 points-per-dart, and players rated 17 or more average 116 a week against 78 for those rated 13 or less (about 50% more).
5. **Monday's rules applied to Wednesday:** under Scoring v2, 11 different players win Player of the Week, every average group wins weeks (3 / 5 / 9 from lower to higher), and the MVP standings line up with the ADA's: Nathan Markham 1st, Bleu Patino 2nd. Scoring v1 put Bleu last, which is why it was replaced.
6. **Player rating:** the ADA's PPDA rating can be estimated from 3DA and MPR (ALPR = 3DA ÷ 4 + 1.75 × MPR + 1.25). It is exactly right about half the time and within 1 point about nine times in ten, which is good enough to show on the card but not to set handicaps (see "Can we reproduce the ADA's player rating?").

## The data

The league is a division of the American Darters Association on DartConnect: **802 SF26 WED CHEERS DBLS 5NEUT**, season Summer/Fall 2026 ([DartConnect TV](https://tv.dartconnect.com/league/ada/matches/24394)). It is unlisted under its own name, so it does not show in a search for "Cheers".

| What | Count |
| --- | --- |
| Teams | 10 |
| League nights played (Aug 5 – Dec 2) | 17 of 18 |
| Matches with turn-by-turn data | 85 |
| Legs (cricket / 501 / 701) | 918 (335 / 500 / 83) |
| Players (regulars and subs) | 33 |
| ADA report screenshots transcribed (weeks 1 to 17) | 67 |

The format is the same 11 legs as Monday: cricket in legs 1, 2, 5 and 9, 501 doubles in 3 and 7, 501 singles in 4, 6, 8 and 10, and 701 in leg 11. Every leg's turns, handicap and winner came from the public DartConnect recaps. Players' averages were worked out from those turns because DartConnect's season leaderboard for this division is incomplete.

The ADA screenshots cover weeks 1 to 17 (every week played so far): weekly MOTW lists with each player's PPDA rating, running MOTW totals, and division standings with team points per week. They were cross-checked against each other: summaries rise by exactly each week's points, and team points per week add to the totals.

## How Wednesday handicaps work

Wednesday uses the ADA Neutralizer®, driven by one whole-number rating per player: their **PPDA** (points per dart average), recalculated every week from all their 01 and cricket games ([ADA rulebook](https://www.adadarters.com/wp-content/uploads/2017/03/ADA-Rulebook.pdf), Section IV). Using the ratings printed on the weekly ADA reports (the preseason ratings for week 1), the rule below reproduces the head start entered at the board exactly in most legs. We compared it with the handicap DartConnect records for each leg, across all 17 weeks. With $L$ the lower side's PPDA and $H$ the higher side's:

```math
\text{501 start for the lower side} = \text{round}\!\left(501\cdot\frac{L}{H}\right) \qquad\qquad \text{free cricket marks} = \text{round}\!\left(21\left(1-\frac{L}{H}\right)\right)
```

| Game | What is compared | Head start for the lower side | Head starts reproduced exactly (legs) |
| --- | --- | --- | --- |
| 501 singles | Each player's PPDA | Starts at 501 × (lower ÷ higher), rounded; no cap | 249 of 325 (77%) |
| 501 doubles | Each team's PPDA total (an odd total goes up to the next even number) | Same formula | 111 of 153 (73%) |
| Cricket | Each team's PPDA total, rounded up to even | 21 × (1 − lower ÷ higher) free marks, rounded | 228 of 315 (72%) |
| 701 | – | Scratch | – |

About 6 in 10 of the 501 misses (70 of 118) disappear if one player's rating is a point different from the report, which points to ratings being updated mid-week, not to a different rule. Because ratings move every week, no single fixed rating per player fits the season (that version matched only about 1 in 6). 42 legs are left out because a sub's rating was not on the reports.

Two small differences from Monday, and why Monday chose differently:

- **Cricket is handicapped from 01 skill, not cricket skill.** A pair who are stronger at cricket than at 01 gets more help than it needs, and the reverse.
- **The ADA's limit is far looser than Monday's cap.** The ADA's 501 chart never starts anyone below 201 (a head start of up to 300 points, 60% of the game). Wednesday's head starts reached 240, so that floor never applied. Monday caps head starts at 175 points, which keeps any team from starting more than about a third of the game ahead, because the biggest gaps tend to come from the shakiest numbers.

## How Wednesday points work

**Team points = legs won**, 1 per game, as on Monday. The ADA standings' points per week match the legs each team won in DartConnect, apart from makeup nights.

**Member of the Week (MOTW)** is the individual award. The ADA publishes its shape but deliberately not its values ([ADA Member of the Week](https://americandartsassociation.rsportz.com/pages/memberoftheweek)):

```math
\text{MOTW} = A\cdot\frac{\text{games won}}{\text{games played}} + B\cdot\left(\text{game PPDA} - \text{starting PPDA}\right) + \text{hat tricks} + \text{ton-80s} + \text{nine-marks}
```

We fitted that against 313 player-weeks (weeks 1 to 17), using each player's own turns from DartConnect and the weekly points on the ADA reports. What the numbers show:

- **Raw 01 scoring drives it.** A player's 01 points per dart that night, mostly from the singles games, explains about 63% of the weekly MOTW points on its own, and 67% with everything else we could measure: roughly 7 points per point of PPD.
- **The "minus your rating" part is weak.** Each rating point costs under half a MOTW point (about 0.4), nowhere near the 7 that each PPD point earns. So a high-rated player throwing their normal game still scores far more than a low-rated player throwing above theirs.
- **Winning counts little.** Going from no games won to all nine games is worth about 21 points.
- **Cricket barely registers** once 01 scoring is known.

The season MOTW table is a running total, so players who miss nights or sub fall behind regardless of how they throw.

We could not reproduce MOTW to the decimal: the ADA's values aren't published and its inputs come from the paper scoresheets, which differ slightly from DartConnect. The remaining error is about ±16 points a week.

## How well do the handicaps level the field?

For close matches, yes; for big skill gaps, less so. With a handicap on, a fair system would give the weaker side about half the legs; overall it won 35% of cricket legs, 47% of 501 legs and 29% of 701 legs (701 is scratch).

![Share of legs won by the weaker side, by skill gap, Wednesday Summer/Fall 2026](docs/img/weaker_side_win_rate.svg)

*DartConnect recaps, 835 handicapped and scratch legs; skill gap from season averages.*

- **501 is fair for close matches and falls away for big gaps:** 54% with a gap under 4 points of 3DA, 32% at 14 or more. Wednesday's head starts at those gaps average 158 points, the same as Monday's rule would give, so the 501 × (lower ÷ higher) formula itself falls short for large gaps.
- **Cricket is under-handicapped:** at a 0.4–0.7 MPR gap Wednesday gave about 3.4 free marks where Monday's rule gives 5.5, and the weaker side won 27%.
- **Team standings follow skill:** team average and legs won per match correlate at 0.69. Duck Farts leads with 7.2 legs a match; the three weakest teams (Caress of Steel, Cognitive Dissonance, Rogue One) are the bottom three.
- **MOTW follows raw scoring, so stronger players earn more:** across all 17 weeks, weekly points average 116 for players rated 17 or more, 92 for 14–16 and 78 for 13 or less (328 player-weeks). Every weekly MOTW from week 1 to 17 went to a player rated 16 or higher.

## The Wednesday season under Monday's Scoring v2

On 4 Dec Monday adopted new Player of the Week scoring (DECISIONS.md item 3). Every turn earns points: **personal achievement** (0–10 per turn, ranked against your own earlier turns, vs the player's median), **skill** (a turn below your median can still earn up to 3 for beating the league's median turn), **big shots** (+1 ton or 5 marks, +2 for 140+ or 7 marks, +4 for 180 or 9 marks), **finishing** (+3 per checkout or cricket close) and **winning** (+10 per leg won). Night score = points ÷ turns thrown × 100. Rescoring Wednesday's season this way, 11 different players would have won Player of the Week, and the MVP standings line up closely with the ADA's season MOTW.

| Week | Night | Player of the Week | Team | Score | Best turn | Scoring v1 |
| --- | --- | --- | --- | --- | --- | --- |
| 17 | Dec 2 | Ben Newman | Beauty & the Brit | 461 | 7-mark round | Joseph Chavez |
| 16 | Nov 18 | Kevin Tenorio | Bandoleros | 461 | 180 | Kevin Tenorio |
| 15 | Nov 11 | Larry Shattuck Jr. | Cold Steel | 468 | 6-mark game shot | Larry Shattuck Jr. |
| 14 | Nov 4 | Peyton Markham | Gotta Mark 'Em | 466 | 5-mark game shot | Megan Depperschmidt |
| 13 | Oct 28 | Peyton Markham | Gotta Mark 'Em | 484 | 140 | Lori Hartley |
| 12 | Oct 21 | Larry Shattuck Jr. | Cold Steel | 474 | 6-mark game shot | Ben Newman |
| 11 | Oct 14 | April Lapthorne | Beauty & the Brit (sub) | 510 | 3-mark game shot | April Lapthorne |
| 10 | Oct 7 | Karlton Zeitz | Bandoleros | 466 | 6-mark game shot | Joseph Chavez |
| 9 | Sep 30 | Karlton Zeitz | Bandoleros | 500 | 5-mark game shot | Karlton Zeitz |
| 8 | Sep 23 | Joshua Satrom | The Dartsiders | 472 | 6-mark game shot | Jacob Shaw |
| 7 | Sep 16 | Karlton Zeitz | Bandoleros | 459 | 7-mark round | Kurt Schmelzel |
| 6 | Sep 9 | Nathan Markham | Spicy Balls | 470 | 6-mark game shot | Kevin Tenorio |
| 5 | Sep 2 | Joshua Satrom | The Dartsiders | 435 | 137 checkout | Tim Dalla |
| 4 | Aug 26 | Nathan Markham | Spicy Balls | 406 | 140 | Joseph Chavez |
| 3 | Aug 19 | Beth Davis | Beauty & the Brit | 460 | 3-mark game shot | Beth Davis |
| 2 | Aug 12 | Ryan Quist | Duck Farts | 452 | 100 | Nathan Markham |
| 1 | Aug 5 | Bleu Patino | Duck Farts | 443 | 5-mark game shot | Nathan Markham |

![Wednesday Player of the Week winners by average group, under each rule](docs/img/potw_winners_by_group.svg)

Across the season the weekly award splits 3 / 5 / 9 across the lower, middle and higher thirds by average (Scoring v1: 8 / 6 / 3). The ADA's MOTW went to a player rated 16 or higher in all 17 weeks (seven different winners; Bleu Patino six times); under Scoring v2 weeks 9 to 17 went to six different players, including April Lapthorne, a sub averaging 37.4. Karlton Zeitz, who did this analysis, wins three Wednesday weeks under Scoring v2.

**Most Valuable Player Season Standings** (average of each player's best 10 nights; regulars who played at least half the nights):

| Rank | Player | Team | Nights | Season 3DA | Standing | Scoring v1 rank | ADA MOTW rank |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Nathan Markham | Spicy Balls | 15 | 58.9 | 419 | 17 | 2 |
| 2 | Bleu Patino | Duck Farts | 15 | 56.7 | 412 | 20 | 1 |
| 3 | Larry Shattuck Jr. | Cold Steel | 14 | 50.4 | 408 | 7 | 8 |
| 4 | Peyton Markham | Gotta Mark 'Em | 14 | 53.2 | 402 | 9 | 4 |
| 5 | Joshua Satrom | The Dartsiders | 16 | 56.8 | 392 | 19 | 5 |
| 6 | Danny Reed | Cold Steel | 16 | 49.3 | 386 | 16 | 3 |
| 7 | Ryan Quist | Duck Farts | 13 | 39.3 | 384 | 8 | 17 |
| 8 | Kevin Tenorio | Bandoleros | 16 | 47.4 | 384 | 4 | 7 |
| 9 | Ben Newman | Beauty & the Brit | 13 | 53.2 | 378 | 14 | 6 |
| 10 | Karlton Zeitz | Bandoleros | 13 | 50.7 | 378 | 15 | 11 |

**Bleu Patino, the ADA's season MOTW leader, is 2nd.** Under Scoring v1 Bleu finished last of the 20 ranked regulars, which is what started the change. Scoring v2's standings and the ADA's agree closely (0.82 on a scale where 1 is the same order), while Scoring v1 nearly reversed them (−0.67). Kurt Schmelzel and Beth Davis, 1st and 2nd under Scoring v1, drop to 16th and 18th: on this stronger field the Scoring v1 weighting over-rewarded lower averages. Ryan Quist (39.3 3DA) in 7th shows the top 10 isn't just the highest averages.

## Does a high average count against you?

*How we got here.* This section looks at Scoring v1, Monday's original rule, which Scoring v2 replaced on 4 Dec, and the options we tested along the way. It's kept to show why Scoring v2 looks the way it does.

Under Scoring v1, yes, and it shouldn't. The Wednesday experiment shows it most clearly: the league's three highest averages finish 17th, 19th and 20th of the 20 ranked regulars.

| Player | Season 3DA | ADA MOTW season rank | Scoring v1 MVP rank (weighting 0.65) | Scoring v1 MVP rank, weighting 0.4 |
| --- | --- | --- | --- | --- |
| Bleu Patino | 56.7 | 1st | 20th | 9th |
| Nathan Markham | 58.9 | 2nd | 17th | 4th |
| Peyton Markham | 53.2 | 4th | 9th | 1st |
| Joshua Satrom | 56.8 | 5th | 19th | 13th |
| Ben Newman | 53.2 | 6th | 14th | 6th |

**Why it happens.** Under Scoring v1, a turn $t$ thrown by a player with average $\bar{x}$, in a league averaging $\bar{L}$, earns

```math
\text{points} = \max\left(0,\; t - \bar{x}\right)\cdot\left(\frac{\bar{L}}{\bar{x}}\right)^{0.65}
```

A high average is hit twice: a higher bar to beat, and a weighting below 1. On Monday's field the two balance (groups 823 / 803 / 822). On Wednesday's stronger field the same 0.65 over-corrects and the best players sink. A rule that only works once someone tunes a number for each league is fragile.

**Two ways to remove the penalty without tuning.** We rescored both leagues with two alternatives. "Spread" is how far apart the lower, middle and higher-average groups finish (lower is fairer).

| How each turn is scored | Spread, Monday | Spread, Wednesday | Wednesday MVP rank: Nathan / Joshua / Bleu / Peyton |
| --- | --- | --- | --- |
| Scoring v1: points above your average, weighting 0.65 | 3.5% | 11.6% | 15 / 19 / 20 / 10 |
| How many standard deviations above your own average | 2.8% | 5.2% | 17 / 15 / 20 / 2 |
| Your own percentile: how rare the turn is for you | 1.7% | 2.2% | 3 / 5 / 16 / 2 |

The percentile version is even in both leagues with no per-league setting. A 140 from a 57-average player is judged against that player's own range, not a fixed bar. (These runs score Monday and Wednesday from turn data alone, so the Scoring v1 figures differ slightly from the published fairness check.)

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

| Check | Monday, Scoring v1 | Wednesday, Scoring v1 | Wednesday, percentile |
| --- | --- | --- | --- |
| Night score change per +10 3DA | −26 | −49 | −16 |
| Correlation of best-10 standing with average | −0.19 | −0.64 | +0.45 |
| Five highest averages, best-10 v everyone | 850 v 864 | 954 v 991 | 2,261 v 2,234 |

**A better fairness check** would report, every week: the trend line of night score against average (flag it beyond about 5% per 10 points of 3DA); the same for MVP standings, not just night scores; the five highest and five lowest averages against everyone; and any tuning tested on data it was not fitted to, such as the other league.

**No look-back tuning.** Scoring v1 depends on numbers set from early results: the league averages (40.7 3DA, 1.55 marks), the 0.65 weighting and the 19-points-a-mark conversion. Whether they were right only shows after weeks of play, and a different league needs different values. Percentile scoring has none of these. Each turn is ranked against the player's own earlier turns, and percentiles compare across 01 and cricket. Its few fixed numbers (beat your own median, the scale, closing turns doubled) were set once and came out even on both leagues without being fitted to either. The fairness check then becomes a monitor that confirms the rule, not a dial we turn after the fact. A player's first nights still have no history; until they have about two nights, their turns can be compared with the pooled turns of league players at a similar average.

**Credit for skill: points for turns below your own average.** Percentile scoring makes a high average neutral, not an advantage. One idea: also give points for turns below a player's own average that are still good by league standards. A 60 from a 57-average player is a weak turn for them but better than most turns in the league. The reference is the league's own turns so far ("better than X% of this league's turns"), not a fixed league average, so nothing needs tuning. We tested two ways to add it.

**Blend every turn with the league.** Each turn is scored partly against the player's own history and partly against the league. Even a small league share hands the weekly award to the strongest players:

| League share | Change per +10 3DA (Wed) | Wednesday weekly winners, low / mid / high average | Bleu's MVP rank |
| --- | --- | --- | --- |
| 0% (percentile only) | −0.8% | 5 / 7 / 5 | 16th |
| 25% | +10.0% | 0 / 4 / 13 | 5th |
| 50% | +20.7% | 0 / 2 / 15 | 2nd |
| 100% (league only) | +42.0% | 0 / 2 / 15 | 2nd |

The reason: a strong player beats the league median on most turns, so league credit piles up every turn, not just on good ones.

**Cushion only the below-average turns.** Turns at or above the player's own median score as now. A turn below it earns a share of what it would earn against the league, and nothing if it is also below the league median. Low- and mid-average players rarely have such turns, so they lose nothing; high-average players get a floor under their off turns:

| Cushion share | Change per +10 3DA (Wed) | Wednesday weekly winners, low / mid / high | Bleu's MVP rank |
| --- | --- | --- | --- |
| 0 (percentile only) | −0.8% | 5 / 7 / 5 | 16th |
| ¼ | +0.8% | 5 / 7 / 5 | 13th |
| ½ | +2.3% | 4 / 6 / 7 | 6th |
| 1 | +5.2% | 3 / 4 / 10 | 5th |

A half-share cushion gives the gentle tilt the committee asked for: about 2% more per 10 points of average, Bleu moves to 6th, and every average group still wins weeks. It adds one number (the share) but that number is a policy choice, "how much should skill count", not a value fitted to past results. Monday's three weeks move the same direction but are too few to judge. A third option keeps Player of the Week purely personal and applies a skill credit only to the MVP standing (a 25% blend puts Bleu 5th); that splits the rules between the two awards, which is harder to explain.

**Scoring v2, in use from 4 Dec.** Monday switched to five-part scoring built on percentile scoring: personal points, a skill part that works like the cushion above (a turn takes the better of its personal points or up to 3 for beating the league's usual turn), plus big shots, finishing and legs won. The section "The Wednesday season under Monday's Scoring v2" shows the result; the rules are in [DECISIONS.md item 3](DECISIONS.md) and the case for them in [Player of the Week and MVP: Scoring v2](PLAYER_OF_THE_WEEK_AND_MVP_PROPOSAL.md).

## Can we reproduce the ADA's player rating?

Karlton's ADA rating is 17 or 18 depending on the week, and the question was whether the ADA's whole-number rating (PPDA) can be worked out from the 3DA and MPR Monday already tracks. The ADA rulebook only says PPDA is recalculated each week from all 01 and cricket play, and publishes no formula, so we fitted it from this season's data. The result is called **ALPR** (ADA-like player rating). It is on the Bar Card from v0.12, for information only.

**What we compared.** The 343 weekly ratings printed on the ADA's division standings for 16 regulars (weeks 5 to 17), each against that player's season 3DA and MPR, worked out from the DartConnect turns through the same night. 3DA counts every 01 turn. MPR counts cricket marks on 15 to 20 and the bull, per round. Our MPR ran 0.07 below the ADA's own printed MPR on average (spread 0.17), so the two count a little differently.

**The formula.** ALPR = 3DA ÷ 4 + 1.75 × MPR + 1.25, rounded to the nearest whole number. A plain least-squares fit gave 0.255 × 3DA + 1.82 × MPR + 1.07; the rounder numbers do as well. Bleu Patino's season (3DA 54.8, MPR 2.40) gives ALPR 19, and the ADA has him at 20.

| Version | Exactly the ADA's rating | Within 1 point |
|---|---|---|
| Least-squares fit, rounded to the nearest whole number | 45% | 91% |
| Same, rounded down | 38% | 88% |
| Same, rounded up | 38% | 85% |
| **ALPR (rounder constants), rounded to the nearest** | **47%** | **91%** |
| Constants tuned for exact matches, tested on players left out of the fit | 39% | 92% |

ALPR is within 2 points 99% of the time. It runs about a point low for the highest ratings (it averages 19.9 where the ADA says 21) and about a point high for the lowest.

**Other things we tried** that did no better (all about 45% exact and 90% within 1): rolling windows of 4 to 12 weeks instead of the whole season; 501 singles only, then with doubles, then with 701; the ADA's own MPR as the input; a rating that moves a little each week toward the latest play; and a rule that moves one point at a time once the formula has drifted far enough away.

**Why it cannot be exact.** The ADA's ratings barely move: 63% of player-weeks are unchanged from the week before and 97% are within 1 point. The ADA's [2023 rulebook](https://www.adadarters.com/wp-content/uploads/2023/09/2023-ADA-Rulebook.pdf) says why: the local league office works out each PPDA from the weekly scoresheets, a returning member's old average never expires, a new member takes their team's average for the first week, and a Skill Level Review Committee can assign or review the PPDA of highly skilled members and of everyone entering the national championship. The rating leans on history and human decisions that we cannot see, so no formula built on this season alone will match it.

**What the handicaps show.** The starting scores in the Wednesday data check the ADA's side of the arithmetic.

- Using the ratings printed after the previous week, with halves rounded up, **146 of 161 singles legs (91%)** reproduce the real starting score exactly. With the same week's ratings it is 34%. So the rating used on a night is the one printed after the week before, and a whole-number rating is all the ADA uses.
- The other 15 legs are off by about one rating point. For example, Ryan Quist and Lori Hartley are both printed as 14, yet the leg started at 465, which is a 13 against a 14. The printed ratings are sometimes stale or adjusted during the week.
- Head starts built from ALPR, not the ADA's rating, matched the real starting score **24% of the time** (222 legs from week 6 on; typical miss 24 points; 59% within 25 points). The ADA's printed ratings matched 92% on the 130 legs where both ratings were printed. One rating point moves a 501 head start by 25 to 30 points, which is why ALPR does not set handicaps.

**The ADA's Neutralizer charts.** Chart A (301 singles) and Chart B (cricket doubles), on pages 31 and 32 of the rulebook, are the same formulas Handicap v2 starts from, before our caps. Chart A is 301 × lower ÷ higher, rounded to the nearest whole number, with a floor of 121 (40% of the game, the same floor the NDA uses). Chart B is 21 × (1 − lower ÷ higher) on each team's combined PPDA (even numbers from 20 to 60), with exact halves rounded up. We checked all 210 cells of each against the formulas. Six cells in the 301 chart differ by one point (five are exact halves that the chart rounds down, such as 11 against 14 printing 236 for 236.5), and four cells in the cricket chart are off by one mark (32 v 50, 34 v 48, 54 v 58 and 56 v 60), which look like typos in the printed chart. The ADA's 501 chart, published on its website as a spreadsheet in 2024 ([PDF](https://www.adadarters.com/wp-content/uploads/2024/06/ADA-501-Neutralizer-Chart.pdf)), is 501 × lower ÷ higher with a floor of 201, for PPDAs from 10 to 30. Wednesday's starting scores agree with it just as they do with the formula: 161 of 178 singles legs (90%) and 40 of 46 doubles legs (87%), using last week's ratings.

**DARTSLIVE's rating is a different thing.** It also turns the 01 and cricket averages into one number, but it has 18 fixed levels from a published table. [Level 4 starts at an 01 stat of 50 and a cricket stat of 1.70, and level 18 at 130 and 4.75](https://www.dartslive.com/au/guide/rating/), which is professional play. Its 01 stat counts only until 80% of the score is gone, so it runs well above a full-leg 3DA. A 3DA of 50 is about a level 4 there. The ADA's PPDA has no top (Bleu Patino reached 21), so the two cannot be converted directly.

**A correction to the Summary.** The Summary's "3 in 4 head starts" (588 of 793 legs) came before this check. The tests above use last week's ratings: 501 singles 90% (161 of 178) and 501 doubles 87% (40 of 46, with team totals rounded up to an even number; using the raw totals matches only 17%). We have not repeated it for cricket and 701.

## What this means for Monday

Monday's approach holds up, with two changes worth taking to the rules committee:

1. **Give more help at large 501 gaps.** Wednesday shows that 501 × (lower ÷ higher) leaves the weaker side at 32% once the gap reaches 14 points of 3DA, and Monday uses the same formula. Options: raise the 175 cap, or add a few points per point of gap above about 10. Monday's own weekly check (leg win rates by gap) will show whether this happens there too.
2. **Done: a high average no longer counts against you.** Monday adopted the five-part scoring on 4 Dec (DECISIONS.md item 3). On Wednesday it puts the best players at the top of the MVP standings while every average group still wins weeks.

Three things Wednesday confirms Monday got right:

- **Cricket handicaps from MPR, not 01 skill.** Wednesday's cricket marks come from PPDA ratings and are about 2 marks short at a 0.4–0.7 MPR gap; the weaker side won 27%.
- **Giving everyone a real chance at Player of the Week.** The ADA's MOTW tracks raw 01 scoring, and every weekly winner in weeks 1 to 17 was rated 16 or higher.
- **Average of best nights, not a running total.** MOTW's running total penalises byes, missed nights and subs.

One more thing from the rating work: **a player rating is worth showing, not using.** The Bar Card now shows ALPR, an ADA-like rating worked out from 3DA and MPR. Because one point of rating moves a 501 head start by 25 to 30 points and ALPR is only within a point 91% of the time, handicaps stay on 3DA and MPR.

## Method notes and caveats

- **Skill measure for fairness:** each side's season average from the turn data (team = average of the two players). It is the best estimate of true skill, but it includes the night being judged.
- **Makeups:** a makeup is counted on the Wednesday of the week it was played. The ADA reports place a few of them in a different week, so weeks 4, 5, 8, 10 and 11 differ slightly between the two.
- **Missing data:** two matches are only partly recorded on DartConnect (4 legs and 1 leg). Player-weeks with fewer than 8 legs were left out of the MOTW fit.
- **ADA reports:** every figure here uses all 17 weeks played. Joshua Satrom's running total is off by exactly 3 points in three weeks, and four week-10 scores were entered late; both are in the ADA's own reports.
- **MOTW fit:** a least-squares fit on 313 player-weeks; the remaining error is about ±16 points a week.

Sources: [DartConnect TV, ADA Summer/Fall 2026](https://tv.dartconnect.com/league/ada/matches/24394) · [DartConnect recaps](https://recap.dartconnect.com/) · [ADA League Rules (Neutralizer®)](https://www.adadarters.com/wp-content/uploads/2017/03/ADA-Rulebook.pdf) · [ADA Member of the Week](https://americandartsassociation.rsportz.com/pages/memberoftheweek) · ADA MOTW and Division Standings reports, weeks 1–17 (screenshots) · [DARTSLIVE rating levels](https://www.dartslive.com/au/guide/rating/) · [ADA 2023 rulebook](https://www.adadarters.com/wp-content/uploads/2023/09/2023-ADA-Rulebook.pdf) · [ADA 301 and cricket charts](https://www.adadarters.com/wp-content/uploads/2022/12/Neutralizer-Charts-for-Backoffice.pdf) · [ADA 501 chart](https://www.adadarters.com/wp-content/uploads/2024/06/ADA-501-Neutralizer-Chart.pdf).
