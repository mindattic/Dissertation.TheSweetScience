# Chapter 2: What Has Been Measured

This chapter reviews what laboratories have measured about punching, what is known about the order of body segments in fast arm movements, how quickly people react, how contests are judged and won, and how well software recovers a body's position from video. The levels at which each source was read are in Appendix B.

## 2.1 How hard and how fast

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

## 2.2 Effective mass

The force and speed of a punch are joined by its effective mass: the mass that, moving at the fist's speed, would deliver the same momentum. An average forearm and hand weigh about 2.2% of body mass and an average whole arm about 5% (as used in Section 5.2), so for a boxer of 75 kg the whole arm is 3.7 kg and moves at many speeds at once. Measured effective masses of 2.6 to 2.9 kg (Adamec et al., 2021, Results; Walilko et al., 2005, abstract) come from untrained volunteers and Olympic boxers alike. They say that a clean straight carries roughly the momentum of the arm alone. The popular idea that a good punch puts the whole body behind the fist is, taken literally, wrong by an order of magnitude; the body's part is to set the arm in motion and to keep the wrist, elbow and shoulder from giving way.

Lenetsky et al. (2015, abstract) argue that effective mass deserves study as a skill of its own, since it depends on how the body stiffens at impact. Dunn et al. (2022, abstract) related punch force in highly trained amateurs to strength and power of the legs as well as of the arms.

## 2.3 The order of the segments

Throwing, striking and kicking share a pattern: large, near segments reach their greatest speed first and small, far ones last. Putnam (1993, abstract) reviewed the pattern, commonly called proximal-to-distal sequencing, and explained it through the forces that linked segments exert on each other as well as by muscles. Whether the order is *best* is a different question from whether it is *common*. Herring and Chapman (1992, abstract) found by simulation that the longest throws came from a proximal-to-distal order of torques across wide changes in the segments' properties. Alexander (1991, abstract) analysed simple models of throwing and found an optimum delay between the activation of near and far muscles: too short wastes the near muscles' work, too long lets the far muscles start too late.

The order is less tidy when joints are measured in three dimensions. Marshall and Elliott (2000, abstract) showed that long-axis rotation of the arm breaks the strict sequence. In team handball, a systematic review pooled the times of peak joint speed before ball release as −118 ms for the pelvis, −57 ms for trunk rotation, −34 ms for trunk flexion and −9 ms for elbow extension, but +6 ms, after release, for internal rotation of the shoulder (Serrien & Baeyens, 2018, Results). The elbow therefore peaks before the shoulder. That review rests on three research groups, and its prediction intervals are wide.

For boxing the evidence is thinner. Stanley et al. (2018) measured the straights, hooks and uppercuts of amateur boxers in three dimensions; their abstract reports a lead-hook hand speed of 11.95 ± 1.84 m/s. It is sometimes reported that they found the elbow peaking before the shoulder in hooks and uppercuts; the full text could not be opened, so that claim is recorded here as unverified. It would be consistent with the handball data above. Karate offers a warning: Roberts et al. (2013, Results) found that experts in a punch of a few centimetres were distinguished by closer *synchrony* of shoulder and wrist peak speeds, not by greater separation, and that a shorter interval went with greater impact force. A very short punch and a throw are not the same task, and the best delay for one need not be the best for the other.

Wearable sensors have begun to use the order as a mark of skill. A system tested on 17 people and 4,713 punches told experienced boxers from novices with an area under the curve of 0.84 for people it had not seen (Khan et al., 2026, abstract). Its authors say plainly that every punch inherited its thrower's experience label, so that the system classifies experience, not the quality of a punch (abstract), and that lags between joints of tens of milliseconds sat inside a single analysis window until the signals were resampled (Section 2).

## 2.4 Trunk, elbow, knee and feet

Wan and Liu (2026, Results) measured the trunk in elite boxers: a turning range of 42.7 degrees in the lead straight and 73.0 degrees in the rear, with peak trunk speeds of 220 ± 35 and 270 ± 71 degrees per second.

