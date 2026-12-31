# The Sweet Science

**Download:** [PDF](https://raw.githubusercontent.com/mindattic/Dissertation.TheSweetScience/main/exports/The%20Sweet%20Science.pdf) &middot; [Word](https://raw.githubusercontent.com/mindattic/Dissertation.TheSweetScience/main/exports/The%20Sweet%20Science.docx)
### A Mathematical Definition of Good Boxing and Its Measurement by Motion Capture

_by MindAttic_

## Abstract

*31 December 2026.*

What could it mean to box perfectly, and what do the qualities of good technique look like in real punches? This paper gives mathematical form to nine qualities of boxing: momentum and effective mass, the timing of body segments, balance, exposure, recovery, visibility against reaction time, distance and angle, energy, and the choice of punches as a zero-sum game. Simple models show that these qualities compete, so that no technique is best on all of them, and that improving a punch can make it right to throw it less often. When three consequences of a straight punch were weighted at random, no leg drive at all was the best choice in 65% of weightings and the greatest leg drive in 11%. In motion capture of 129 punches by two people of unknown skill, the hips turned fastest a median of 88 ms (lead straight) and 100 ms (rear straight) before the fist reached its greatest speed, and the chest 50 ms before. Two separately written analyses agree on these figures. A two-stage model gives delays of the same size and values them at 1 to 8% of fist speed. The speed of the chest's turn went with the speed of the fist (rank correlation 0.69, 95% interval 0.59 to 0.78); its timing did not (0.08, −0.09 to 0.25). The conflicts between speed and balance, recovery and guard that the models predict did not appear in these recordings. In these punches the fast ones were those in which the trunk turned faster, not those in which it turned earlier. "Perfect" has a meaning in boxing only after the qualities have been weighted.

**Keywords:** boxing; biomechanics; punching; kinetic chain; proximal-to-distal sequencing; effective mass; motion capture; game theory; Pareto efficiency

## Statement on Authorship and Method

This paper, *The Sweet Science*, was written by its author with the assistance of large language models, which drafted text, wrote analysis code and prepared research notes under the verification rule below. The question, the decision to pursue it and the final judgement on every claim belong to the author. This statement is the paper's only account of how it was written.

The verification rule is that no source is cited as checked unless it was. Every work in the reference list is recorded in Appendix B at the level at which it was read: full text, abstract or publisher's page, or record only. Claims attributed to works read only in abstract are confined to what the abstract establishes. Corrections found on checking are listed there.

No measurement in this paper is invented or filled in.

## Abbreviations and Terms

| Term | Meaning |
|---|---|
| Chest line | The line between the two shoulder joints seen from above; its turning includes movement of the shoulder blades |
| Effective mass | The mass that, at the fist's speed, would carry the momentum delivered (Section 3.2) |
| Cover | Mean distance from the hand that is not punching to the chin (Section 3.5) |
| Efficient | Not beaten on one quality without a loss on another (Section 3.1) |
| Extrapolated centre of mass | The centre of mass moved forward in proportion to its speed (Section 3.4) |
| Lead (of a segment) | Time by which a segment's peak speed comes before the fist's |
| Recovery ratio | Time to bring the arm back divided by the time to send it out (Section 3.6) |

| Abbreviation | Meaning |
|---|---|
| J, kJ | Joule, kilojoule |
| ms | Millisecond |
| N, N·s | Newton, newton second |
| *r* | Correlation coefficient |

## Chapter 1 — Introduction

### 1.1 The question

Boxing has been called a science for two centuries, mostly by people who meant that it rewards thought. This paper takes the word literally and asks three things. What could it mean, in quantities that can be measured, to box perfectly? What do those quantities look like in real punches? And which of them goes with a faster fist?

The first question has a mathematical answer, and it is not the one the word "perfect" suggests. A punch can be ranked on speed, on momentum, on how little warning it gives, on how safe it leaves the person who threw it. These rankings disagree, and no mathematics chooses between them. The second and third questions have experimental answers. Some of the most discussed qualities of good technique, above all the order in which hips, chest and fist reach their greatest speed, happen in intervals of 50 to 100 milliseconds. They can be read in motion capture, and once read they can be compared with the speed they are supposed to produce.

### 1.2 What the paper does

Four steps follow in order.

1. **Literature.** Chapter 2 reviews what has been measured about punches, about the order of body segments in fast arm movements, and about defence, reaction and winning.
2. **Definition.** Chapter 3 gives a mathematical form to nine qualities: momentum transfer and effective mass, the order and timing of body segments, balance, exposure and guard, recovery, visibility against an opponent's reaction time, distance and angle, energy cost, and the choice of punches as a game. It shows with small models where they conflict.
3. **Measurement.** Chapter 4 measures 129 punches by two people in a public motion-capture collection, sampled 120 times a second, and compares the results with the models and with published laboratory studies.
4. **Judgement.** Chapter 5 says what the evidence supports about correct technique and what it does not.

### 1.3 The thesis

The paper defends three claims.

**There is no single optimum.** The qualities that make a punch effective compete for the same time, the same distance and the same centre of mass. A technique can be efficient, in the sense that no other technique is better on one quality without being worse on another, and many different techniques are efficient at once. "Perfect" has a meaning only after the qualities are weighted, and the weights depend on the opponent, the rules and the moment.

**The hips-chest-fist order is real, common and small in its effect.** In motion capture the hips reach their greatest turning speed a median of 88 to 100 ms before the fist reaches its own, and the chest 50 ms before. A simple mechanical model predicts a delay of the same size. The same model says that the delay is worth a few percent of fist speed.

**Speed goes with how fast the trunk turns, not with how early.** Among the captured straights the turning speed of the chest went strongly with the speed of the fist. The time at which the chest or the hips peaked did not, within the precision of the data.

### 1.4 What the paper does not claim

It does not rank boxers or name anyone as the best. Section 5.2 explains why such a claim needs more than mechanics.

It does not claim that its two motion-capture subjects are good boxers. Nothing is known of their skill. They struck at air. They give an example of timing, not a standard.

It does not claim that correct technique wins fights. Studies of contests, reviewed in Section 2.7, find that winners differ from losers in how often they land; none of them measured the link from the mechanics of single punches to results.

### 1.5 Terms

A **straight** is a punch along the line from shoulder to target: a *lead* straight, or jab, from the front hand and a *rear* straight, or cross, from the back hand. A **hook** travels across the line of sight with a bent elbow. An **uppercut** rises. **Orthodox** boxers stand with the left foot and hand in front; **southpaws** with the right. "Lead" and "rear" are used throughout instead of left and right.

The **lead of a segment** is the time by which its peak speed comes before the fist's. The word is unfortunate beside "lead hand", but both are established. Times are given as negative when a segment peaks before the fist, so that hips at −88 ms were fastest 88 ms before the fist was.

## Chapter 2 — What Has Been Measured

This chapter reviews what laboratories have measured about punching, what is known about the order of body segments in fast arm movements, how quickly people react, how contests are judged and won, and how well movement can be measured without markers. The levels at which each source was read are in Appendix B.

### 2.1 How hard and how fast

Measured punches differ between laboratories more than between boxers, and the reason is usually the instrument. Table 2.1 lists studies whose figures were read in the original or in its abstract.

**Table 2.1.** Published measurements of punches. N = newtons.

| Study | Who | What was measured | Result |
|---|---|---|---|
| Atha et al. (1985), abstract | One world-ranked heavyweight | Instrumented ballistic pendulum | 4,096 N on a padded target; 8.9 m/s; 0.49 m travelled in 0.1 s |
| Walilko et al. (2005), abstract | 7 Olympic boxers | Straight punches to the face of a crash-test head | 3,427 N; hand speed 9.14 m/s; effective mass 2.9 kg |
| Smith et al. (2000), abstract | Elite, intermediate and novice boxers | Wall-mounted dynamometer | Force rises with standard; rear hand harder than lead |
| Liu et al. (2022), Results | Elite and junior boxers | Lead straight, optical capture, force target | 7.16 against 6.32 m/s; 1,508 against 1,035 N; impulse 24.7 against 16.8 N·s |
| Finlay et al. (2023), Discussion | Senior elite amateurs | Vertical force plate | Rear hook 2,624 N, rear cross 2,425 N, lead hook 2,524 N |
| Stewart et al. (2025), Results | Trained boxers | Force plates under both feet and at the target | Cross 1,475 N; left hook 1,374 N; right hook 1,326 N |
| Wan & Liu (2026), Results | 17 elite boxers | Lead and rear straight | 6.76 and 7.75 m/s; 1,244 and 1,556 N; 442 and 667 ms from start to end |
| Adamec et al. (2021), Results and Discussion | 50 volunteers without fight training | Fist, palm and edge of the hand against a padded target | Fist, dominant hand: 1,523 N, 7.7 m/s; effective mass 2.60 kg, or 2.76 kg with the other hand |
| Piorkowski et al. (2011), abstract | Boxers | Single punches and combinations | 9.26 ± 2.09 m/s on average for single punches; 7.49 to 8.01 m/s in combinations |

Three regularities survive the scatter. The rear hand is faster and harder than the lead (Smith et al., 2000, abstract; Wan & Liu, 2026, Results). Better boxers are faster and harder than less experienced ones, by roughly a tenth in speed and up to a half in force and impulse (Liu et al., 2022, Results). And hooks reach higher hand speeds than straights while straights arrive sooner (Piorkowski et al., 2011, abstract), a first sign that two qualities of a punch can point in different directions.

Peak force is a poor currency across laboratories. It depends on the stiffness of the target and the filtering of the signal as well as on the punch. Within one laboratory it can be very reliable: Finlay et al. (2023, abstract) report intraclass correlations of 0.89 to 0.99 for repeated tests. Between laboratories, a boxer who strikes a padded head and one who strikes a steel plate have taken different examinations.

### 2.2 Effective mass

The force and speed of a punch are joined by its effective mass: the mass that, moving at the fist's speed, would deliver the same momentum. An average forearm and hand weigh about 2.2% of body mass and an average whole arm about 5% (as used in Section 4.2), so for a boxer of 75 kg the whole arm is 3.7 kg and moves at many speeds at once. Measured effective masses of 2.6 to 2.9 kg (Adamec et al., 2021, Results; Walilko et al., 2005, abstract) come from untrained volunteers and Olympic boxers alike. They say that a clean straight carries roughly the momentum of the arm alone. The popular idea that a good punch puts the whole body behind the fist is, taken literally, wrong by an order of magnitude; the body's part is to set the arm in motion and to keep the wrist, elbow and shoulder from giving way.

Lenetsky et al. (2015, abstract) argue that effective mass deserves study as a skill of its own, since it depends on how the body stiffens at impact. Dunn et al. (2022, abstract) related punch force in highly trained amateurs to strength and power of the legs as well as of the arms.

### 2.3 The order of the segments

Throwing, striking and kicking share a pattern: large, near segments reach their greatest speed first and small, far ones last. Putnam (1993, abstract) reviewed the pattern, commonly called proximal-to-distal sequencing, and explained it through the forces that linked segments exert on each other as well as by muscles. Whether the order is *best* is a different question from whether it is *common*. Herring and Chapman (1992, abstract) found by simulation that the longest throws came from a proximal-to-distal order of torques across wide changes in the segments' properties. Alexander (1991, abstract) analysed simple models of throwing and found an optimum delay between the activation of near and far muscles: too short wastes the near muscles' work, too long lets the far muscles start too late.

The order is less tidy when joints are measured in three dimensions. Marshall and Elliott (2000, abstract) showed that long-axis rotation of the arm breaks the strict sequence. In team handball, a systematic review pooled the times of peak joint speed before ball release as −118 ms for the pelvis, −57 ms for trunk rotation, −34 ms for trunk flexion and −9 ms for elbow extension, but +6 ms, after release, for internal rotation of the shoulder (Serrien & Baeyens, 2018, Results). The elbow therefore peaks before the shoulder. That review rests on three research groups, and its prediction intervals are wide.

For boxing the evidence is thinner. Stanley et al. (2018) measured the straights, hooks and uppercuts of amateur boxers in three dimensions; their abstract reports a lead-hook hand speed of 11.95 ± 1.84 m/s. It is sometimes reported that they found the elbow peaking before the shoulder in hooks and uppercuts; the full text could not be opened, so that claim is recorded here as unverified. It would be consistent with the handball data above. Karate offers a warning: Roberts et al. (2013, Results) found that experts in a punch of a few centimetres were distinguished by closer *synchrony* of shoulder and wrist peak speeds, not by greater separation, and that a shorter interval went with greater impact force. A very short punch and a throw are not the same task, and the best delay for one need not be the best for the other.

Wearable sensors have begun to use the order as a mark of skill. A system tested on 17 people and 4,713 punches told experienced boxers from novices with an area under the curve of 0.84 for people it had not seen (Khan et al., 2026, abstract). Its authors say plainly that every punch inherited its thrower's experience label, so that the system classifies experience, not the quality of a punch (abstract), and that lags between joints of tens of milliseconds sat inside a single analysis window until the signals were resampled (Section 2).

### 2.4 Trunk, elbow, knee and feet

Wan and Liu (2026, Results) measured the trunk in elite boxers: a turning range of 42.7 degrees in the lead straight and 73.0 degrees in the rear, with peak trunk speeds of 220 ± 35 and 270 ± 71 degrees per second.

At impact in a hook the elbow is nearer to a right angle than to a straight line, but not at one. Bingül et al. (2018, Table 1) report 98 degrees in orthodox boxers, 103 in southpaws and 101 in tall boxers. Dinu and Louis (2020, Table 1) report 117 ± 23 degrees in elite boxers with the rear hand. The second study's spread is the more informative number: boxers preparing for the Olympic Games differ from one another by more than 20 degrees. Bingül et al. also report hand speeds near 1.6 m/s, a fifth of what every other study finds, which counts against the study's timing if not its angles.

Which foot carries the weight in a hook is disputed. Haislet (1940, pp. 41–46), whose manual shaped American collegiate boxing, teaches the lead hook with the weight passing back over a straight rear leg. Stewart et al. (2025, Results) measured the opposite: a drive of 1,041 N from the rear foot, then, at impact, 454 N under the front foot and 97 N under the rear. In the rear hook the pattern was the same (1,104 N of drive; 432 and 83 N at impact). Dinu and Louis (2020, Table 1) estimated 59 ± 26% of the weight on the front foot at impact in elite boxers, a share they did not find to differ reliably from the rear foot's in the hook (Results). The most economical reading is that measured hooks end on the front foot and that the older instruction describes a different, defensible hook with a different follow-up.

Sha and Chiu (2026, abstract) found that professional boxers put more pressure on the forefoot than amateurs, and that forefoot pressure went with punch acceleration (correlations of 0.62 to 0.71).

No study was found that reports, in degrees, how far either foot turns in a hook.

### 2.5 Defence

Punches have been measured far more often than defences. Wang and Korobeynikov (2026, abstract) recorded slips, ducks and sidesteps by 28 boxers. International boxers moved their centre of mass farther and faster than national ones (12.3% and 18.6%) and more repeatably. The combination is worth noting: the better group was both faster and more consistent, so consistency was not bought with caution.

Dunn et al. (2017, Results) coded behaviour in elite amateur bouts and found that the winners' guard was down for longer than the losers' in every round (28.8 against 20.0 seconds in the first; Table 3). The authors conclude that dropped guards did not affect the result (abstract). Either reading counts against the use of a high guard as a plain measure of quality. A dropped guard may be a mistake, or a sign that a boxer controls the distance so well that a high guard is not needed. The two look the same from outside.

### 2.6 Reaction

A simple reaction, pressing a key on seeing a flash, takes about 231 ms, or 213 ms after the delay of the equipment is removed, of which about 131 ms is the time to detect the signal (Woods et al., 2015, abstract). A boxer has to do more: tell one punch from another, choose an answer and move the head or a glove. Straights take about 170 to 190 ms from the start of the hand's movement to full extension (Section 4.3). A defence that begins with the punch is therefore usually late, and defence must rest on something earlier: distance, posture, and preparation that the opponent gives away. In film-occlusion tests boxers did better when shown more of the approach (Wu et al., 2025, Results). Feints exploit exactly this dependence (Pfister et al., 2023, abstract).

### 2.7 Judging and winning

Contests are decided by judges. Munda et al. (2026, abstract) estimated the reliability of one judge at 0.62 to 0.69 and of a panel of five at 0.89 to 0.92, across 94 bouts of the 2025 World Boxing Championships. One expert viewer is thus a noisy instrument, which matters for any claim that a boxer "obviously" had the best technique.

Studies of what winners do agree on accuracy, not on volume. In twelve women's world finals the winners threw slightly fewer punches (635 against 688) and landed a larger share, about 0.39 against 0.26 to 0.29 (Martusciello et al., 2025, abstract). Chen et al. (2026, Results) found related differences in 108 elite amateur bouts. A closed-loop system that profiles boxers from video and recommends tactics has been described and was used in preparation for the 2024 Olympic Games (Wang et al., 2026, abstract).

None of these studies measures single-punch mechanics. The bridge from a well-formed punch to a won round has been assumed far more often than it has been tested.

### 2.8 Can there be a model punch?

One study has built one. Khasanshin and Osipov (2021, Results and Conclusion) defined the quality of a punch as the product of its effective force and its speed, trained a small neural network on the linear and angular velocities of experienced boxers' fists, and used agreement with that network as a measure of technique in others. Agreement correlated with quality at 0.85. A month of training with a light signal tied to the model raised quality by 17.5% on average, against 8.6% in a comparison group.

The result shows that a model built for a stated purpose can be useful. It does not show that there is one ideal punch. The definition contains only force and speed, so the model is ideal for hitting hard and fast and is silent about being hit back. The data came from the fist and cannot say how the body produced the movement. And the correlation is partly built in, because the model was made from punches of the kind that score well.

### 2.9 Measuring movement without markers

The reference method for human movement is an optical system that follows markers on the skin. Software can now estimate joint positions from ordinary video, which would let boxers be measured where they train and compete. Its accuracy in sport has to be tested, and has been.

With several synchronized cameras the results in boxing are good but not perfect. Lahkar et al. (2022, Results) compared a markerless system with skin markers in three elite boxers: shoulder and wrist centres agreed within 2.5 cm, elbows less well, and joint angles differed by 6 to 12 degrees at the shoulder and up to 23 degrees at the elbow. With a single camera the results are worse. Duvelek et al. (2026, Results) tested estimators on kickboxing techniques and found acceptable agreement in 3 of 17 characteristics for one RTMPose model; the best model's median error in the duration of a phase was 43 ms, about one frame of their video. Tan et al. (2026, title and abstract) reached a similar verdict for badminton, stated in their title: limited accuracy, but usable for detecting consistent patterns. Zheng et al. (2025, abstract) found an RTMPose system feasible for single-player basketball tasks. A more favourable result comes from punches by mixed martial arts fighters, where flat and three-dimensional analysis agreed well on joint angles (intraclass correlations of 0.81 to 0.99), better at the shoulder than at the elbow (Skalski et al., 2025, abstract).

These studies mostly test angles, positions and the length of phases. They do not settle whether the *time* at which a segment turns fastest can be recovered without markers. The timings in this paper therefore come from marker-based motion capture.

### 2.10 Games

If each boxer picks an action to suit what the other is expected to do, the choice of punches is a game, and its solution is usually a mixture. Professional tennis servers (Walker & Wooders, 2001) and football penalty takers (Palacios-Huerta, 2003) win at nearly equal rates with each of the options they mix, as the theory predicts, though the tennis players switched sides too often to be random. Akin et al. (2021) studied incentives and strategic behaviour among professional boxers. No published test was found of whether boxers mix their *punches* as the theory requires. Such a test needs punch-by-punch records with outcomes, and would be a good use of the coded data behind the studies in Section 2.7.

### 2.11 What is missing

Three gaps shape the rest of the paper. The order of segments has been measured in few boxers and mostly in small laboratories. The benefit of that order, as opposed to its existence, has hardly been estimated for punches. And the qualities of good technique are usually studied one at a time, so that what one costs another is seldom stated.

## Chapter 3 — The Mathematics of Good Boxing

This chapter turns the vocabulary of technique into quantities. Each section defines a quality, gives its simplest useful mathematics, and says what a high value costs. The numerical examples come from small models whose parameters are stated. They show the shape of a relation and the size of an effect; they are not fitted to any boxer.

### 3.1 What "perfect" could mean

Let a technique $x$ be everything a boxer chooses about one action: posture, path, timing, force and target. Let $f_1(x), \dots, f_n(x)$ be the qualities, written so that more is better. Three meanings of "perfect" are available.

1. **Dominant.** $x^*$ is at least as good as every other technique on every quality. If one existed the search would be over. The rest of the chapter gives reasons why it does not.
2. **Efficient**, in Pareto's sense. No other technique is better on one quality without being worse on another. There are usually many efficient techniques.
3. **Optimal under weights.** $x^*$ maximizes $\sum_i w_i f_i(x)$ for stated $w_i$. Each choice of weights can give a different answer.

A fourth meaning comes from the opponent. If the value of $x$ depends on what the other boxer does, the object to be judged is not a technique but a *distribution* over techniques (Section 3.9).

The first meaning is what "perfect boxing" suggests. The second is what the mechanics allow. The third is what any ranking uses, whether it says so or not.

### 3.2 Momentum, energy and effective mass

A fist of effective mass $m_e$ at speed $v$ carries momentum $p = m_e v$ and energy $E = \tfrac12 m_e v^2$. If it meets a head of mass $m_h$ that is free to move, and the two do not rebound, the head leaves with

$$
\Delta v_h = \frac{m_e}{m_e + m_h}\, v .
$$

**Table 3.1.** A fist against a free head of 4.5 kg, without rebound.

| Effective mass (kg) | Fist speed (m/s) | Momentum (N·s) | Energy (J) | Change of head speed (m/s) |
|---|---|---|---|---|
| 2 | 7 | 14 | 49 | 2.2 |
| 2 | 9 | 18 | 81 | 2.8 |
| 3 | 7 | 21 | 74 | 2.8 |
| 3 | 9 | 27 | 122 | 3.6 |
| 4 | 7 | 28 | 98 | 3.3 |
| 5 | 7 | 35 | 123 | 3.7 |

Speed and mass are not interchangeable. The head's change of speed is proportional to $v$ but has diminishing returns in $m_e$: at 7 m/s, going from 2 to 3 kg adds 0.6 m/s, and going from 4 to 5 kg adds 0.4. In the table 2 kg at 9 m/s and 3 kg at 7 m/s move the head equally. Energy rises with the square of speed, and energy is what the boxer's muscles have to supply. A slower, better-supported punch therefore moves the head as much as a quicker, looser one at a somewhat lower energy cost (74 against 81 J), but arrives later.

**What it costs.** Speed needs distance in which to accelerate, and distance needs time. Effective mass needs the arm and trunk braced behind the fist at contact, which commits them.

The section describes the mechanics of a contact and has an uncomfortable reading: the change of head velocity is also the mechanism of brain injury. Nothing in this paper treats harm as a good. Under amateur scoring a clean punch counts whether or not it hurts, and the argument of this paper does not depend on harm.

### 3.3 Order and timing: why the hips go first

Two arguments about the order of the segments are often confused, and they give opposite advice.

**Adding speeds.** Suppose the fist's speed is the sum of contributions from hips, chest and arm, each rising and falling in its own time:

$$
v(t) = \sum_i a_i\, g\!\left(\frac{t - t_i}{\sigma_i}\right).
$$

If the contributions are independent, the sum is largest when all the peaks coincide. Any spread in the $t_i$ is a loss. With bell-shaped contributions of 10% (hips), 20% (chest) and 70% (arm), each with a standard deviation of 70 ms, hips 90 ms early and chest 50 ms early cost 8% of the fist's peak speed. By this argument, the order seen in nearly every fast arm movement is a mistake.

**Pushing in turn.** The contributions are not independent. A muscle is weaker the faster it shortens, and an arm that pushes the fist forward pushes the body back. Let a body of mass $M$ be driven by the legs with force $F_L(1 - V/V_L)$ over a distance $d$, and an arm of mass $m$ be driven off the body by $F_A(1 - u/V_A)$ over a stroke $s$, where $V$ is the body's speed and $u$ the arm's speed relative to it. The arm starts a time $\tau$ after the legs. The fist's speed is $V + u$ at the end of the stroke. This is Alexander's (1991) question, in a straight line.

![Two panels. Left: fist speed against the delay of the arm for three lengths of leg drive; each curve rises, peaks at 20, 70 and 120 ms, and then falls slightly to a plateau. Right: time from first movement rises steadily with the delay from 130 ms to 420 ms.](../figures/fig-02-two-stage-model.svg)

*Figure 3.1.* A two-stage model of a straight punch. $M$ = 45 kg, $m$ = 3.5 kg, $F_L$ = 900 N, $F_A$ = 350 N, $V_L$ = 2.2 m/s, $V_A$ = 9 m/s, $s$ = 0.5 m.

Now a delay helps. With 10 cm of leg drive the best delay is 70 ms; with 5 cm it is 20 ms and with 20 cm it is 120 ms (Figure 3.1). When the forces of legs and arm are each varied by 30% either way, the best delay for 10 cm stays between 50 and 80 ms. The measured medians of Chapter 4, 50 ms for the chest and 88 to 100 ms for the hips, fall in this range.

Three features of the result matter more than the agreement.

- **The gain is small.** The best delay beats no delay by 0.7%, 3.6% and 8.0% for the three lengths of drive. In the same model, the leg drive itself, 10 cm against none, is worth 16%.
- **Too early costs speed; too late costs time.** Past the optimum the speed falls by about half a percent and then stays level, because in the model the body coasts. What rises without limit is the time from first movement to contact: about 1 ms for every ms of delay.
- **The best delay depends on the drive.** A short jab with little push should have hips and hand almost together. A long rear straight should have them well apart. A single "correct" delay for all punches is not to be expected.

This suggests a reading of the synchrony found in short karate punches (Section 2.3): over a few centimetres the best delay is close to nothing. It is a hypothesis; the model was not tested on those data.

### 3.4 Balance

A standing body stays up without a step if its centre of mass stays over its base of support, the area under and between the feet. A moving body needs more. Treating it as an inverted pendulum of length $l$, Hof et al. (2005, abstract) showed that the point which must stay inside the base is

$$
X = x + \dot x \sqrt{l/g} ,
$$

the *extrapolated* centre of mass. With $l$ near 1 m, each 1 m/s of forward speed moves the critical point 0.32 m ahead of the centre of mass. The margin of stability $b$ is the distance from $X$ to the edge of the base; negative values demand a step, a clinch or a fall.

A lunge at 1 m/s from a stance 0.6 m long, with the mass central, uses up the whole half-stance of 0.3 m. Lunging punches are thrown from a base that has to be rebuilt.

**What it costs.** Balance is easiest to keep by not moving. A wide stance raises $b$ and slows the next step. A boxer whose mass never leaves the middle of the base has bought stability with reach, and is reachable in turn.

### 3.5 Exposure and guard

Let $h(t)$ be the distance from the guarding hand to the chin while the other hand punches. The simplest measure of cover is its mean,

$$
C = \frac{\int_0^T h(t)\,dt}{T} ,
$$

in units of body size. Smaller is better, all else equal. A fuller measure would integrate over the lines along which a counter could arrive. With $\Omega$ the set of directions from the opponent's shoulders to the chin and jaw, and $B(t)$ those blocked by gloves, forearms, shoulder or head position, exposure is

$$
X_e = \frac{\int_0^T \mu(\Omega \setminus B(t))\,dt}{T} ,
$$

with $\mu$ weighting directions by how likely they are to be used. Two boxers with the same $C$ can have different $X_e$: one with a hand by the cheek, one with the chin behind a raised lead shoulder.

$C$ can be measured from one body; $X_e$ in general cannot, because $\mu$ belongs to the opponent. This is the first case in which the quality of interest and the measurable quantity are different things. The evidence of Section 2.5, that winners kept a lower guard for longer, is a reminder that they are.

### 3.6 Recovery

After full extension the arm must return before it can guard or strike. If the punch goes out in $T_o$ and comes back in $T_r$, then the arm is away for $T_o + T_r$, and the ratio $\rho = T_r / T_o$ says how the boxer spends that time. Being a ratio, it allows short and long punches to be compared.

A low $\rho$ is good for defence. It is not free. A hand pulled back early in the punch reduces the push behind the contact, and a combination may leave the first hand out as a measure, a screen or a frame. A boxer with a slow return is therefore not always careless.

### 3.7 Seen against thrown

The opponent sees the punch start, decides, and moves. If detection and decision take $R$ and the evasive movement takes $S$, the defence succeeds when $R + S < T$, where $T$ is the time from the first visible sign to contact. With $R + S$ normally distributed with mean $\mu$ and standard deviation $\sigma$, the chance of success is $\Phi((T - \mu)/\sigma)$.

**Table 3.2.** Chance that a defence started by the punch itself is in time. Reaction 213 ms (Woods et al., 2015), standard deviation of the total 45 ms (assumed).

| Time from first sign to contact (ms) | Defence of 100 ms | Defence of 150 ms | Defence of 200 ms |
|---|---|---|---|
| 170 | <1% | <1% | <1% |
| 250 | 8% | 1% | <1% |
| 300 | 39% | 8% | 1% |
| 350 | 80% | 39% | 8% |
| 400 | 97% | 80% | 39% |
| 450 | >99% | 97% | 80% |

The reaction used is for the simplest possible task, so the table flatters the defender. The column to read is the steepness: between 250 and 400 ms the outcome turns over completely, at about 25 percentage points for each 30 ms near the middle. This gives the price of the delay in Section 3.3. A boxer who moves the hips 100 ms before the hand gains a few percent of speed. If the hips are visible, the opponent is given 100 ms, worth more than half the range of the table.

The conclusion is conditional and is stated as one: *if* an opponent can read the hips, a faster punch with a long lead is a worse punch. Whether opponents read the hips, the shoulder or the glove is an empirical matter that this paper does not settle.

### 3.8 Distance and angle

At distance $D$, a punch of mean speed $\bar v$ arrives after $D/\bar v$. Moving 0.2 m farther away adds roughly 30 to 40 ms at 5 to 7 m/s, which by Table 3.2 can be worth 25 points of defensive success. Distance is the cheapest defence there is.

It is symmetrical between equals: if I can reach you, you can reach me. Two things break the symmetry. Longer arms do so permanently. Angle does so briefly. If one boxer stands off the other's centre line by an angle $\theta$, the opponent's rear hand has to cross an extra distance of about $w \sin\theta$ for shoulders of width $w$, and the opponent's feet have to turn before the whole reach is available, while the first boxer's own line stays square. For $w$ = 0.4 m and $\theta$ = 30 degrees that is 0.2 m, again 30 to 40 ms. This is the arithmetic of footwork. It also explains why footwork is hard to measure: the value of a step lies in the relation between two bodies and needs both, in three dimensions.

### 3.9 The choice of punches as a game

A punch that is always thrown is always expected. Let the attacker choose a row and the defender a column of a matrix $A$, whose entry $a_{ij}$ is the average worth to the attacker of punch $i$ against defence $j$. The attacker's best guarantee is the value of the game,

$$
v = \max_{p}\,\min_{q}\; p^{\top} A\, q ,
$$

over probability vectors $p$ and $q$.

**Table 3.3.** An illustrative game. The entries are invented to show the method and are not estimates.

|  | High guard | Slip outside | Step back | Low guard |
|---|---|---|---|---|
| Lead straight | 0.30 | 0.10 | 0.25 | 0.50 |
| Rear straight | 0.35 | 0.05 | 0.30 | 0.90 |
| Lead hook | 0.55 | 0.80 | −0.10 | 0.70 |
| Body | 0.60 | 0.30 | 0.10 | 0.15 |

The solution throws the rear straight 78% of the time and the lead hook 22%, with a value of 0.21. The best single punch guarantees only 0.10. Mixing doubles the guarantee, and it does so with a punch, the hook, that loses to a step back.

Now improve one punch. Make every outcome of the rear straight 30% better. The value rises to 0.26, as it should. But the attacker's share of rear straights *falls*, from 78% to 74%, because the defender now guards against it more. A boxer with an excellent rear hand may be seen throwing it less often. Counting punches therefore does not reveal which is best, and "should have thrown the right more" is not a conclusion that the frequency of the right can support.

Mixing is not an accident of the numbers chosen. When the entries were disturbed at random 4,000 times (standard deviation 0.15), the best strategy was a mixture in 95% of the games. In such games, what can be tested is not frequency but equality: a boxer who mixes optimally should gain about as much from each punch in the mixture, the test applied in tennis and football (Section 2.10).

The game also bears on the meaning of technique. A slightly less efficient jab that looks exactly like the start of three other punches can be worth more than a perfect jab that looks like nothing else. The value of a motion includes what it hides.

### 3.10 Energy

If a punch needs $E$ joules at the body and muscle works at an efficiency $\eta$ of about a quarter, its metabolic cost is $E/\eta$. In Chapter 4 the kinetic energy of the whole body at the fist's peak speed is about 0.67 J per kilogram, or 50 J for 75 kg, so on the order of 200 J of fuel for each punch. Fifty such punches in a three-minute round cost 10 kJ, or 56 W averaged over the round, on top of the larger cost of moving and of holding the arms up. The figure is an order of magnitude and leaves out the work of stopping the arm and bringing it back.

The energy that reaches the target depends on effective mass and speed; the energy spent depends on everything that moved. An economical technique moves only what has to move. That pulls against Section 3.3, where moving the trunk is what makes the fist fast.

### 3.11 Where the qualities conflict

**Table 3.4.** The main conflicts.

| Improving this | By doing this | Harms |
|---|---|---|
| Fist speed | Longer leg drive, longer path | Visibility, balance, recovery |
| Effective mass | Bracing arm and trunk at contact | Recovery, next punch |
| Segment timing | Hips well ahead of the fist | Visibility, if hips can be read |
| Balance | Mass kept central, wide stance | Reach, speed of movement |
| Cover | Other hand fixed at the chin | Trunk turn, balancing arm, feints |
| Recovery | Early withdrawal of the hand | Momentum at contact |
| Distance | Standing farther away | Own reach |
| Unpredictability | Mixing in lesser punches | Average quality of each punch |

One conflict can be worked through. Take the two-stage model, give each length of leg drive its best delay, and compute the fist's speed, the time to contact, the extrapolated centre of mass and the time to bring the body back (assuming a return acceleration of 6 m/s² and 0.25 s for the arm).

**Table 3.5.** One commitment parameter, four consequences.

| Leg drive (cm) | Fist speed (m/s) | Time to contact (ms) | Extrapolated travel of mass (m) | Time to recover (ms) |
|---|---|---|---|---|
| 0 | 6.7 | 122 | 0.00 | 250 |
| 5 | 7.5 | 147 | 0.33 | 612 |
| 10 | 7.8 | 185 | 0.48 | 717 |
| 20 | 8.1 | 243 | 0.68 | 855 |
| 35 | 8.4 | 302 | 0.89 | 978 |

The first 5 cm buy 0.8 m/s. The last 15 cm buy 0.25 m/s. Everything else gets steadily worse. All five rows are efficient: none is beaten by another on all counts. When speed, balance and time were each scaled from 0 to 1 and weighted at random 10,000 times, the best drive was none at all in 65% of draws, the maximum in 11%, and something between in 24%. A punch with nothing behind it was "perfect" for two thirds of the possible opinions about what matters.

The lesson is not that boxers should not use their legs. It is that a composite score reports its weights, and that a paper which gives only the score has kept back the important part.

### 3.12 Conclusions for measurement

Mechanics predicts that good boxing will look like a set of compromises that change with distance, purpose and opponent. A dominant technique is not to be expected. A scoring rule should therefore (a) state its weights, (b) show what happens when they change, (c) prefer qualities whose meaning does not depend on intentions an observer cannot see, and (d) refuse to name a best technique when the name depends on the weights. The next chapter turns from what the models predict to what two people did.

## Chapter 4 — Punches in Motion Capture

### 4.1 Data

The Carnegie Mellon University motion-capture collection contains five recordings labelled as boxing, two by one person (subject 13) and three by another (subject 14). They were made with an optical system at 120 frames a second and are used here in a public conversion that gives the position and rotation of each joint. The accompanying notes state no restriction on use.

Three limits come with the data. Nothing is known of the subjects' experience; they may be boxers or people asked to box. They struck at air, so there is no contact, no target and no opponent. And two people are two people, however many punches they throw. Confidence intervals below resample stretches of recording and punches within them, which protects against over-counting neighbouring punches but cannot make two subjects into a sample of boxers.

### 4.2 Method

Positions were reconstructed from the joint rotations, converted to metres and smoothed with a 12 Hz low-pass filter that does not shift events in time. A punch is a peak of the fist's speed relative to the hips during which the arm lengthens. For each punch the times of peak speed were found for:

- the **hips**, as the turning speed of the line between the hip joints about the vertical;
- the **chest**, as the turning speed of the line between the shoulder joints;
- the **shoulder joint**, as the angular speed of the upper arm relative to the chest;
- the **elbow**, as the speed of its extension.

Each was searched for within 300 ms before to 67 ms after the fist's peak. Whole-body quantities use standard segment masses (Winter, 2009, as commonly tabulated): upper arm 2.8% of body mass, forearm and hand 2.2%, head and trunk 57.8%.

The analysis was written twice. A first script was audited line by line. A second was then written independently, with its own punch detector, sharing only the code that reads the files. The first found 148 punches and the second 129. The audit found no error in the first script's timings. It found one weakness: about 19% of the speed peaks it accepted belonged to the hand's return and not to a punch.

**Table 4.1.** The two analyses compared: median time before the fist's peak speed, straights.

|  | First script | Second script | 95% interval, second script |
|---|---|---|---|
| Hips, lead straight | 83 ms | 88 ms | 67 to 125 |
| Hips, rear straight | 100 ms | 100 ms | 67 to 112 |
| Chest, lead straight | 50 to 58 ms | 50 ms | 42 to 75 |
| Chest, rear straight | 50 to 58 ms | 50 ms | 29 to 58 |

At 120 frames a second one frame is 8.3 ms, so the two agree to within a frame.

### 4.3 Results

**Table 4.2.** Straights in motion capture: median and middle half.

|  | Lead straight (n = 60) | Rear straight (n = 59) |
|---|---|---|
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

*Figure 4.1.* When each part reached its own greatest speed, against the fist's greatest speed at 0. Each dot is one punch; bars show the middle half and large dots the median. Dots at +67 ms lie at the edge of the search window and mean "no earlier peak found".

#### 4.3.1 The order

Hips before chest before arm is the usual order and far from a universal one. The hips peaked before the chest in 83% of lead and 88% of rear straights, and the chest before the shoulder joint in 93% of lead straights. The complete order, hips, chest, shoulder, elbow, held in 42% of lead and 64% of rear straights. In the lead straight the shoulder joint peaked before the elbow in only 38%: at that joint the sequence ends in something close to a tie.

The fist's own peak comes *before* the elbow's. This is geometry and not a failure of coordination. As the arm nears straight, a given rate of elbow extension moves the fist less and less, so the fist can slow while the elbow still speeds up.

#### 4.3.2 Does the timing pay?

If the order matters for speed, then among punches by the same hand in the same recording, those with a better-separated order should be faster. Table 4.3 gives rank correlations after ranking within each recording and hand, so that people and sessions are not compared with one another.

**Table 4.3.** What goes with a faster fist, 119 straights.

| Against the fist's peak speed | Correlation | 95% interval |
|---|---|---|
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

#### 4.3.3 Do the qualities conflict here?

Chapter 3 predicted trade-offs of speed against balance, recovery and guard. Within these recordings the correlations of speed with all three are near zero (Table 4.3), with intervals that exclude strong relations. The predicted conflicts did not appear.

There are two readings. The subjects may have varied little in commitment, so that the trade-off existed and was not visited; the model's range of leg drive, 0 to 35 cm, is far wider than anything seen in shadow-boxing. Or the conflicts may be weaker in people than in the model. The data cannot decide. The prediction is recorded as unconfirmed.

#### 4.3.4 Balance and energy

At full extension the centre of mass was over the edge of the base of support, within a centimetre or two on either side, in the typical punch of either hand. The straights ended at the limit of static balance. The weight on the front foot, judged from the position of the centre of mass, was 59% in the lead straight and 65% in the rear, against 61 ± 25% reported for the rear straight in elite boxers (Dinu & Louis, 2020, Table 1).

The arm's forward momentum at the peak, divided by the fist's speed, corresponds to 3.3% of body mass for the lead hand and 3.5% for the rear: 2.5 and 2.6 kg for a person of 75 kg. Measured effective masses are 2.6 to 2.9 kg (Section 2.2). The agreement supports the account of a straight as the momentum of an arm. It is not independent evidence about these two people, because the arm's mass was taken from a table.

### 4.4 Hooks and uppercuts

Only one hook, with the lead hand, passed the test of a bent elbow and a fist moving across the line to the target. It deserves description only because published degrees for a hook's trunk and feet were not found at all. The elbow was at 55 degrees when loaded and 131 at the end; at the end it lay 2 to 3 cm below the shoulder and 11 to 12 cm below the fist, so that the forearm rose by 35 degrees. The chest turned 88 to 94 degrees and the hips 62 to 65. The hips peaked 142 ms and the chest 117 ms before the fist. The lead foot turned by 1 degree. This boxer did not pivot, contrary to what coaches teach.

Published angles at impact are nearer a right angle: 98 to 103 degrees (Bingül et al., 2018, Table 1) and 117 ± 23 degrees (Dinu & Louis, 2020, Table 1). A single specimen at 131 is within the second range and says nothing about which is better.

Four rear uppercuts turned the chest 86 degrees, the hips 64 and the rear foot 42, all larger than in the straights.

Haislet's instruction for the lead hook (1940, pp. 41–46) describes the same order in words: the hip and shoulder turn while the hand stays, and the arm follows only when the turn has used up the shoulder's range. The one hook captured, with its longer leads of 142 and 117 ms, fits that instruction. So would many other movements.

### 4.5 Comparison with the literature

**Speed.** These fists moved at 5 to 6 m/s against 6.3 to 9 m/s in Table 2.1. Trunk ranges are close to those of elite boxers (45 against 42.7 degrees for the lead straight, 67 against 73.0 for the rear; Wan & Liu, 2026, Results) but peak turning speeds of the chest are higher here, 293 and 415 against 220 and 270 degrees per second. The likeliest cause is a difference of definition: the line between the shoulder joints moves with the shoulder blades as well as the trunk. The number should not be read as evidence of superior rotation.

**Duration.** Wan and Liu's 442 and 667 ms cover a longer phase than the 167 and 192 ms here, which begin with the fist. The figures cannot be compared.

**Order.** The hips' lead of 88 to 100 ms is close to the 109 ms between pelvis and elbow peaks that follows from the handball review (−118 and −9 ms; Serrien & Baeyens, 2018, Results), a coincidence between different movements timed against different events. The late shoulder peak agrees with the same review and with the unverified report about hooks and uppercuts. Among the nine captured uppercuts there are too few to test it.

### 4.6 Summary

Hips lead by about a tenth of a second and the chest by half that. The order is common, not universal. Trunk speed, not trunk timing, went with fist speed. The timings are robust to a rewritten analysis. They describe two people of unknown skill hitting nothing, and are an example, not a standard.

## Chapter 5 — Discussion

### 5.1 What can be said about perfect boxing

The mathematics gives a definite answer to an indefinite question. Perfect boxing, in the sense of a technique that is best on every quality at once, does not exist in the models of Chapter 3, and the reasons are not special to the models. A longer drive makes a faster fist and a longer warning. A hand that stays at the chin cannot help the trunk turn. A better right hand should be thrown less often against an opponent who knows about it. What exists is a frontier of efficient compromises, and a boxer's style is a place on it.

Two popular ideas about technique come out weaker than their reputation.

The first is **the kinetic chain as the secret of power**. The chain is real: the hips led the chest and the chest led the fist in most captured punches, by intervals a simple model also gives. But in the model, the right delay is worth 1 to 8% of the fist's speed, and in the data the size of the delay did not go with speed at all. What went with speed was how fast the trunk turned. Teaching "hips first" may still be useful, because a person who tries to start with the hips may turn them harder. That would make the order a good instruction and a poor explanation. It is a hypothesis that a training study could test.

The second is **the high guard as a mark of quality**. It is easy to see and easy to measure, and winners of elite amateur bouts did not show more of it (Dunn et al., 2017, Table 3). The most measurable quality is not always the most important one.

### 5.2 Can anyone be called the most correct?

Not on the present evidence, and the obstacles would remain even with perfect measurements of every punch a boxer threw.

**Weights.** Measurements of several qualities have to be combined, and Section 3.11 showed how far a verdict can turn on the weights. In that example the "best" amount of leg drive was none at all for two thirds of the possible weightings and the greatest possible for a tenth of them.

**Purpose.** A slow return may be laziness or a hand left out as a screen. A low guard may be fatigue or bait. The movement alone does not say which.

**The opponent.** The right mixture of punches depends on who is in front of the boxer (Section 3.9). A technique that is correct against one opponent is predictable against another.

Reputation gives no way round these obstacles. It is built on results, opponents, courage and style, and expert opinion is an average of noisy judgements: one official's scoring of one round has a reliability near 0.6 to 0.7 (Munda et al., 2026, abstract). A poll of experts might name a consensus. It would not measure what this paper set out to define.

What can be said of a technique is narrower and still useful: whether it is efficient, and, if it is not, which quality could be improved without cost to the others.

### 5.3 What would settle more

1. **People.** At least 20 boxers of different standard, measured with markers or with several synchronized cameras at 100 frames a second or faster. In three elite boxers a system of the second kind located shoulders and wrists within 2.5 cm (Lahkar et al., 2022, Results).
2. **Contact.** A target that records force, so that effective mass is measured and not taken from a table.
3. **Outcomes.** Each punch thrown at an opponent coded for whether it landed and what came back. The qualities of Chapter 3 could then be weighted by what they are worth instead of by opinion.
4. **Training.** An experiment that teaches one group to turn earlier and another to turn faster would test the reading of Section 5.1 directly.
5. **Equality of returns.** Punch-by-punch records would allow the first direct test of whether boxers mix their punches as the game requires.

The third item matters most. With outcomes, "correct" can mean "leads to landing without being hit", and the weights become estimates with errors.

### 5.4 Limitations

**The motion capture is small.** Two people of unknown skill, no target, no opponent, one hook. The confidence intervals describe their punches, not boxers.

**Speed is not success.** The measurements relate technique to the speed of the fist. A fast punch that misses is worth nothing, and accuracy, meaning the share of punches that land cleanly, is the best-supported difference between winners and losers (Section 2.7). Nothing here measures it.

**The definition of a punch favours long ones.** Short hooks and uppercuts are likely to be missed, which is one reason why so few appear.

**The models are simple.** The two-stage model is a straight line with two forces. It leaves out rotation, elastic tissue and the stiffening of the arm. Its use is to show sizes and directions.

**The literature was read at three depths.** Sixteen sources were read in abstract only (Appendix B). The study most relevant to hooks in three dimensions was among them.

### 5.5 Practical use

Three conclusions are well enough supported to be used by coaches or by builders of measuring tools.

- For straights at full effort, a hips-chest-fist order with the hips about 90 to 100 ms and the chest about 50 ms before the fist is a fair example of ordinary practice. A short punch should be tighter.
- If a punch lacks speed, look first at how fast the trunk turns, then at the timing.
- Report the qualities of a technique separately. If they must be combined into one score, state the weights and show what happens when they change.

## Chapter 6 — Conclusion

The paper asked what perfect boxing could mean, what its qualities look like in real punches, and which of them goes with speed.

**What it means.** Nine qualities can be given a mathematical form. They compete, so that no technique is best at everything, and the right mixture of punches depends on the opponent. Perfection in boxing is a frontier and not a point.

**What the punches showed.** In motion capture of 129 punches the hips reached their greatest turning speed 88 to 100 ms before the fist and the chest 50 ms before, a result that two separately written analyses agree on. The order was common and not universal. A two-stage model gives delays of the same size and says that they are worth a few percent of the fist's speed.

**What goes with speed.** The speed of the trunk's turn went with the speed of the fist. Its timing did not. The conflicts between speed and balance, recovery and guard that the models predict did not appear in these recordings, and remain predictions.

These results describe two people striking at air. To go further takes more boxers, a target that measures force, and a record of what each punch achieved. Until then, a claim that someone boxed perfectly is a statement of admiration. It may be right. It has not been measured.

## References

Adamec, J., Hofer, P., Pittner, S., Monticelli, F., Graw, M., & Schöpfer, J. (2021). Biomechanical assessment of various punching techniques. *International Journal of Legal Medicine, 135*(3), 853–859. https://doi.org/10.1007/s00414-020-02440-8

Akin, Z., Issabayev, M., & Rizvanoghlu, I. (2021). *Incentives and strategic behavior of professional boxers* (MPRA Paper No. 110595). Munich Personal RePEc Archive. https://mpra.ub.uni-muenchen.de/110595/

Alexander, R. M. (1991). Optimum timing of muscle activation for simple models of throwing. *Journal of Theoretical Biology, 150*(3), 349–372. https://doi.org/10.1016/S0022-5193(05)80434-5

Atha, J., Yeadon, M. R., Sandover, J., & Parsons, K. C. (1985). The damaging punch. *BMJ, 291*(6511), 1756–1757. https://doi.org/10.1136/bmj.291.6511.1756

Bingül, B. M., Bulgan, C., Tore, O., Bal, E., & Aydin, M. (2018). The effects of biomechanical factors to teach different hook punch techniques in boxing and education strategies. *Journal of Education and Training Studies, 6*(3a), 8–12. https://doi.org/10.11114/jets.v6i3a.3153

Carnegie Mellon University Graphics Lab. (n.d.). *CMU graphics lab motion capture database* [Data set]. http://mocap.cs.cmu.edu/

Chen, X., Mohamed Shapie, M. N., & Chen, W. (2026). Technical-tactical indicators associated with winning in elite amateur boxing: A matched-pair analysis. *PLOS ONE, 21*(9), Article e0359509. https://doi.org/10.1371/journal.pone.0359509

Dinu, D., & Louis, J. (2020). Biomechanical analysis of the cross, hook, and uppercut in junior vs. elite boxers: Implications for training and talent identification. *Frontiers in Sports and Active Living, 2*, Article 598861. https://doi.org/10.3389/fspor.2020.598861

Dunn, E. C., Humberstone, C. E., Franchini, E., Iredale, K. F., & Blazevich, A. J. (2022). Relationships between punch impact force and upper- and lower-body muscular strength and power in highly trained amateur boxers. *Journal of Strength and Conditioning Research, 36*(4), 1019–1025. https://doi.org/10.1519/JSC.0000000000003585

Dunn, E. C., Humberstone, C. E., Iredale, K. F., Martin, D. T., & Blazevich, A. J. (2017). Human behaviours associated with dominance in elite amateur boxing bouts: A comparison of winners and losers under the Ten Point Must System. *PLOS ONE, 12*(12), Article e0188675. https://doi.org/10.1371/journal.pone.0188675

Duvelek, S., Hoelbling, D. P., Breiteneder, R., Mitter, B., Baranyi, R., & Grechenig, T. (2026). Validation of pose estimation models for automated kickboxing technique analysis using 2TRAX3. *Sensors, 26*(19), Article 5997. https://doi.org/10.3390/s26195997

Finlay, M. J., Page, R. M., Greig, M., & Bridge, C. A. (2023). Test-retest reliability and sensitivity of senior elite amateur boxers maximal punch force, as quantified by a vertically mounted force plate. *PLOS ONE, 18*(8), Article e0289791. https://doi.org/10.1371/journal.pone.0289791

Haislet, E. L. (1940). *Boxing*. The Ronald Press.

Herring, R. M., & Chapman, A. E. (1992). Effects of changes in segmental values and timing of both torque and torque reversal in simulated throws. *Journal of Biomechanics, 25*(10), 1173–1184. https://doi.org/10.1016/0021-9290(92)90073-A

Hof, A. L., Gazendam, M. G. J., & Sinke, W. E. (2005). The condition for dynamic stability. *Journal of Biomechanics, 38*(1), 1–8. https://doi.org/10.1016/j.jbiomech.2004.03.025

Khan, N., Wang, H. D., Bullard, E. F., Ghosh, R., Haan, R., Agrawal, A., Ma, M., & Sarkar, N. (2026). Skill Profiling with Attributable Reasoning (SPAR): A wearable analysis system for boxing. *Sensors, 26*(23), Article 7742. https://doi.org/10.3390/s26237742

Khasanshin, I., & Osipov, A. (2021). Using an artificial neural network to develop an optimal model of straight punch in boxing and training in punch techniques based on this model and real-time feedback. *PLOS ONE, 16*(11), Article e0259457. https://doi.org/10.1371/journal.pone.0259457

Lahkar, B. K., Muller, A., Dumas, R., Reveret, L., & Robert, T. (2022). Accuracy of a markerless motion capture system in estimating upper extremity kinematics during boxing. *Frontiers in Sports and Active Living, 4*, Article 939980. https://doi.org/10.3389/fspor.2022.939980

Lenetsky, S., Nates, R. J., Brughelli, M., & Harris, N. K. (2015). Is effective mass in combat sports punching above its weight? *Human Movement Science, 40*, 89–97. https://doi.org/10.1016/j.humov.2014.11.016

Liu, Y., Zhu, Z., Chen, X., Deng, C., Ma, X., & Zhao, B. (2022). Biomechanics of the lead straight punch of different level boxers. *Frontiers in Physiology, 13*, Article 1015154. https://doi.org/10.3389/fphys.2022.1015154

Marshall, R. N., & Elliott, B. C. (2000). Long-axis rotation: The missing link in proximal-to-distal segmental sequencing. *Journal of Sports Sciences, 18*(4), 247–254. https://doi.org/10.1080/026404100364983

Martusciello, F., Perazzetti, A., Kaçurri, A., Consolati, M., & Tessitore, A. (2025). Notational analysis of the final matches of the 2023 IBA Women’s World Boxing Championships. *Journal of Functional Morphology and Kinesiology, 10*(3), Article 350. https://doi.org/10.3390/jfmk10030350

Munda, G., Kuvačić, G., Besal, S., Karpljuk, D., Batista, M., Rydzik, Ł., & Šimenko, J. (2026). Consistency of judging under the World Boxing 10-Point Must Scoring System: Single-judge and five-judge aggregate reliability across the 60 kg, 75 kg, and 90+ kg categories at the 2025 World Boxing Championships. *Sports, 14*(9), Article 403. https://doi.org/10.3390/sports14090403

Palacios-Huerta, I. (2003). Professionals play minimax. *Review of Economic Studies, 70*(2), 395–415. https://doi.org/10.1111/1467-937X.00249

Pfister, D., Jackson, R. C., Güldenpenning, I., & Williams, A. M. (2023). Timing a fake punch: Inhibitory effects in a boxing-specific spatial attention task. *Human Movement Science, 89*, Article 103092. https://doi.org/10.1016/j.humov.2023.103092

Piorkowski, B. A., Lees, A., & Barton, G. J. (2011). Single maximal versus combination punch kinematics. *Sports Biomechanics, 10*(1), 1–11. https://doi.org/10.1080/14763141.2010.547590

Putnam, C. A. (1993). Sequential motions of body segments in striking and throwing skills: Descriptions and explanations. *Journal of Biomechanics, 26*(Suppl. 1), 125–135. https://doi.org/10.1016/0021-9290(93)90084-R

Roberts, R. E., Bain, P. G., Day, B. L., & Husain, M. (2013). Individual differences in expert motor coordination associated with white matter microstructure in the cerebellum. *Cerebral Cortex, 23*(10), 2282–2292. https://doi.org/10.1093/cercor/bhs219

Serrien, B., & Baeyens, J.-P. (2018). Systematic review and meta-analysis on proximal-to-distal sequencing in team handball: Prospects for talent detection? *Journal of Human Kinetics, 63*(1), 9–21. https://doi.org/10.2478/hukin-2018-0002

Sha, L., & Chiu, W. H. (2026). Wearable sensor-based analysis of punch acceleration and plantar pressure distribution in boxing. *Sensors, 26*(9), Article 2707. https://doi.org/10.3390/s26092707

Skalski, D., Prończuk, M., Stastny, P., Łosińska, K., Drozd, M., Toborek, M., Aschenbrenner, P., & Maszczyk, A. (2025). Evaluation of the impact of external conditions on arm positioning during punches in MMA fighters: A comparative analysis of 2D and 3D methods. *Sensors, 25*(11), Article 3270. https://doi.org/10.3390/s25113270

Smith, M. S., Dyson, R. J., Hale, T., & Janaway, L. (2000). Development of a boxing dynamometer and its punch force discrimination efficacy. *Journal of Sports Sciences, 18*(6), 445–450. https://doi.org/10.1080/02640410050074377

Stanley, E., Thomson, E., Smith, G., & Lamb, K. L. (2018). An analysis of the three-dimensional kinetics and kinematics of maximal effort punches among amateur boxers. *International Journal of Performance Analysis in Sport, 18*(5), 835–854. https://doi.org/10.1080/24748668.2018.1525651

Stewart, C., Cornett, R., Baker, J. S., Gu, Y., Dutheil, F., & Ugbolue, U. C. (2025). The role of lower limb kinetics in boxing punches and the impact of fatigue on biomechanical performance. *Bioengineering, 12*(12), Article 1355. https://doi.org/10.3390/bioengineering12121355

Tan, J. Q. J., Jadhav, C. D., Saravanan, S., Guignard, B., & Komar, J. (2026). Markerless pose estimation in badminton: Limited kinematic accuracy but opportunities for consistent pattern detection for in situ performance analysis. *PLOS ONE, 21*(12), Article e0362967. https://doi.org/10.1371/journal.pone.0362967

Walilko, T. J., Viano, D. C., & Bir, C. A. (2005). Biomechanics of the head for Olympic boxer punches to the face. *British Journal of Sports Medicine, 39*(10), 710–719. https://doi.org/10.1136/bjsm.2004.014126

Walker, M., & Wooders, J. (2001). Minimax play at Wimbledon. *American Economic Review, 91*(5), 1521–1538. https://doi.org/10.1257/aer.91.5.1521

Wan, J., & Liu, Y. (2026). Kinematic and kinetic differences between lead and rear straight punches in elite boxers: Bilateral asymmetry and training implications. *BMC Sports Science, Medicine and Rehabilitation, 18*(1), Article 292. https://doi.org/10.1186/s13102-026-01738-1

Wang, K., Zheng, K., Deng, R., Fan, Q., Zhang, M., Li, Z., Zhou, X., Han, B., Chen, L., Guo, C., & Wu, J. (2026). *BoxMind: Closed-loop AI strategy optimization for elite boxing validated in the 2024 Olympics* (arXiv:2601.11492). arXiv. https://arxiv.org/abs/2601.11492

Wang, X., & Korobeynikov, G. (2026). Assessing the biomechanical characteristics of defensive movements in elite boxers of different competitive levels. *BMC Sports Science, Medicine and Rehabilitation, 18*(1), Article 252. https://doi.org/10.1186/s13102-026-01693-x

Winter, D. A. (2009). *Biomechanics and motor control of human movement* (4th ed.). Wiley. https://doi.org/10.1002/9780470549148

Woods, D. L., Wyma, J. M., Yund, E. W., Herron, T. J., & Reed, B. (2015). Factors influencing the latency of simple reaction time. *Frontiers in Human Neuroscience, 9*, Article 131. https://doi.org/10.3389/fnhum.2015.00131

Wu, C.-H., Yang, Y., Xu, X., Wang, N., Li, Q., Geng, L., & Bao, S. J. (2025). Mental fatigue impairs temporal perceptual prediction: A study on boxing performance across skill levels. *Sports, 13*(5), Article 154. https://doi.org/10.3390/sports13050154

Zheng, W., Zhang, M., Dong, R., Qiu, M., & Wang, W. (2025). Feasibility and accuracy of an RTMPose-based markerless motion capture system for single-player tasks in 3x3 basketball. *Sensors, 25*(13), Article 4003. https://doi.org/10.3390/s25134003

## Appendix A — Data and Code Availability

The analysis code and the measurements are kept with the manuscript, in the folders `analysis` and `data`. The motion-capture recordings are not redistributed.

**Motion capture.** Carnegie Mellon University Graphics Lab motion capture database, subject 13, recordings 17 and 18, and subject 14, recordings 1, 2 and 3, in a public conversion to the BVH format whose notes state no restriction on use.

**Files.** `data/mocap_punches.csv` has one row for each captured punch, `data/mocap_summary.json` the medians and intervals of Chapter 4, `data/mocap_turns.json` the turns of trunk and feet, and `data/mocap_hooks.csv` the hook. `data/models.json` holds the output of the models of Chapter 3, with every parameter in `analysis/models.py`.

**Programs.** `analysis/mocap_study.py` is the second analysis of Section 4.2 and `analysis/original_mocap.py` the first; `analysis/audit_timing.py` is the audit. `analysis/figures.py` draws the figures.

**Reproduction.** The recordings must be fetched from their holder. All random draws use fixed seeds.

## Appendix B — Source Verification Ledger

This manuscript follows a strict rule: no source is cited as if it had been checked unless it was. This appendix records the level at which each work in the reference list was verified, so that a reader or examiner can see how much weight each citation bears. The research notes, with the passages checked and the claims each source supports, are kept with the manuscript.

**Levels.**

- **Full text read.** The work itself (or, where noted in brackets, the relevant chapters or sections) was opened and the cited content was checked against it. Books whose cited passages were located by searching the work's own text, with the rest unread, are listed separately in B.1.
- **Abstract or publisher page read.** The abstract, publisher landing page or official summary was read; the body was not. Claims attributed to these works are confined to what such pages establish.
- **Record located.** The bibliographic record was confirmed but the content was not read. Such works are cited only for central, widely documented claims and are flagged for a library check.

### B.1 Full text read (in whole or in the relevant parts)

Adamec et al. (2021); Akin et al. (2021) [abstract and introduction]; Bingül et al. (2018); Chen et al. (2026); Dinu & Louis (2020); Dunn et al. (2017); Duvelek et al. (2026); Finlay et al. (2023); Haislet (1940) [pp. 2–46, in a transcription]; Khan et al. (2026) [abstract, introduction and methods]; Khasanshin & Osipov (2021) [introduction, results and conclusion]; Lahkar et al. (2022); Liu et al. (2022); Martusciello et al. (2025); Munda et al. (2026); Palacios-Huerta (2003); Roberts et al. (2013); Serrien & Baeyens (2018); Skalski et al. (2025); Stewart et al. (2025); Tan et al. (2026); Walker & Wooders (2001); Wan & Liu (2026); Wang & Korobeynikov (2026); Wang et al. (2026) [abstract and introduction]; Wu et al. (2025) [abstract and results].

### B.2 Abstract or publisher page read

Alexander (1991); Atha et al. (1985); Dunn et al. (2022); Herring & Chapman (1992); Hof et al. (2005); Lenetsky et al. (2015); Marshall & Elliott (2000); Pfister et al. (2023); Piorkowski et al. (2011); Putnam (1993); Sha & Chiu (2026); Smith et al. (2000); Stanley et al. (2018); Walilko et al. (2005); Woods et al. (2015); Zheng et al. (2025).

The claims attributed to these works are confined to their abstracts. Stanley et al. (2018) bears most directly on this paper and should be the first to be read in full.

### B.3 Record located

**Cited directly at this level.** Carnegie Mellon University (n.d.) [the site did not respond; the data were used in a public conversion with its accompanying notes]; Winter (2009). Winter is cited only for the standard table of segment masses. The Carnegie Mellon site did not answer when tried; the recordings were used in a public conversion.

### B.4 Corrections made to the working draft

Numbered, cumulative and never renumbered; each item says what the draft claimed, what the source supports, and what the text now says.

1. **The world heavyweight's punch.** A draft gave its force only as "about 0.4 tonne"; Atha et al. (1985) give 4,096 N, 8.9 m/s and 0.49 m in 0.1 s, now in Table 2.1.
2. **Who produced an effective mass of 2.6 to 2.76 kg.** A draft called the volunteers of Adamec et al. (2021) people "of mixed training". The study included only people without fight training. The text now says so, which makes the agreement with Olympic boxers more interesting.
3. **Synchrony in karate.** A draft said only that experts were more synchronous. Roberts et al. (2013) also report that a shorter interval went with greater force. The stronger counter-evidence is now stated.
4. **Flat against three-dimensional angles.** A draft reported disagreement in Skalski et al. (2025). The abstract reports good agreement (0.81 to 0.99). Corrected.
5. **Dropped guards.** A draft inferred from Dunn et al. (2017) that winners dropped the guard more. Table 3 shows it, but the authors conclude that it did not influence the result. Both are now given.
6. **A study of defence.** A working note listed Wang and Korobeynikov (2026) as a study of punches. It is about slips, ducks and sidesteps and is used as such.
7. **Weight on the front foot in the hook.** The 59% of Dinu and Louis (2020) was not reliably different from the rear foot's share. The text now says so.
8. **The elbow before the shoulder.** A secondary report attributes this finding for hooks and uppercuts to Stanley et al. (2018). The full text could not be opened, and the claim is marked unverified in Section 2.3.

### B.5 Checks closed

- Every DOI in the reference list was looked up in the Crossref register and returned the title and authors given, except where the entry has no DOI.
- Every work in the reference list is cited in the text, and every work cited is in the list or in Section B.3.
- The motion-capture timings were computed by two separately written programs, which agree to within one frame (Table 4.1).
- The numbers in Chapters 3 and 4 were compared with the stored output of the analysis.
