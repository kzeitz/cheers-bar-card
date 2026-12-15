# Player of the Week and MVP: Scoring v2

Dec 4, 2026 (last updated Dec 15, 2026) · Karlton Zeitz

> **Rule versions used in this doc** (defined in [DECISIONS.md, under Rule versions](DECISIONS.md#rule-versions))
>
> - **Scoring v1:** the original Player of the Week rule. Points for each turn above your own average × (league average ÷ your average)^0.65, closing turns doubled, per 80 turns. Used for weeks 1–3 as first published.
> - **Scoring v2:** the five-part scoring (personal, skill, big shots, finishing, winning), per 100 turns. In use from 4 Dec, awaiting committee approval; weeks 1–3 rescored.
> - **Handicap v1:** DartConnect's worksheet charts for doubles 501 and cricket (weeks 1–2).
> - **Handicap v2:** one rule for every game: head start = the gap as a share of the game, capped. In use from week 3 (Nov 30).
>
> Scoring and handicaps are versioned separately; changing one doesn't change the other.

_Independent league project, not affiliated with or endorsed by the ADA, NDA, DartConnect or DARTSLIVE. Neutralizer® and the other names used here belong to their owners. Details: [DECISIONS.md](DECISIONS.md)._

## Summary

This is the case for **Scoring v2**, the five-part formula for Player of the Week (POTW) and the Most Valuable Player (MVP) Season Standings. It has been in use since 4 Dec and is awaiting committee approval. **Scoring v1** is the original rule: points for each turn above your own average, with a 0.65 weighting. Scoring v2 keeps what the ADA's Member of the Week is built on (beating your own normal, winning games, bonuses for big shots) and adds credit for skill and finishing. We tested it on every turn of both Cheers leagues: Monday (5 weeks so far) and Wednesday (17 nights, the full ADA season).

- **Same ingredients as the ADA's Member of the Week.** Beating your own normal is still about two-thirds of a typical score, and a lower-average player can still win a week.
- **A high average is no longer a penalty.** On Wednesday, Scoring v1 puts the league's three best averages 17th, 19th and 20th. Scoring v2 puts them 1st, 2nd and 5th. It is now an advantage, and a real one: players rated 16 or more win 14 of the 18 weeks (see "Is it fairer?").
- **No numbers to re-tune.** Scoring v1 relies on league averages and a 0.65 weighting that had to be set from early results. Scoring v2 compares turns with your own history and the league's own turns, so it works the same in any league, including next Wednesday season.
- **Every rating group still wins weeks, but higher-rated players win most.** On the full Wednesday season the weekly award splits 3 / 1 / 14 across players rated 13 or less, 14–15 and 16 or more (who hold 30%, 19% and 51% of the player-nights). The ADA's own award splits 0 / 0 / 18. (An earlier version of this document said 3 / 5 / 9; that split could not be reproduced and is corrected here.)

## Built on the ADA rules you know

Scoring v2 and Handicap v2 follow the ADA's own rules closely. Where we differ, the reason is given next to the difference.

**What is the same**

- **Handicaps use the Neutralizer's method.** The lower side starts at 501 × (lower ÷ higher), and cricket free marks are 21 × (1 − lower ÷ higher). Both match the worked examples in the ADA rulebook exactly, and free marks are placed the ADA's way: any numbers, no more than 2 on one number.
- **Player of the Week uses Member of the Week's recipe.** You score for beating your own rating, for winning games and for big shots (hat tricks, ton-80s, 9-mark rounds). All three are in Scoring v2.
- **Same game, same team points.** The 11-leg format is the same, and team points are legs won.

**Where we differ, and why**

- **Cricket head starts come from cricket averages (MPR).** The Neutralizer uses one 01-based rating for both games, so a pair better at cricket than at 01 gets more help than it needs, and the reverse. On Wednesday the weaker side won 27% of cricket legs at gaps of 0.4–0.7 MPR.
- **Head starts are capped (175 points, 7 marks).** The ADA's charts stop at a start of 121 in 301 and 201 in 501 (a head start of up to 60% of the game, the same floor the NDA uses); Wednesday's 501 head starts reached 240 points. Its two-marks-per-number limit allows up to 14 free marks in cricket. The biggest gaps tend to come from the shakiest numbers, like one bad first night, and the caps keep any team from starting more than about a third of the game ahead.
- **Beating your own rating is counted per turn.** The ADA compares your night's average with your rating, so one 180 moves it a lot. Ranking every turn means each good turn counts and no single turn can decide a week.
- **Two parts are added: skill and finishing.** Skill makes a high average a small advantage instead of a penalty. Finishing rewards closing legs.
- **The values are published.** Every player can see how their night was scored.

## The formula

Every turn earns points, plus bonuses for big shots, finishing and winning. The night score is the total divided by turns thrown, times 100, so a long night of doubles and a short night of singles compare fairly.

| Part | What it rewards | Points |
| --- | --- | --- |
| **Personal achievement** (vs player median) | Beating your own normal | 0–10 per turn: 0 for a turn at your median (your middle turn), 10 for one as good as your best |
| **Skill** (vs league median) | Good darts by league standards | A turn below your median can still earn up to 3 if it beats the league's median turn. Each turn takes the better of its personal or skill points |
| **Big shots** | The rare turns | +1 for a ton or 5 marks, +2 for 140+ or 7 marks, +4 for 180 or 9 marks |
| **Finishing** | Checkouts and cricket game shots | +3 each: a 01 checkout, or the turn that closes out a cricket leg your side won |
| **Winning** | Legs won | +10 per leg won, to each player on the winning side |

In symbols, for a night of $T$ turns, where $p_t$ is turn $t$'s percentile among your own earlier turns and $q_t$ its percentile among the league's earlier turns (01 and cricket ranked separately):

```math
\text{Night score} = \frac{100}{T}\left(\sum_{t=1}^{T}\max\Big(10\max(0,\,2p_t-1),\;3\max(0,\,2q_t-1)\Big) + B + 3F + 10W\right)
```

where $B$ is the night's big-shot bonus points, $F$ the checkouts and cricket game shots, and $W$ the legs your side won.

**Night score = (total points ÷ turns thrown) × 100.** Player of the Week is the highest night score. The MVP standing is unchanged: the average of your best 10 nights, ranked once you have played half the league nights. Subs are not ranked.

**Worked example.** Sierra Rensch, Monday 23 November: 61 turns, won 6 of 9 legs.

| Part | Points |
| --- | --- |
| Personal achievement, across 61 turns | 189.0 |
| Skill | 1.3 |
| Big shots: 5 marks, 100, 103 | 3 |
| Finishing: 5 checkouts or game shots × 3 | 15 |
| Winning: 6 legs × 10 | 60 |
| **Total** | **268.3** |
| **Night score: 268.3 ÷ 61 × 100** | **440** |

Scores are points per 100 turns, so they read as whole numbers in the hundreds: nights run about 300 to 500. Sierra's 440 means she averaged 4.4 points a turn.

## Where each part's points come from

Average night on Wednesday, for players across the range:

![Average Wednesday night by part, for six players](docs/img/potw_parts_wednesday.svg)

| Player | Season 3DA | Personal achievement | Skill | Big shots | Finishing | Winning | Night score |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Bleu Patino | 56.7 | 235 | 12 | 17 | 21 | 98 | 383 |
| Nathan Markham | 58.9 | 244 | 11 | 16 | 22 | 85 | 378 |
| Larry Shattuck Jr. | 50.4 | 255 | 5 | 8 | 17 | 88 | 374 |
| April Lapthorne | 37.4 | 278 | 0 | 1 | 11 | 72 | 361 |
| Beth Davis | 38.8 | 254 | 0 | 3 | 6 | 56 | 319 |
| Kurt Schmelzel | 36.4 | 258 | 0 | 1 | 6 | 50 | 316 |

The personal part averages about 250 for everyone, whatever their average, so it is fair by design. Skill shows up where it is earned on the board that night: more legs won, more checkouts, more big turns. A low-average player who wins legs and plays above their normal, like April Lapthorne, scores close to the league's best.

## What stays the same

- **Beat your own normal.** This is still the core, about two-thirds of a typical score. It is the same idea as the ADA's rating-based Member of the Week.
- **Per turn.** Scores are per turn thrown, so format and number of legs don't matter.
- **01 and cricket on one scale.** Monday's 19-points-a-mark equivalence carries over to big shots, and the league's own data confirms the pairs are about equally rare:

| 01 turn | How often (Wed) | Cricket turn | How often (Wed) |
| --- | --- | --- | --- |
| Ton (100+) | 4.8% | 5 marks | 6.5% |
| 140+ | 0.8% | 7 marks | 0.9% |
| 180 | 0.07% | 9 marks | 0.09% |

- **Closing still counts**, now as its own finishing bonus.
- **MVP rules**: best 10 nights, ranked after half the league nights, subs listed separately.
- **Handicaps are unchanged.** They use the ADA Neutralizer's own ratio rule (Handicap v2).

## Why the differences help

- **No numbers set from early results.** Scoring v1 needs the league average (40.7 3DA, 1.55 marks) and the 0.65 weighting, and they only prove right or wrong after weeks of play. Scoring v2 ranks each turn against your own history and the league's turns, so it adjusts itself. The same values work on Monday and Wednesday.
- **Winning counts.** Darts is about winning legs. Scoring v1 ignores results.
- **A 180 earns something extra.** It answers "why didn't my 180 win?" without letting one lucky turn decide the week.
- **Easy to show.** The Bar Card's stats panel shows each player's five parts with the working for each one (tap a week to see any night), and the weekly report shows the winner's parts. Every player name in the report opens that panel, so anyone can see why they placed where they did. The ADA's MOTW values aren't published.

## What we kept from the ADA's MOTW

Very close: it's the same family of formula. Everything in the ADA's MOTW (beating your own rating, winning games, bonuses for big shots) has a direct equivalent here, and skill and finishing are the two additions.

In symbols, the ADA publishes the shape of its Member of the Week but not the weights $w_1$ and $w_2$:

```math
\text{MOTW} = w_1\cdot\frac{\text{games won}}{\text{games played}} + w_2\cdot\left(\text{game PPDA} - \text{starting PPDA}\right) + \text{hat tricks} + \text{ton-80s} + \text{nine-marks}
```

Each ADA ingredient has a matching part in our formula above: $w_1\cdot\text{games won}/\text{games played}$ matches the winning part ($10W$), $w_2\cdot(\text{game PPDA} - \text{starting PPDA})$, how far you beat your own rating, matches the personal part, and the bonuses match the big shots ($B$). The skill credit and the finishing bonus ($3F$) are our two additions.

| Our part | ADA's MOTW | Same idea? |
| --- | --- | --- |
| **Personal achievement** (beat your own normal) | Game PPDA minus your starting PPDA: how far you beat your own rating that night | Yes, measured differently |
| **Winning** (+10 per leg) | Weight × percentage of games won | Yes |
| **Big shots** | Bonuses for hat tricks, ton-80s and 9-mark rounds | Yes, but ours has more tiers and smaller values |
| **Skill** | Nothing explicit; skill shows up through wins, helped by ADA handicaps that favor the stronger side | Ours is new |
| **Finishing** | Nothing we could find | Ours is new |

**Where we differ, and why:**

1. **How "beat your normal" is measured.** The ADA takes the difference between your average for the night and your rating, so one 180 moves the needle a lot and a steady night may not. We rank every turn against your own past turns, so each good turn counts and no single turn can count for more than 10.
2. **Cricket counts.** In the Wednesday data, ADA's MOTW mostly followed singles 01 points per dart. Our personal part treats a good cricket turn the same as a good 01 turn. Cricket is four of the 11 legs, so it should count toward the award.
3. **The values are published.** The ADA's weights and bonus values aren't published. Ours are in DECISIONS.md and on the Sheet, and every player can see their own five parts.
4. **Handicaps use the same rule, with two small differences.** Winning counts in both, but Monday's handicaps give the weaker side a better chance, so wins favor strong players less than on Wednesday.

**For Wednesday players:** you keep the scoring idea you know (beat your rating, win games, earn bonuses for big shots). We've published the formula, counted cricket alongside 01, and added credit for finishing and steady skill. That's why the season ranking comes out close to the ADA's while the weekly award goes round to more players.

## Is it fairer?

Wednesday, 20 ranked regulars. The Scoring v1 and percentile-only columns are from the first analysis (weeks 1 to 17) and were not re-run; the Scoring v2 and ADA columns use the full 18 weeks:

| | Scoring v1 | Percentile only | Scoring v2 | ADA MOTW (actual) |
| --- | --- | --- | --- | --- |
| Weekly winners, by the ADA rating that week: 13 or less / 14–15 / 16 or more | not re-run | not re-run (the personal part alone gives 4 / 7 / 7) | 3 / 1 / 14 | 0 / 0 / 18 |
| Bleu Patino's MVP rank | 20th | 16th | 2nd | 1st |
| Nathan Markham | 17th | 3rd | 1st | 2nd |
| Kurt Schmelzel | 1st | 11th | 16th | 20th |
| Agreement with ADA season ranking (1 = same order, −1 = reversed) | −0.67 | 0.32 | 0.83 | — |

![Wednesday Player of the Week winners by rating group, under each rule](docs/img/potw_winners_by_group.svg)

Scoring v2 gives Wednesday players a leaderboard close to the one they know from the ADA, while more players still get a shot at a weekly win than under the ADA (12 different winners over 18 weeks against 7). Scoring v1 nearly reverses the ADA order. **Correction, 15 Dec:** an earlier version of this table showed Scoring v2's weekly winners as 3 / 5 / 9. That split could not be reproduced. Grouped by the ADA rating that week, the higher-rated group, with 51% of the player-nights, wins 14 of the 18 weeks; the chart above shows the corrected counts.

**Scoring v2 MVP standings, Wednesday season, after 17 weeks (the final 18-week standings are in the Wednesday write-up; Scoring v1 ranks were not re-run):**

| Rank | Player | Season 3DA | Score | Scoring v1 rank |
| --- | --- | --- | --- | --- |
| 1 | Nathan Markham | 58.9 | 419 | 17 |
| 2 | Bleu Patino | 56.7 | 412 | 20 |
| 3 | Larry Shattuck Jr. | 50.4 | 408 | 7 |
| 4 | Peyton Markham | 53.2 | 402 | 9 |
| 5 | Joshua Satrom | 56.8 | 392 | 19 |
| 6 | Danny Reed | 49.3 | 386 | 16 |
| 7 | Ryan Quist | 39.3 | 384 | 8 |
| 8 | Kevin Tenorio | 47.4 | 384 | 4 |
| 9 | Ben Newman | 53.2 | 378 | 14 |
| 10 | Karlton Zeitz | 50.7 | 378 | 15 |

Ryan Quist (39.3 3DA) holds 7th, so the top 10 is not just the highest averages.

## Monday so far

Five weeks, all final. The numbers are small, so treat this as an example, not evidence. Weeks 1 to 3 were first published under Scoring v1 and then rescored; weeks 4 and 5 were scored under Scoring v2 from the start.

| Week | Player of the Week (Scoring v2) | 2nd and 3rd | First published (Scoring v1) |
| --- | --- | --- | --- |
| 16 Nov | Josh Bieber 395 | Larry Shattuck, Matthew Meyer | April Lapthorne |
| 23 Nov | Karlton Zeitz 498 | Sierra Rensch, Shadd Cordrey | Sierra Rensch |
| 30 Nov | Shadd Cordrey 451 | Julie Dirks, Larry Shattuck | Mary Mejeur |
| 7 Dec | Karlton Zeitz 445 | Mary Mejeur, Scott Mejeur | n/a |
| 14 Dec | Jacob Shaw 404 | Julie Dirks, Karlton Zeitz | n/a |

Scoring v2 MVP top 5 after week 5: Karlton Zeitz 416, Shadd Cordrey 363, Julie Dirks 360, Jacob Shaw 358, Josh Bieber 352.

**Disclosure:** Karlton Zeitz, who asked for this analysis, has won weeks 2 and 4 under Scoring v2 and leads the Monday MVP standings (he was 2nd in week 2 under Scoring v1). The committee should weigh Scoring v2 on the Wednesday season, where the sample is large.

## What we tried along the way

1. **Scoring v1 as written** (points above your average, weighted by league ÷ your average to the 0.65). Balanced on Monday's first weeks but on Wednesday's stronger field it sinks the best players. Fixing it means re-tuning the weighting for each league.
2. **Weighting tuned to 0.4 for Wednesday.** Evened out the groups, but only by tuning after the fact.
3. **Percentile scoring** (each turn against your own history). Removes the penalty with no tuning, but a high average is only neutral: Bleu 16th.
4. **Blend each turn with the league.** Even a 25% league share handed 13 of 17 Wednesday weeks to the higher third and none to the lower third, because strong players beat the league's typical turn on nearly every turn.
5. **Cushion for below-normal turns.** Works, and it became Scoring v2's skill part, but on its own it only rewards one aspect.
6. **Bigger big-shot bonuses.** At +2 / +4 / +8 or more, the higher third won 12 to 16 of 17 weeks. Big turns are rare, so a big bonus decides weeks by luck. We kept it at +1 / +2 / +4.
7. **Consistency** (few off turns). Considered and left out: it strongly favors high averages (+13% per 10 3DA on its own), and the personal and skill parts already reward a steady night.

## How the values were chosen

The committee's goals came first: a high average should be a small advantage, every average group should still win weeks, and beating your own normal should stay the biggest part. We tested a range of values on both leagues together and picked round numbers that meet those goals. They are then fixed, not re-tuned each season. Because each part is measured against your own turns or the league's own turns, the values do not depend on how strong a league is.

## Caveats

- Wednesday legs were played under ADA handicaps, where the weaker side wins less often than under Monday's. So the winning part probably favors strong players a little more in this test than it would under Monday handicaps.
- A player's first night has no history, so it is compared with that night's own turns. A pooled comparison with similar-average players is an option.
- Monday has only 5 weeks of data.
- Wednesday data and the ADA comparisons come from the separate write-up: [Cheers Wednesday League: an experiment](CHEERS_WEDNESDAY_LEAGUE_EXPERIMENT.md).

## Status

Scoring v2 has been in use since 4 Dec, awaiting committee approval. The weekly update, weekly report, Bar Card stats panel, DECISIONS.md and the Google Sheet all use it and show each player's five parts, and weeks 1–3 were rescored so the season is on one rule. If the committee asks for changes, the result becomes Scoring v3. One possible Scoring v3, awards based on skill with no handicap or personal achievement, is recorded for discussion in DECISIONS.md (item 3) and is not adopted.