At impact in a hook the elbow is nearer to a right angle than to a straight line, but not at one. Bingül et al. (2018, Table 1) report 98 degrees in orthodox boxers, 103 in southpaws and 101 in tall boxers. Dinu and Louis (2020, Table 1) report 117 ± 23 degrees in elite boxers with the rear hand. The second study's spread is the more informative number: boxers preparing for the Olympic Games differ from one another by more than 20 degrees. Bingül et al. also report hand speeds near 1.6 m/s, a fifth of what every other study finds, which counts against the study's timing if not its angles.

Which foot carries the weight in a hook is disputed. Haislet (1940, pp. 41–46), whose manual shaped American collegiate boxing, teaches the lead hook with the weight passing back over a straight rear leg. Stewart et al. (2025, Results) measured the opposite: a drive of 1,041 N from the rear foot, then, at impact, 454 N under the front foot and 97 N under the rear. In the rear hook the pattern was the same (1,104 N of drive; 432 and 83 N at impact). Dinu and Louis (2020, Table 1) estimated 59 ± 26% of the weight on the front foot at impact in elite boxers, a share they did not find to differ reliably from the rear foot's in the hook (Results). The most economical reading is that measured hooks end on the front foot and that the older instruction describes a different, defensible hook with a different follow-up.

Sha and Chiu (2026, abstract) found that professional boxers put more pressure on the forefoot than amateurs, and that forefoot pressure went with punch acceleration (correlations of 0.62 to 0.71).

No study was found that reports, in degrees, how far either foot turns in a hook.

## 2.5 Defence

Punches have been measured far more often than defences. Wang and Korobeynikov (2026, abstract) recorded slips, ducks and sidesteps by 28 boxers. International boxers moved their centre of mass farther and faster than national ones (12.3% and 18.6%) and more repeatably. The combination is worth noting: the better group was both faster and more consistent, so consistency was not bought with caution.

Dunn et al. (2017, Results) coded behaviour in elite amateur bouts and found that the winners' guard was down for longer than the losers' in every round (28.8 against 20.0 seconds in the first; Table 3). The authors conclude that dropped guards did not affect the result (abstract). Either reading counts against the use of a high guard as a plain measure of quality. A dropped guard may be a mistake, or a sign that a boxer controls the distance so well that a high guard is not needed. A camera sees the same picture.

## 2.6 Reaction

A simple reaction, pressing a key on seeing a flash, takes about 231 ms, or 213 ms after the delay of the equipment is removed, of which about 131 ms is the time to detect the signal (Woods et al., 2015, abstract). A boxer has to do more: tell one punch from another, choose an answer and move the head or a glove. Straights take about 170 to 190 ms from the start of the hand's movement to full extension (Section 5.3). A defence that begins with the punch is therefore usually late, and defence must rest on something earlier: distance, posture, and preparation that the opponent gives away. In film-occlusion tests boxers did better when shown more of the approach (Wu et al., 2025, Results). Feints exploit exactly this dependence (Pfister et al., 2023, abstract).

## 2.7 Judging and winning

Contests are decided by judges. Munda et al. (2026, abstract) estimated the reliability of one judge at 0.62 to 0.69 and of a panel of five at 0.89 to 0.92, across 94 bouts of the 2025 World Boxing Championships. One expert viewer is thus a noisy instrument, which matters for any claim that a boxer "obviously" had the best technique.

Studies of what winners do agree on accuracy, not on volume. In twelve women's world finals the winners threw slightly fewer punches (635 against 688) and landed a larger share, about 0.39 against 0.26 to 0.29 (Martusciello et al., 2025, abstract). Chen et al. (2026, Results) found related differences in 108 elite amateur bouts. A closed-loop system that profiles boxers from video and recommends tactics has been described and was used in preparation for the 2024 Olympic Games (Wang et al., 2026, abstract).

