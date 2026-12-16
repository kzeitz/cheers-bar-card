# Cheers Wednesday League: an experiment

Dec 4, 2026 · updated with the full season Dec 15, 2026 (ALPR section added Dec 9) · Karlton Zeitz

> **Rule versions used in this doc** (defined in [DECISIONS.md, under The rules at a glance](DECISIONS.md#the-rules-at-a-glance))
>
> - **Scoring v1:** Monday's original Player of the Week rule. Points for each turn above your own average × (league average ÷ your average)^0.65, closing turns doubled, per 80 turns.
> - **Scoring v2:** the five-part scoring (personal, skill, big shots, finishing, winning), per 100 turns. Monday's rule from 4 Dec, awaiting committee approval.
> - **Handicap v1:** DartConnect's worksheet charts for doubles 501 and cricket (Monday weeks 1–2).
> - **Handicap v2:** one rule for every game: head start = the gap as a share of the game, capped. Monday's rule from Nov 30.
>
> Wednesday's own ADA handicaps and MOTW points are described in their own sections. Scoring and handicaps are versioned separately.

_Independent league project, not affiliated with or endorsed by the ADA, NDA, DartConnect or DARTSLIVE. Neutralizer® and the other names used here belong to their owners. The ratings, standings and results come from DartConnect's public pages and from ADA league reports, typed in as numbers (no ADA, NDA or DartConnect documents are reproduced here), and the rules are described in our own words. Details: [DECISIONS.md](DECISIONS.md)._

## Summary

Wednesday and Monday play the same game under closely related rules: the same 11-leg format, team points from legs won, and the same ratio rule for 501 head starts. This write-up uses the Wednesday season, now complete, as a large test of Monday's rules. The two sets of rules agree on the core and differ in a few small ways, each explained below.

We pulled the whole Summer/Fall 2026 season from DartConnect (18 nights, 90 matches, 973 legs), matched it against 70 ADA report screenshots (weeks 1 to 18), and rescored it with Monday's rules, including Scoring v2, the Player of the Week scoring Monday has used since 4 Dec.

1. **Handicaps:** Wednesday uses the ADA Neutralizer: 501 × (lower ÷ higher) with whole-number PPDA ratings that change every week, and cricket marks from the same ratings. Using the rating printed after the previous week, the rule reproduces **4 in 5 head starts exactly** (693 of 869 legs). That is the same ratio rule Monday uses for 501.
2. **Leg results:** the weaker side won 36% of cricket legs, 46% of 501 legs and 28% of 701 legs. Fair would be 50%. Handicaps level close matches but not big gaps.
3. **Team standings follow skill:** team average and legs won per match correlate at 0.68. Duck Farts won the season with 129 points, and the top four (Duck Farts, Spicy Balls, Cold Steel, Bandoleros) move on to the playoffs.
4. **Member of the Week (MOTW) follows raw scoring, so stronger players earn more:** points rise about 7 per point of 01 points-per-dart, and players rated 17 or more average 116 a week against 78 for those rated 13 or less. The weekly winner was rated 16 or higher in all 18 weeks. Bleu Patino finished the season as the ADA's MOTW leader (2,487 points), ahead of Nathan Markham (2,327) and Danny Reed (2,107).
5. **Monday's rules applied to Wednesday:** under Scoring v2, 12 different players win Player of the Week, and the MVP standings line up with the ADA's (agreement 0.83 on a scale where 1 is the same order): Nathan Markham 1st, Bleu Patino 2nd. Scoring v2 does give skill a real edge: players rated 16 or more (half of all player-nights) win 14 of the 18 weeks, against 18 of 18 for the ADA and 7 of 18 on the personal part alone. Lower- and middle-rated players still win four weeks, one of them a sub.
6. **Player rating:** the ADA's PPDA can be estimated from 3DA and MPR (ALPR = 3DA ÷ 4 + 1.75 × MPR + 1). It is within 1 point 92% of the time and exactly right 47% of the time, which is good enough to show on the card but not to set handicaps (see "Can we reproduce the ADA's player rating?").

### What the full season changed

This document was first written on Dec 4 with 17 of the 18 weeks. Re-running everything on the whole season, from the same DartConnect data, changed these things:

- **Handicap match rate rose from 74% to 80%.** The earlier check mixed rating sources. This one uses the rating printed on the standings after the previous week wherever it exists, which is the rating the ADA uses on the night.
- **The weekly-winner split for Scoring v2 is different from what we first reported.** The Dec 4 version said winners split "3 / 5 / 9" across the lower, middle and higher thirds. We could not reproduce that split from the saved data under any grouping we could define; the winners themselves match exactly, so the difference is in how they were grouped. With groups defined by the ADA rating that week (13 or less, 14–15, 16 or more), which reproduces the ADA's own 0 / 0 / 17, Scoring v2 splits 3 / 0 / 14 over the first 17 weeks and 3 / 1 / 14 over all 18. Scoring v2 favors higher-rated players more than the Dec 4 text said, and every sentence that relied on the old split has been rewritten.
- **ALPR's constant was lowered from 1.25 to 1** (Bar Card v0.12.5, Dec 15). On the full season the old constant matched the ADA's rating exactly 39% of the time, not the 47% of the first pass. With a constant of 1 it is exactly right 47% of the time and within 1 point 92%.
- **MOTW fit:** the same story, with the "minus your rating" part now close to zero.
- **Scoring v1 was not re-run.** It is kept as history in the appendix, with figures from the first 17 weeks.
- **Week 18:** the ADA's MOTW winner was Ben Newman (173.1 points); Scoring v2's winner is Jack Jordan (405). Final standings and the playoff teams are in the next section.

## The data

The league is a division of the American Darters Association on DartConnect: **802 SF26 WED CHEERS DBLS 5NEUT**, season Summer/Fall 2026 ([DartConnect TV](https://tv.dartconnect.com/league/ada/matches/24394)). It is unlisted under its own name, so it does not show in a search for "Cheers".

| What | Count |
| --- | --- |
| Teams | 10 |
| League nights played (Aug 5 – Dec 9) | 18 of 18 |
| Matches with turn-by-turn data | 90 |
| Legs (cricket / 501 / 701) | 973 (355 / 530 / 88) |
| Players (regulars and subs) | 33 |
| ADA report screenshots transcribed (weeks 1 to 18) | 70 |

The format is the same 11 legs as Monday: cricket in legs 1, 2, 5 and 9, 501 doubles in 3 and 7, 501 singles in 4, 6, 8 and 10, and 701 in leg 11. Every leg's turns, handicap and winner came from the public DartConnect recaps. Players' averages were worked out from those turns because DartConnect's season leaderboard for this division is incomplete.

The ADA screenshots cover all 18 weeks: weekly MOTW lists with each player's PPDA rating, running MOTW totals, and division standings with team points per week. They were cross-checked against each other: each week's summary equals the week before plus that week's points (for all 33 players in week 18), and team points per week add to the printed totals (all ten teams).

## How the season ended

**Final division standings** (ADA, printed Dec 12; team points are legs won; ratings are each player's final PPDA):

| Place | Team | Points | Players (final PPDA) |
| --- | --- | --- | --- |
| 1 | Duck Farts | 129 | Bleu Patino (21), Ryan Quist (13) |
| 2 | Spicy Balls | 115 | Lori Hartley (13), Nathan Markham (20) |
| 3 | Cold Steel | 112 | Larry Shattuck Jr. (17), Danny Reed (18) |
| 4 | Bandoleros | 104 | Kevin Tenorio (17), Karlton Zeitz (17) |
| 5 | Gotta Mark 'Em | 100 | Peyton Markham (19), Megan Depperschmidt (13) |
| 6 | The Dartsiders | 93 | Jack Jordan (15), Joshua Satrom (19) |
| 7 | Beauty & the Brit | 92 | Beth Davis (14), Ben Newman (19) |
| 8 | Cognitive Dissonance | 88 | Tammy Bieber (12), Timothy Dalla (16) |
| 9 | Caress of Steel | 84 | Matthew Jackson (14), Kurt Schmelzel (11) |
| 10 | Rogue One | 73 | Joseph Chavez (13), Jacob Shaw (14) |

The top four teams move on to the playoffs. **Season MOTW (the ADA's MVP):** Bleu Patino 2,486.7, Nathan Markham 2,327.3, Danny Reed 2,106.5, Peyton Markham 2,071.4, Joshua Satrom 1,961.6, Ben Newman 1,866.4.

**Week 18 (Dec 9):** the ADA's MOTW went to Ben Newman (173.1, rated 19), then Joshua Satrom (139.7) and Bleu Patino (138.4). Under Scoring v2 the week goes to Jack Jordan (405, best turn a 140), then Tammy Bieber (390), Joshua Satrom (389), Peyton Markham (375) and Bleu Patino (363). The five matches finished 3–8, 7–4, 4–7, 6–5 and 7–4.

## How Wednesday handicaps work

Wednesday uses the ADA Neutralizer®, driven by one whole-number rating per player: their **PPDA** (points per dart average), recalculated every week from all their 01 and cricket games ([ADA rulebook](https://www.adadarters.com/wp-content/uploads/2017/03/ADA-Rulebook.pdf), Section IV). We compared the rule below with the handicap DartConnect records for each leg, across all 18 weeks. With $L$ the lower side's PPDA and $H$ the higher side's:

```math
\text{501 start for the lower side} = \text{round}\!\left(501\cdot\frac{L}{H}\right) \qquad\qquad \text{free cricket marks} = \text{round}\!\left(21\left(1-\frac{L}{H}\right)\right)
```

**Which rating counts on the night.** The ratings in effect during a week are the ones printed on the standings after the *previous* week. (The "Avg PPDA" column on each weekly MOTW list shows this same rating.) Where the previous week's standings were not available, we used the weekly list's rating, then the latest earlier rating. A leg is left out only if one of its players has no printed rating at all (16 legs).

| Game | What is compared | Head start for the lower side | Head starts reproduced exactly (legs) |
| --- | --- | --- | --- |
| 501 singles | Each player's PPDA | Starts at 501 × (lower ÷ higher), rounded; no cap | 290 of 349 (83%) |
| 501 doubles | Each team's PPDA total (an odd total goes up to the next even number) | Same formula | 129 of 173 (75%) |
| Cricket | Each team's PPDA total, rounded up to even | 21 × (1 − lower ÷ higher) free marks, rounded | 274 of 347 (79%) |
| 701 | – | Scratch | – |

Together that is 693 of 869 legs (80%). About two in three of the 501 misses (68 of 103) and five in six of the cricket misses (61 of 73) disappear if one player's rating is a point different from the printed one, which points to ratings being adjusted mid-week, not to a different rule.

Two more checks on which rating counts. On the legs where both weeks' standings were printed, the previous week's ratings reproduce **164 of 182 singles legs (90%) and 59 of 67 doubles legs (88%)**; the same week's ratings reproduce only 33% of singles and 46% of doubles. Doubles totals need the round-up: without it only 12 of 67 match (18%). And because ratings move every week, no single fixed rating per player fits the season: the final ratings alone reproduce 19% of singles starts.

Two small differences from Monday, and why Monday chose differently:

- **Cricket is handicapped from 01 skill, not cricket skill.** A pair who are stronger at cricket than at 01 gets more help than it needs, and the reverse.
- **The ADA's limit is far looser than Monday's cap.** The ADA's 501 chart never starts anyone below 201 (a head start of up to 300 points, 60% of the game). Wednesday's head starts reached 240, so that floor never applied. Monday caps head starts at 175 points, which keeps any team from starting more than about a third of the game ahead, because the biggest gaps tend to come from the shakiest numbers.

## How Wednesday points work

**Team points = legs won**, 1 per game, as on Monday. The ADA standings' points per week match the legs each team won in DartConnect for seven of the ten teams; the other three differ only by the matches DartConnect has only partly recorded (see the caveats).

**Member of the Week (MOTW)** is the individual award. The ADA publishes its shape but deliberately not its values ([ADA Member of the Week](https://americandartsassociation.rsportz.com/pages/memberoftheweek)):

```math
\text{MOTW} = A\cdot\frac{\text{games won}}{\text{games played}} + B\cdot\left(\text{game PPDA} - \text{starting PPDA}\right) + \text{hat tricks} + \text{ton-80s} + \text{nine-marks}
```

We fitted that against 326 player-weeks (weeks 1 to 18), using each player's own turns from DartConnect and the weekly points on the ADA reports. What the numbers show:

- **Raw 01 scoring drives it.** A player's 01 points per dart that night, mostly from the singles games, explains about 64% of the weekly MOTW points on its own, and 68% with everything else we could measure: roughly 7 points per point of PPD.
- **The "minus your rating" part is weak.** Over the first 17 weeks each rating point cost about 0.45 of a MOTW point; over all 18 it is about zero. Either way it is nowhere near the 7 that each PPD point earns, so a high-rated player throwing their normal game still scores far more than a low-rated player throwing above theirs.
- **Winning counts little.** Going from no games won to all nine is worth about 24 points.
- **Big shots add a little:** about 1 point for each 180 or 9-mark turn.
- **Cricket barely registers** once 01 scoring is known: adding the night's cricket marks per round leaves the fit unchanged.

The season MOTW table is a running total, so players who miss nights or sub fall behind regardless of how they throw.

We could not reproduce MOTW to the decimal: the ADA's values aren't published and its inputs come from the paper scoresheets, which differ slightly from DartConnect. The remaining error is about ±16 points a week.

## How well do the handicaps level the field?

For close matches, yes; for big skill gaps, less so. With a handicap on, a fair system would give the weaker side about half the legs; overall it won 36% of cricket legs, 46% of 501 legs and 28% of 701 legs (701 is scratch).

![Share of legs won by the weaker side, by skill gap, Wednesday Summer/Fall 2026](docs/img/weaker_side_win_rate.svg)

*DartConnect recaps, 973 handicapped and scratch legs; skill gap from season averages.*

- **501 is fair for close matches and falls away for big gaps:** 51% with a gap under 4 points of 3DA, 30% at 14 or more. Wednesday's head starts at those big gaps average 167 points; Monday's rule would give 160. So the 501 × (lower ÷ higher) formula itself falls short for large gaps.
- **Cricket is under-handicapped:** at a 0.4–0.7 MPR gap Wednesday gave about 3.7 free marks where Monday's rule gives 5.5, and the weaker side won 28%.
- **Team standings follow skill:** team average and legs won per match correlate at 0.68. Duck Farts led with 7.2 points a week; the three weakest teams (Cognitive Dissonance, Caress of Steel, Rogue One) are the bottom three.
- **MOTW follows raw scoring, so stronger players earn more:** across all 18 weeks, weekly points average 116 for players rated 17 or more, 91 for 14–16 and 78 for 13 or less (326 player-weeks). Every weekly MOTW from week 1 to 18 went to a player rated 16 or higher: seven different winners, Bleu Patino six times, Nathan Markham four, Ben Newman three.

## The Wednesday season under Monday's Scoring v2

On 4 Dec Monday adopted new Player of the Week scoring (see [DECISIONS.md](DECISIONS.md#how-player-of-the-week-and-mvp-are-scored)). Every turn earns points: **personal achievement** (0–10 per turn, ranked against your own earlier turns, vs the player's median), **skill** (a turn below your median can still earn up to 3 for beating the league's median turn), **big shots** (+1 ton or 5 marks, +2 for 140+ or 7 marks, +4 for 180 or 9 marks), **finishing** (+3 per checkout or cricket game shot) and **winning** (+10 per leg won). Night score = points ÷ turns thrown × 100. We rebuilt the Scoring v2 results from the DartConnect data for all 18 weeks; for weeks 1 to 17 they match the published table exactly, every winner and every score.

| Week | Night | Player of the Week | Team | Score | Best turn | ADA MOTW winner |
| --- | --- | --- | --- | --- | --- | --- |
| 18 | Dec 9 | Jack Jordan | The Dartsiders | 405 | 140 | Ben Newman |
| 17 | Dec 2 | Ben Newman | Beauty & the Brit | 461 | 7-mark round | Bleu Patino |
| 16 | Nov 18 | Kevin Tenorio | Bandoleros | 461 | 180 | Peyton Markham |
| 15 | Nov 11 | Larry Shattuck Jr. | Cold Steel | 468 | 6-mark game shot | Bleu Patino |
| 14 | Nov 4 | Peyton Markham | Gotta Mark 'Em | 466 | 5-mark game shot | Bleu Patino |
| 13 | Oct 28 | Peyton Markham | Gotta Mark 'Em | 484 | 140 | Ben Newman |
| 12 | Oct 21 | Larry Shattuck Jr. | Cold Steel | 474 | 6-mark game shot | Bleu Patino |
| 11 | Oct 14 | April Lapthorne | Beauty & the Brit (sub) | 510 | 3-mark game shot | Joshua Satrom |
| 10 | Oct 7 | Karlton Zeitz | Bandoleros | 466 | 6-mark game shot | Joshua Satrom |
| 9 | Sep 30 | Karlton Zeitz | Bandoleros | 500 | 5-mark game shot | Karlton Zeitz |
| 8 | Sep 23 | Joshua Satrom | The Dartsiders | 472 | 6-mark game shot | Nathan Markham |
| 7 | Sep 16 | Karlton Zeitz | Bandoleros | 459 | 7-mark round | Bleu Patino |
| 6 | Sep 9 | Nathan Markham | Spicy Balls | 470 | 6-mark game shot | Nathan Markham |
| 5 | Sep 2 | Joshua Satrom | The Dartsiders | 435 | 137 checkout | Nathan Markham |
| 4 | Aug 26 | Nathan Markham | Spicy Balls | 406 | 140 | Danny Reed |
| 3 | Aug 19 | Beth Davis | Beauty & the Brit | 460 | 3-mark game shot | Ben Newman |
| 2 | Aug 12 | Ryan Quist | Duck Farts | 452 | 100 | Nathan Markham |
| 1 | Aug 5 | Bleu Patino | Duck Farts | 443 | 5-mark game shot | Bleu Patino |

![Wednesday Player of the Week winners by rating group, under each rule](docs/img/potw_winners_by_group.svg)

**Who wins.** Over the 18 weeks, 12 different players win Player of the Week under Scoring v2, against seven for the ADA. Grouped by the player's ADA rating that week, the lower group (13 or less) holds 30% of the player-nights, the middle group (14–15) 19% and the higher group (16 or more) 51%. The weekly winners fall:

| | Rated 13 or less | 14–15 | 16 or more |
| --- | --- | --- | --- |
| Share of player-nights | 30% | 19% | 51% |
| ADA MOTW (actual) | 0 | 0 | 18 |
| Personal part alone | 4 | 7 | 7 |
| Scoring v2 | 3 | 1 | 14 |

So Scoring v2 sits between the two: the higher group wins 14 weeks (78%) against its 51% share of nights, where the ADA gives it all 18. The three lower-group wins are Ryan Quist (week 2), Beth Davis (week 3) and April Lapthorne, a sub (week 11); week 18 went to Jack Jordan, rated 14. Karlton Zeitz, who did this analysis, wins three Wednesday weeks under Scoring v2.

**Why a high rating still helps.** The personal part is an equalizer: each player is measured against their own normal, so it pays about the same to everyone. The other four parts are where skill shows. Average points per 100 turns, by the player's rating that week:

| Rating that week | Player-nights | Personal achievement | Skill | Big shots | Finishing | Winning | Night score |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 13 or less | 100 | 250 | 0 | 2 | 9 | 60 | 322 |
| 14–15 | 64 | 249 | 0 | 4 | 10 | 68 | 331 |
| 16 or more | 173 | 243 | 7 | 10 | 16 | 75 | 351 |

The personal column is flat at about 245 to 250, which is the design. The top group's extra 29 points a night comes from the other four parts (7 from skill, 8 from big shots, 7 from finishing and 15 from winning more legs), less 7 on the personal part. Finishing and winning, the two parts that depend on winning a leg, are a median 24% of a night score (0% to 43% on individual nights).

![Average Wednesday night by part, for six players](docs/img/potw_parts_wednesday.svg)

| Player | Season 3DA | Personal achievement | Skill | Big shots | Finishing | Winning | Night score |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Bleu Patino | 57.0 | 234 | 11 | 17 | 22 | 98 | 382 |
| Nathan Markham | 58.7 | 242 | 11 | 16 | 22 | 85 | 376 |
| Larry Shattuck Jr. | 50.6 | 254 | 5 | 8 | 17 | 87 | 372 |
| April Lapthorne | 37.4 | 278 | 0 | 1 | 11 | 72 | 361 |
| Beth Davis | 39.0 | 255 | 0 | 3 | 6 | 57 | 320 |
| Kurt Schmelzel | 36.5 | 257 | 0 | 1 | 6 | 50 | 315 |

The personal part is about the same for everyone. Skill shows up where it is earned on the board that night: more legs won, more checkouts, more big turns. A low-average player who wins legs and plays above their median, like April Lapthorne, scores close to the league's best.

**Most Valuable Player Season Standings** (average of each player's best 10 nights; regulars who played at least half the nights):

| Rank | Player | Team | Nights | Season 3DA | Standing | ADA MOTW rank |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Nathan Markham | Spicy Balls | 16 | 58.7 | 419 | 2 |
| 2 | Bleu Patino | Duck Farts | 16 | 57.0 | 412 | 1 |
| 3 | Larry Shattuck Jr. | Cold Steel | 15 | 50.6 | 408 | 8 |
| 4 | Peyton Markham | Gotta Mark 'Em | 15 | 53.4 | 405 | 4 |
| 5 | Joshua Satrom | The Dartsiders | 17 | 56.9 | 399 | 5 |
| 6 | Kevin Tenorio | Bandoleros | 17 | 47.5 | 388 | 7 |
| 7 | Danny Reed | Cold Steel | 17 | 49.2 | 386 | 3 |
| 8 | Ryan Quist | Duck Farts | 14 | 39.4 | 386 | 17 |
| 9 | Ben Newman | Beauty & the Brit | 14 | 52.8 | 378 | 6 |
| 10 | Karlton Zeitz | Bandoleros | 14 | 50.7 | 378 | 11 |

**Nathan Markham finishes 1st and Bleu Patino 2nd; the ADA's season MOTW has them the other way round.** Scoring v2's standings and the ADA's agree closely (0.83 on a scale where 1 is the same order), where Scoring v1, in the first analysis, nearly reversed them (−0.67). Ryan Quist (39.4 3DA) in 8th shows the top 10 isn't just the highest averages. Ranks differ most for Ryan Quist (8th here, 17th for the ADA), Larry Shattuck Jr. (3rd here, 8th for the ADA) and Danny Reed (7th here, 3rd for the ADA). The ADA's running total also rewards players who rarely miss a night.

## Can we reproduce the ADA's player rating?

Karlton's ADA rating is 17 or 18 depending on the week, and the question was whether the ADA's whole-number rating (PPDA) can be worked out from the 3DA and MPR Monday already tracks. The ADA rulebook only says PPDA is recalculated each week from all 01 and cricket play, and publishes no formula, so we fitted it from this season's data. The result is called **ALPR** (ADA-like player rating). It is on the Bar Card from v0.12, for information only.

**What we compared.** The ratings printed on the ADA's division standings after each week (weeks 5 to 18; where a week's standings were not printed, the rating shown on the next week's list), for the 20 regulars, each against that player's season 3DA and MPR through the same night (261 player-weeks). 3DA counts every 01 turn. MPR counts cricket marks on 15 to 20 and the bull, per round. Our MPR averages the same as the ADA's own printed MPR, with a spread of 0.18 between players, so the two count a little differently.

**The formula.** ALPR = 3DA ÷ 4 + 1.75 × MPR + 1, rounded to the nearest whole number (the constant was 1.25 until Dec 15). Bleu Patino's season (3DA 57.0, MPR 2.36) gives ALPR 19, and the ADA has him at 21.

| Version | Exactly the ADA's rating | Within 1 point | Within 2 points |
|---|---|---|---|
| **ALPR as on the card now (constant 1)** | **47%** | **92%** | **100%** |
| The earlier constant, 1.25 | 39% | 91% | 100% |
| A constant of 0.75 | 49% | 93% | – |

The within-1 result is stable (91 to 92% on the first 17 weeks and on all 18). The exact-match share is sensitive to the constant: a first pass on the first 17 weeks found 47%, the full season with a constant of 1.25 gave 39%, and a constant of 1 gives 47% again. On Dec 15 the card's constant was lowered from 1.25 to 1 (v0.12.5); it is a display-only number, and six of Monday's 23 players with stats now show one point lower. ALPR now runs about a point low for the highest ratings (it averages 19.6 where the ADA says 20.5 for ratings of 20 or more) and about half a point high for the lowest (12.4 where the ADA says 11.8, for ratings of 12 or less).

**3DA and MPR move together,** which is why the split between them is not pinned down. Across the player-weeks they correlate at 0.96. A rating from 3DA alone (about 0.36 × 3DA − 0.8) is as close as the formula with MPR added (typical error 0.77 against 0.76 of a rating point). A different split of the same information gives almost the same result.

**Why it cannot be exact.** The ADA's ratings barely move: 61% of player-weeks are unchanged from the week before and 99% are within 1 point. The ADA's [2023 rulebook](https://www.adadarters.com/wp-content/uploads/2023/09/2023-ADA-Rulebook.pdf) says why: the local league office works out each PPDA from the weekly scoresheets, a returning member's old average never expires, a new member takes their team's average for the first week, and a Skill Level Review Committee can assign or review the PPDA of highly skilled members and of everyone entering the national championship. The rating leans on history and human decisions that we cannot see, so no formula built on this season alone will match it.

**What the handicaps show.** The starting scores in the Wednesday data check the ADA's side of the arithmetic.

- Using the ratings printed after the previous week, with halves rounded up, **164 of 182 singles legs (90%)** reproduce the real starting score exactly. With the same week's ratings it is 33%. So the rating used on a night is the one printed after the week before, and a whole-number rating is all the ADA uses.
- The other 18 legs are off by about one rating point, because the printed ratings are sometimes stale or adjusted during the week.
- Head starts built from ALPR, not the ADA's rating, matched the real starting score **24% of the time** (232 singles legs from week 6 on; typical miss 24 points; 55% within 25 points). The ADA's printed ratings matched 92% on the 108 legs where both ratings were printed. One rating point moves a 501 head start by 25 to 30 points, which is why ALPR does not set handicaps.

**The ADA's Neutralizer charts.** Chart A (301 singles) and Chart B (cricket doubles), on pages 31 and 32 of the rulebook, are the same formulas Handicap v2 starts from, before our caps. Chart A is 301 × lower ÷ higher, rounded to the nearest whole number, with a floor of 121 (40% of the game, the same floor the NDA uses). Chart B is 21 × (1 − lower ÷ higher) on each team's combined PPDA (even numbers from 20 to 60), with exact halves rounded up. We checked all 210 cells of each against the formulas. Six cells in the 301 chart differ by one point (five are exact halves that the chart rounds down, such as 11 against 14 printing 236 for 236.5), and four cells in the cricket chart are off by one mark (32 v 50, 34 v 48, 54 v 58 and 56 v 60), which look like typos in the printed chart. The ADA's 501 chart, published on its website as a spreadsheet in 2024 ([PDF](https://www.adadarters.com/wp-content/uploads/2024/06/ADA-501-Neutralizer-Chart.pdf)), is 501 × lower ÷ higher with a floor of 201, for PPDAs from 10 to 30. Wednesday's starting scores agree with it just as they do with the formula (checked on weeks 1 to 17: 161 of 178 singles legs, 90%, and 40 of 46 doubles legs, 87%, using last week's ratings).

**DARTSLIVE's rating is a different thing.** It also turns the 01 and cricket averages into one number, but it has 18 fixed levels from a published table. [Level 4 starts at an 01 stat of 50 and a cricket stat of 1.70, and level 18 at 130 and 4.75](https://www.dartslive.com/au/guide/rating/), which is professional play. Its 01 stat counts only until 80% of the score is gone, so it runs well above a full-leg 3DA. A 3DA of 50 is about a level 4 there. The ADA's PPDA has no top (Bleu Patino reached 21), so the two cannot be converted directly.

## What this means for Monday

Monday's approach holds up, with three things worth taking to the rules committee:

1. **Give more help at large 501 gaps.** Wednesday shows that 501 × (lower ÷ higher) leaves the weaker side at 30% once the gap reaches 14 points of 3DA, and Monday uses the same formula. Options: raise the 175 cap, or add a few points per point of gap above about 10. Monday's own weekly check (leg win rates by gap) will show whether this happens there too.
2. **Decide how much skill Player of the Week should reward.** Scoring v2 was meant to make a high average a small advantage. On the full Wednesday season it is a real one: the higher-rated half of the player-nights wins 14 of 18 weeks. The personal part is an equalizer, and Winning and Finishing depend on legs won, which handicaps are designed to even out. [DECISIONS.md, under For consideration](DECISIONS.md#for-consideration), sets out what removing those parts would change, and this season's numbers are the best test we have.
3. **Done: a high average no longer counts against you.** Monday adopted the five-part scoring on 4 Dec (see [DECISIONS.md](DECISIONS.md#how-player-of-the-week-and-mvp-are-scored)). On Wednesday it puts the best players at the top of the MVP standings while players from every rating group still win weeks.

Three things Wednesday confirms Monday got right:

- **Cricket handicaps from MPR, not 01 skill.** Wednesday's cricket marks come from PPDA ratings and are about 2 marks short at a 0.4–0.7 MPR gap; the weaker side won 28%.
- **Giving lower-rated players a real chance at Player of the Week.** The ADA's MOTW tracks raw 01 scoring, and every weekly winner in all 18 weeks was rated 16 or higher.
- **Average of best nights, not a running total.** MOTW's running total penalises byes, missed nights and subs.

One more thing from the rating work: **a player rating is worth showing, not using.** The Bar Card now shows ALPR, an ADA-like rating worked out from 3DA and MPR. Because one point of rating moves a 501 head start by 25 to 30 points and ALPR is only within a point 91% of the time, handicaps stay on 3DA and MPR.

## Appendix: why Monday's original scoring was replaced

*These figures are from the first analysis (Dec 4, weeks 1 to 17). Scoring v1 was not re-run on the full season, and in the full-season re-run we could not reproduce the lower / middle / higher winner counts in the tables below from the saved data. Read the group counts as showing the direction of each change, not exact numbers; the slopes and ranks are as first reported.*

This section looks at Scoring v1, Monday's original rule, which Scoring v2 replaced on 4 Dec, and the options we tested along the way. It's kept to show why Scoring v2 looks the way it does.

### Does a high average count against you?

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

### Credit for skill: points for turns below your own average

Percentile scoring makes a high average neutral, not an advantage. One idea: also give points for turns below a player's own average that are still good by league standards. A 60 from a 57-average player is a weak turn for them but better than most turns in the league. The reference is the league's own turns so far ("better than X% of this league's turns"), not a fixed league average, so nothing needs tuning. We tested two ways to add it.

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

A half-share cushion gave the gentle tilt the committee asked for: about 2% more per 10 points of average and Bleu in 6th. It adds one number (the share) but that number is a policy choice, "how much should skill count", not a value fitted to past results. Monday's three weeks moved the same direction but were too few to judge. A third option keeps Player of the Week purely personal and applies a skill credit only to the MVP standing (a 25% blend puts Bleu 5th); that splits the rules between the two awards, which is harder to explain.

**Scoring v2, in use from 4 Dec.** Monday switched to five-part scoring built on percentile scoring: personal points, a skill part that works like the cushion above (a turn takes the better of its personal points or up to 3 for beating the league's usual turn), plus big shots, finishing and legs won. The section "The Wednesday season under Monday's Scoring v2" shows the result on the full season; the rules and the case for them are in [DECISIONS.md](DECISIONS.md#how-player-of-the-week-and-mvp-are-scored).

## Method notes and caveats

- **Skill measure for fairness:** each side's season average from the turn data (team = average of the two players). It is the best estimate of true skill, but it includes the night being judged.
- **Rating groups:** the lower, middle and higher groups in the Player of the Week comparison use the ADA rating in effect that week: 13 or less, 14–15, 16 or more. They are not equal thirds (30%, 19% and 51% of player-nights), and they reproduce the ADA's own 0 / 0 / 17 from the first analysis.
- **Makeups:** a makeup is counted on the Wednesday of the week it was played (week 4, 11 and 14 each include one). The ADA reports place a few of them in a different week, so some weeks differ slightly between the two.
- **Missing data:** two matches are only partly recorded on DartConnect (4 legs and 1 leg, in the Bandoleros v Caress of Steel match of Oct 14 and the Caress of Steel v Cognitive Dissonance match of Nov 18). The schedule's own scores are not reliable, so legs won come from the turn data. Player-weeks with fewer than 8 legs were left out of the MOTW fit.
- **ADA reports:** every figure here uses all 18 weeks. Joshua Satrom's running total is off by exactly 3 points in three weeks, and four week-10 scores were entered late; both are in the ADA's own reports. In weeks 8 and 11 the season summary was printed before makeups were counted, so we used the weekly lists, not differences between summaries, for weekly points.
- **MOTW fit:** a least-squares fit on 326 player-weeks; the remaining error is about ±16 points a week.
- **Names:** DartConnect and the ADA spell a few names differently (Larry Shattuck Jr., Billy and William Guerrero, Matt and Matthew Jackson, Phil and Philip Casias, Tim and Timothy Dalla, Joeseph and Joseph Chavez); they were matched by hand.

## Revision history

| Date | Version | What changed |
| --- | --- | --- |
| Dec 4, 2026 | First version | 17 of 18 weeks: handicaps, MOTW, Scoring v2 rescored, Scoring v1 history |
| Dec 9, 2026 | ALPR | Player rating section added; ADA charts and 501 chart checked |
| Dec 15, 2026 | Full season | Week 18 added (18 of 18 nights, 90 matches, 973 legs); every table re-run; winner groups redefined by ADA rating; ALPR retested and its constant lowered from 1.25 to 1; final standings and playoff teams added; Scoring v1 moved to an appendix |

Sources: [DartConnect TV, ADA Summer/Fall 2026](https://tv.dartconnect.com/league/ada/matches/24394) · [DartConnect recaps](https://recap.dartconnect.com/) · [ADA League Rules (Neutralizer®)](https://www.adadarters.com/wp-content/uploads/2017/03/ADA-Rulebook.pdf) · [ADA Member of the Week](https://americandartsassociation.rsportz.com/pages/memberoftheweek) · ADA MOTW and Division Standings reports, weeks 1–18 (screenshots) · [DARTSLIVE rating levels](https://www.dartslive.com/au/guide/rating/) · [ADA 2023 rulebook](https://www.adadarters.com/wp-content/uploads/2023/09/2023-ADA-Rulebook.pdf) · [ADA 301 and cricket charts](https://www.adadarters.com/wp-content/uploads/2022/12/Neutralizer-Charts-for-Backoffice.pdf) · [ADA 501 chart](https://www.adadarters.com/wp-content/uploads/2024/06/ADA-501-Neutralizer-Chart.pdf).
