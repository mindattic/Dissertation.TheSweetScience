# Chapter 4: A Scoring Rule Fixed in Advance

## 4.1 Why in advance

An analyst who admires a boxer can always find a measure on which that boxer comes first. The defence is to fix the measure before seeing the measurements. The rule in this chapter was written and archived under a dated record before the joint-finding software had been run on any clip. Still frames of the clips had been looked at to learn what they contained: who is in them, how large, from what side. No quantity had been taken from them. Departures made afterwards are listed in Section 4.7.

## 4.2 The unit

The unit is one punch. It is found by the same procedure in motion capture and in film: a local maximum of the wrist's speed relative to its own shoulder, during which the distance from shoulder to wrist grows by at least a quarter of the arm's length and ends above 60% of it. Lengths are in **torso lengths**, the distance from the middle of the shoulders to the middle of the hips, so that the size of the boxer in the picture does not matter.

A punch counts only if the boxer is identified and large enough in the picture (150 pixels from nose to ankle, or 100 from nose to hip when the feet are out of shot), and if the software reports a confidence of at least 0.4 for nose, shoulders, elbows, wrists and hips in at least 80% of the frames.

## 4.3 The indicators

**Table 4.1.** The five indicators.

| Indicator | Definition | Better | Quality it stands for |
|---|---|---|---|
| Cover | Mean distance from the hand that is not punching to the nose, from start to full extension, in torso lengths | Smaller | Exposure (3.5) |
| Balance | Horizontal distance from the estimated centre of mass to the middle of the ankles, divided by half the distance between the ankles, at full extension | Smaller | Stability (3.4) |
| Recovery | Time from full extension until 80% of the reach has been withdrawn, divided by the time from start to full extension | Smaller | Recovery (3.6) |
| Readiness | Share of the frames between punches with at least one wrist within 0.75 torso lengths of the nose | Larger | Guard (3.5) |
| Order | Hips' turning peak, then shoulders', then the fist's | In order | Timing (3.3) |

Speed and force are absent because film of unknown speed cannot give them. Accuracy, distance, choice of punch and feinting are absent because a single camera and a single boxer's skeleton cannot give them. The rule therefore scores *form*, the part of technique that shows in one body, and not boxing ability. A boxer can score badly here and be great.

## 4.4 From measurement to score

Each indicator becomes a number from 0 to 1 on a straight line between two anchors: the worst and best tenths of the same quantity in the motion-capture punches, projected on a flat side-on picture. For cover the anchors are 1.18 and 0.74 torso lengths; for balance 0.57 and 0.11; for the recovery ratio 3.62 and 0.73. The anchors do not depend on any film. A score of 1 means "as good as the best tenth of 129 punches by two people of unknown skill" and nothing grander.

## 4.5 The gate

An indicator is used only if validation (Chapter 6) recovers it with a correlation of at least 0.5 with the truth and a bias smaller than half the distance between its anchors. An indicator that fails is reported as not measurable. It is not given a smaller weight, estimated by eye or replaced.

## 4.6 Ranking and naming

The composite is the equally weighted mean of the indicators that pass. Its uncertainty is found from 10,000 draws. Each draw resamples shots with replacement, then punches within shots, and draws the weights uniformly from all sets of non-negative weights that sum to one. The result is each boxer's *probability of ranking first*.

A boxer is ranked in a setting, training or fight, only with at least 10 counted punches from at least 2 shots. A boxer is named as the most correct only when first in at least 95% of the draws. Otherwise the answer is that the footage does not single anyone out. Training and fight are compared for a boxer with at least 5 counted punches in each, by the difference of medians and a 95% interval from the same resampling.

The rule can thus end without a name. That was decided before anyone knew whether it would.