None of these studies measures single-punch mechanics. The bridge from a well-formed punch to a won round has been assumed far more often than it has been tested.

## 2.8 Can there be a model punch?

One study has built one. Khasanshin and Osipov (2021, Results and Conclusion) defined the quality of a punch as the product of its effective force and its speed, trained a small neural network on the linear and angular velocities of experienced boxers' fists, and used agreement with that network as a measure of technique in others. Agreement correlated with quality at 0.85. A month of training with a light signal tied to the model raised quality by 17.5% on average, against 8.6% in a comparison group.

The result shows that a model built for a stated purpose can be useful. It does not show that there is one ideal punch. The definition contains only force and speed, so the model is ideal for hitting hard and fast and is silent about being hit back. The data came from the fist and cannot say how the body produced the movement. And the correlation is partly built in, because the model was made from punches of the kind that score well.

## 2.9 Seeing the body in video

Software now estimates joint positions in ordinary video. RTMPose (Jiang et al., 2023, abstract), used here, is among the faster and more accurate of the open estimators on public image collections. Those collections consist mostly of everyday scenes, so accuracy in sport has to be tested.

With several synchronized cameras the results in boxing are good but not perfect. Lahkar et al. (2022, Results) compared a markerless system with skin markers in three elite boxers: shoulder and wrist centres agreed within 2.5 cm, elbows less well, and joint angles differed by 6 to 12 degrees at the shoulder and up to 23 degrees at the elbow. With a single camera the results are worse. Duvelek et al. (2026, Results) tested estimators on kickboxing techniques and found acceptable agreement in 3 of 17 characteristics for one RTMPose model; the best model's median error in the duration of a phase was 43 ms, about one frame of their video. Tan et al. (2026, title and abstract) reached a similar verdict for badminton, stated in their title: limited accuracy, but usable for detecting consistent patterns. Zheng et al. (2025, abstract) found an RTMPose system feasible for single-player basketball tasks. A more favourable result comes from punches by mixed martial arts fighters, where flat and three-dimensional analysis agreed well on joint angles (intraclass correlations of 0.81 to 0.99), better at the shoulder than at the elbow (Skalski et al., 2025, abstract).

These studies measure errors in angle or position. Hardly any ask the question this paper needs answered: at a given frame rate and joint error, does the *time* at which a segment peaks survive? Chapter 6 takes it up.

## 2.10 Old film

Much of the film that is free to study is silent or early sound film. Silent film was not made at one speed. Cameras were cranked by hand or run at variable rates, and films were projected at rates from about 16 frames a second, sometimes lower, to 24, sometimes higher (Mazzanti, 2015). Brownlow (1980, as cited in Mazzanti, 2015) made the same point against the idea of a standard silent speed. A digital copy of a silent film may have been slowed, or had frames repeated, without a note. A time in seconds measured from such a copy is a time of unknown scale. Ratios of two times in one shot survive; seconds do not.

## 2.11 Games

If each boxer picks an action to suit what the other is expected to do, the choice of punches is a game, and its solution is usually a mixture. Professional tennis servers (Walker & Wooders, 2001) and football penalty takers (Palacios-Huerta, 2003) win at nearly equal rates with each of the options they mix, as the theory predicts, though the tennis players switched sides too often to be random. Akin et al. (2021) studied incentives and strategic behaviour among professional boxers. No published test was found of whether boxers mix their *punches* as the theory requires. Such a test needs punch-by-punch records with outcomes, and would be a good use of the coded data behind the studies in Section 2.7.

## 2.12 What is missing

Four gaps shape the rest of the paper. The order of segments has been measured in few boxers and mostly in small laboratories. The benefit of that order, as opposed to its existence, has hardly been estimated for punches. No study was found that validates the timing of segments in single-camera film of boxing. And no study was found that compares the same boxer's mechanics in training and in a real contest.
