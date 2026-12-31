# Chapter 5: Punches in Motion Capture

## 5.1 Data

The Carnegie Mellon University motion-capture collection contains five recordings labelled as boxing, two by one person (subject 13) and three by another (subject 14). They were made with an optical system at 120 frames a second and are used here in a public conversion that gives the position and rotation of each joint. The accompanying notes state no restriction on use.

Three limits come with the data. Nothing is known of the subjects' experience; they may be boxers or people asked to box. They struck at air, so there is no contact, no target and no opponent. And two people are two people, however many punches they throw. Confidence intervals below resample stretches of recording and punches within them, which protects against over-counting neighbouring punches but cannot make two subjects into a sample of boxers.

## 5.2 Method

Positions were reconstructed from the joint rotations, converted to metres and smoothed with a 12 Hz low-pass filter that does not shift events in time. A punch is a peak of the fist's speed relative to the hips during which the arm lengthens. For each punch the times of peak speed were found for:

- the **hips**, as the turning speed of the line between the hip joints about the vertical;
- the **chest**, as the turning speed of the line between the shoulder joints;
- the **shoulder joint**, as the angular speed of the upper arm relative to the chest;
- the **elbow**, as the speed of its extension.

Each was searched for within 300 ms before to 67 ms after the fist's peak. Whole-body quantities use standard segment masses (Winter, 2009, as commonly tabulated): upper arm 2.8% of body mass, forearm and hand 2.2%, head and trunk 57.8%.

The analysis was written twice. A first script was audited line by line. A second was then written independently, with its own punch detector, sharing only the code that reads the files. The first found 148 punches and the second 129. The audit found no error in the first script's timings. It found one weakness: about 19% of the speed peaks it accepted belonged to the hand's return and not to a punch.

**Table 5.1.** The two analyses compared: median time before the fist's peak speed, straights.

| | First script | Second script | 95% interval, second script |
|---|---:|---:|---:|
| Hips, lead straight | 83 ms | 88 ms | 67 to 125 |
| Hips, rear straight | 100 ms | 100 ms | 67 to 112 |
| Chest, lead straight | 50 to 58 ms | 50 ms | 42 to 75 |
| Chest, rear straight | 50 to 58 ms | 50 ms | 29 to 58 |

At 120 frames a second one frame is 8.3 ms, so the two agree to within a frame.

## 5.3 Results

**Table 5.2.** Straights in motion capture: median and middle half.

| | Lead straight (n = 60) | Rear straight (n = 59) |
|---|---:|---:|
| Fist's peak speed (m/s) | 5.1 (4.5 to 5.6) | 5.8 (5.0 to 6.4) |
| Start to full extension (ms) | 167 (148 to 192) | 192 (167 to 225) |
| Full extension to return (ms) | 308 (208 to 408) | 358 (267 to 467) |
| Hips' peak against the fist's (ms) | −88 (−135 to −58) | −100 (−125 to −67) |
| Chest's peak against the fist's (ms) | −50 (−75 to −33) | −50 (−67 to −33) |
| Shoulder joint's peak against the fist's (ms) | +17 (0 to +35) | +8 (−8 to +21) |
| Elbow's peak against the fist's (ms) | +17 (+17 to +25) | +17 (+17 to +25) |
| Chest turn, start to end (degrees) | 45 (38 to 57) | 67 (53 to 77) |
| Hip turn, start to end (degrees) | 30 (19 to 37) | 48 (32 to 59) |
| Lead foot turn (degrees) | 12 (5 to 27) | 11 (0 to 20) |
| Rear foot turn (degrees) | 26 (5 to 47) | 19 (6 to 33) |
| Margin of balance at extension (cm) | +0.6 (−1.9 to +2.3) | −0.6 (−2.2 to +0.6) |
| Kinetic energy of the body at the peak (J/kg) | 0.67 (0.53 to 0.85) | 0.67 (0.55 to 0.91) |

The remaining ten punches, nine uppercuts and one hook, are too few for more than examples.

![Dots for each punch and a bar for the middle half, for hips, chest, shoulder joint and elbow, with lead and rear straights in two colours. Hips peak about 90 to 100 ms before the fist, chest 50 ms before, shoulder and elbow 8 to 17 ms after.](../figures/fig-01-order-of-peaks.svg)

*Figure 5.1.* When each part reached its own greatest speed, against the fist's greatest speed at 0. Each dot is one punch; bars show the middle half and large dots the median. Dots at +67 ms lie at the edge of the search window and mean "no earlier peak found".

### 5.3.1 The order

Hips before chest before arm is the usual order and far from a universal one. The hips peaked before the chest in 83% of lead and 88% of rear straights, and the chest before the shoulder joint in 93% of lead straights. The complete order, hips, chest, shoulder, elbow, held in 42% of lead and 64% of rear straights. In the lead straight the shoulder joint peaked before the elbow in only 38%: at that joint the sequence ends in something close to a tie.

The fist's own peak comes *before* the elbow's. This is geometry and not a failure of coordination. As the arm nears straight, a given rate of elbow extension moves the fist less and less, so the fist can slow while the elbow still speeds up.

### 5.3.2 Does the timing pay?

If the order matters for speed, then among punches by the same hand in the same recording, those with a better-separated order should be faster. Table 5.3 gives rank correlations after ranking within each recording and hand, so that people and sessions are not compared with one another.

**Table 5.3.** What goes with a faster fist, 119 straights.

