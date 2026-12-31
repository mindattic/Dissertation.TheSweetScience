# Scoring rule for the film study, fixed before any film was measured

Written 30 December 2026, before the pose estimator had been run on any clip. Contact sheets of the clips had been looked at to see
what they contain (shot sizes, who is in them); nothing had been measured. Any later departure from this file is listed at the end.

## 1. Unit of analysis

One punch: a local maximum of the wrist's speed relative to its own shoulder, in torso lengths per frame, during which the
shoulder-to-wrist distance grows. A torso length is the distance from mid-shoulder to mid-hip, median over the shot.

A punch counts only if, from its start to its end, the boxer is identified, stands at least 150 pixels tall from nose to ankle (or
at least 100 pixels from nose to hip when the ankles are out of shot), and the wrists, elbows, shoulders, hips and nose are found with a confidence of at least 0.4 in at
least 80% of the frames.

## 2. Indicators

| Indicator | Definition | Better |
|---|---|---|
| Cover | Mean distance from the wrist that is not punching to the nose, from the punch's start to its full extension, in torso lengths | smaller |
| Balance | Horizontal distance in the picture from the estimated centre of mass to the middle of the ankles, divided by half the ankles' separation, at full extension | smaller |
| Recovery | Time from full extension back to 20% of the punch's extension gain, divided by the time from start to full extension. A ratio, because the camera speed of silent film isn't known | smaller |
| Readiness | Share of the frames between punches in which at least one wrist is within 0.75 torso lengths of the nose | larger |
| Order | Hips' and shoulders' turning peak before the wrist's (hip lead minus zero, in frames) | in order |

Each becomes a score from 0 to 1 by a straight line between two anchors: the worst and best tenths of the same quantity measured on
the motion-capture punches projected to a side-on camera. Anchors don't depend on any film.

## 3. Gate

An indicator enters the score only if the validation (motion capture projected, degraded and sampled at the film's rate; and
rendered figures passed through the pose estimator) recovers it with a correlation of at least 0.5 against the truth, and with a bias smaller than
half the distance between its anchors. An indicator that fails is reported as not measurable and isn't scored.

## 4. Composite and its sensitivity

The composite is the equally weighted mean of the indicators that pass. Its sensitivity: 10,000 draws, each resampling shots and then
punches within shots with replacement, and drawing the weights uniformly from the simplex (Dirichlet with all parameters 1). The result reported is each
boxer's probability of ranking first, not only the point ranking.

## 5. Minimum data and the rule for naming anyone

A boxer is ranked in a setting (training or fight) with at least 10 counted punches from at least 2 shots. A boxer is named as most
correct only if they rank first in at least 95% of the draws. Otherwise the answer is that the footage doesn't single out anyone.

## 6. Training against fight

For each boxer with at least 5 counted punches in each setting: the difference of medians for every indicator, with a 95% interval from the same
resampling. The setting is confounded with camera, opponent and target; the paper must say so.

## Departures and clarifications

Written 31 December 2026, after the projection test and still before any film was measured.

1. Balance passes the gate only for a camera square to the boxer's line. At 30 degrees off it fails (correlation 0.37). The angle of the film cameras can't be controlled or measured well, so balance is left out of the composite. It is reported, not scored.
2. Order fails the gate at every frame rate tried once joint errors are included. It isn't scored.
3. A person the source doesn't identify ("van Klaveren or opponent", "or partner") is described but never ranked.
4. The first Dempsey-Tunney fight (1926) and the Dempsey-Carpentier film (1921) are excluded because the boxers can't be told apart by what the source states.

### Gate decision after the rendered-figure test

Written 31 December 2026, 00:40. State of knowledge at this moment: the medians of Hamadouche's training film and of the unnamed van Klaveren groups had been printed. Nothing had been measured in the Tunney-Dempsey fight, in Tunney's training or in Kokkonen's film, so no comparison between ranked boxers had been seen.

5. The two tests disagree in places. An indicator is scored only if it passes in both tests and at both camera angles tried within 45 degrees of the side. That is the strictest reading of the gate.
   - Cover passes everywhere (0.80 to 0.97). Scored.
   - Readiness passes (six views of three recordings, small bias), on thin evidence. Scored.
   - Recovery fails from the side on the rendered figure (0.29), though it passes at 45 degrees (0.81) and in the projection (0.59, 0.63). Not scored.
   - Balance fails in the projection at 30 degrees (0.37), though it passes on the rendered figure (0.93, 0.98). Not scored.
   - Order fails. Not scored.
6. The ranking will also be reported with recovery added, and with recovery and balance added, to show what this decision changes.
7. The bootstrap uses 2,000 resamples per boxer, combined at random into the 10,000 draws.