| Against the fist's peak speed | Correlation | 95% interval |
|---|---:|---:|
| Peak turning speed of the chest | 0.69 | 0.59 to 0.78 |
| Peak turning speed of the hips | 0.64 | 0.51 to 0.74 |
| Kinetic energy of the whole body | 0.60 | 0.46 to 0.71 |
| Time from start to extension | 0.22 | 0.04 to 0.40 |
| Hips, chest and shoulder in order (yes or no) | 0.22 | 0.01 to 0.40 |
| Time of the hips' peak | 0.12 | −0.08 to 0.31 |
| Time of the chest's peak | 0.08 | −0.09 to 0.25 |
| Time to return | 0.08 | −0.11 to 0.26 |
| Margin of balance | 0.07 | −0.11 to 0.24 |
| Mean distance of the guard hand | −0.01 | −0.20 to 0.17 |

How *fast* the trunk turned went strongly with the speed of the fist. How *early* it turned did not, within the precision of the data. Having the segments in the right order went with speed weakly. The correlation with trunk speed is partly built in, because the shoulder carries the fist, but it remains when the fist's speed is measured relative to the hips (0.79 for the chest).

This is what the model of Section 3.3 predicts: near the best delay the curve is flat, so variation of a few tens of milliseconds costs almost nothing. For these two people, "turn harder" described the difference between a slow punch and a fast one, and "turn sooner" did not. The finding is about punches within one person's habit. It does not show that a person who habitually turns everything at once would do as well.

### 5.3.3 Do the qualities conflict here?

Chapter 3 predicted trade-offs of speed against balance, recovery and guard. Within these recordings the correlations of speed with all three are near zero (Table 5.3), with intervals that exclude strong relations. The predicted conflicts did not appear.

There are two readings. The subjects may have varied little in commitment, so that the trade-off existed and was not visited; the model's range of leg drive, 0 to 35 cm, is far wider than anything seen in shadow-boxing. Or the conflicts may be weaker in people than in the model. The data cannot decide. The prediction is recorded as unconfirmed.

### 5.3.4 Balance and energy

At full extension the centre of mass was over the edge of the base of support, within a centimetre or two on either side, in the typical punch of either hand. The straights ended at the limit of static balance. The weight on the front foot, judged from the position of the centre of mass, was 59% in the lead straight and 65% in the rear, against 61 ± 25% reported for the rear straight in elite boxers (Dinu & Louis, 2020, Table 1).

The arm's forward momentum at the peak, divided by the fist's speed, corresponds to 3.3% of body mass for the lead hand and 3.5% for the rear: 2.5 and 2.6 kg for a person of 75 kg. Measured effective masses are 2.6 to 2.9 kg (Section 2.2). The agreement supports the account of a straight as the momentum of an arm. It is not independent evidence about these two people, because the arm's mass was taken from a table.

## 5.4 Hooks and uppercuts

Only one hook, with the lead hand, passed the test of a bent elbow and a fist moving across the line to the target. It deserves description only because published degrees for a hook's trunk and feet were not found at all. The elbow was at 55 degrees when loaded and 131 at the end; at the end it lay 2 to 3 cm below the shoulder and 11 to 12 cm below the fist, so that the forearm rose by 35 degrees. The chest turned 88 to 94 degrees and the hips 62 to 65. The hips peaked 142 ms and the chest 117 ms before the fist. The lead foot turned by 1 degree. This boxer did not pivot, contrary to what coaches teach.

Published angles at impact are nearer a right angle: 98 to 103 degrees (Bingül et al., 2018, Table 1) and 117 ± 23 degrees (Dinu & Louis, 2020, Table 1). A single specimen at 131 is within the second range and says nothing about which is better.

Four rear uppercuts turned the chest 86 degrees, the hips 64 and the rear foot 42, all larger than in the straights.

Haislet's instruction for the lead hook (1940, pp. 41–46) describes the same order in words: the hip and shoulder turn while the hand stays, and the arm follows only when the turn has used up the shoulder's range. The one hook captured, with its longer leads of 142 and 117 ms, fits that instruction. So would many other movements.

## 5.5 Comparison with the literature

**Speed.** These fists moved at 5 to 6 m/s against 6.3 to 9 m/s in Table 2.1. Trunk ranges are close to those of elite boxers (45 against 42.7 degrees for the lead straight, 67 against 73.0 for the rear; Wan & Liu, 2026, Results) but peak turning speeds of the chest are higher here, 293 and 415 against 220 and 270 degrees per second. The likeliest cause is a difference of definition: the line between the shoulder joints moves with the shoulder blades as well as the trunk. The number should not be read as evidence of superior rotation.

**Duration.** Wan and Liu's 442 and 667 ms cover a longer phase than the 167 and 192 ms here, which begin with the fist. The figures cannot be compared.

**Order.** The hips' lead of 88 to 100 ms is close to the 109 ms between pelvis and elbow peaks that follows from the handball review (−118 and −9 ms; Serrien & Baeyens, 2018, Results), a coincidence between different movements timed against different events. The late shoulder peak agrees with the same review and with the unverified report about hooks and uppercuts. Among the nine captured uppercuts there are too few to test it.

## 5.6 Summary

Hips lead by about a tenth of a second and the chest by half that. The order is common, not universal. Trunk speed, not trunk timing, went with fist speed. The timings are robust to a rewritten analysis. They describe two people of unknown skill hitting nothing, and are an example, not a standard.
