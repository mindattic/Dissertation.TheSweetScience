# Chapter 3: The Mathematics of Good Boxing

This chapter turns the vocabulary of technique into quantities. Each section defines a quality, gives its simplest useful mathematics, and says what a high value costs. The numerical examples come from small models whose parameters are stated. They show the shape of a relation and the size of an effect; they are not fitted to any boxer.

## 3.1 What "perfect" could mean

Let a technique $x$ be everything a boxer chooses about one action: posture, path, timing, force and target. Let $f_1(x), \dots, f_n(x)$ be the qualities, written so that more is better. Three meanings of "perfect" are available.

1. **Dominant.** $x^*$ is at least as good as every other technique on every quality. If one existed the search would be over. The rest of the chapter gives reasons why it does not.
2. **Efficient**, in Pareto's sense. No other technique is better on one quality without being worse on another. There are usually many efficient techniques.
3. **Optimal under weights.** $x^*$ maximizes $\sum_i w_i f_i(x)$ for stated $w_i$. Each choice of weights can give a different answer.

A fourth meaning comes from the opponent. If the value of $x$ depends on what the other boxer does, the object to be judged is not a technique but a *distribution* over techniques (Section 3.9).

The first meaning is what "perfect boxing" suggests. The second is what the mechanics allow. The third is what any ranking uses, whether it says so or not.

## 3.2 Momentum, energy and effective mass

A fist of effective mass $m_e$ at speed $v$ carries momentum $p = m_e v$ and energy $E = \tfrac12 m_e v^2$. If it meets a head of mass $m_h$ that is free to move, and the two do not rebound, the head leaves with

$$\Delta v_h = \frac{m_e}{m_e + m_h}\, v .$$

**Table 3.1.** A fist against a free head of 4.5 kg, without rebound.

| Effective mass (kg) | Fist speed (m/s) | Momentum (N·s) | Energy (J) | Change of head speed (m/s) |
|---:|---:|---:|---:|---:|
| 2 | 7 | 14 | 49 | 2.2 |
| 2 | 9 | 18 | 81 | 2.8 |
| 3 | 7 | 21 | 74 | 2.8 |
| 3 | 9 | 27 | 122 | 3.6 |
| 4 | 7 | 28 | 98 | 3.3 |
| 5 | 7 | 35 | 123 | 3.7 |

Speed and mass are not interchangeable. The head's change of speed is proportional to $v$ but has diminishing returns in $m_e$: at 7 m/s, going from 2 to 3 kg adds 0.6 m/s, and going from 4 to 5 kg adds 0.4. In the table 2 kg at 9 m/s and 3 kg at 7 m/s move the head equally. Energy rises with the square of speed, and energy is what the boxer's muscles have to supply. A slower, better-supported punch therefore moves the head as much as a quicker, looser one at a somewhat lower energy cost (74 against 81 J), but arrives later.

**What it costs.** Speed needs distance in which to accelerate, and distance needs time. Effective mass needs the arm and trunk braced behind the fist at contact, which commits them.

The section describes the mechanics of a contact and has an uncomfortable reading: the change of head velocity is also the mechanism of brain injury. Nothing in this paper treats harm as a good. Under amateur scoring a clean punch counts whether or not it hurts, and none of the qualities scored in Chapter 4 is a measure of force.

## 3.3 Order and timing: why the hips go first

Two arguments about the order of the segments are often confused, and they give opposite advice.

**Adding speeds.** Suppose the fist's speed is the sum of contributions from hips, chest and arm, each rising and falling in its own time:

$$v(t) = \sum_i a_i\, g\!\left(\frac{t - t_i}{\sigma_i}\right).$$

If the contributions are independent, the sum is largest when all the peaks coincide. Any spread in the $t_i$ is a loss. With bell-shaped contributions of 10% (hips), 20% (chest) and 70% (arm), each with a standard deviation of 70 ms, hips 90 ms early and chest 50 ms early cost 8% of the fist's peak speed. By this argument, the order seen in nearly every fast arm movement is a mistake.

**Pushing in turn.** The contributions are not independent. A muscle is weaker the faster it shortens, and an arm that pushes the fist forward pushes the body back. Let a body of mass $M$ be driven by the legs with force $F_L(1 - V/V_L)$ over a distance $d$, and an arm of mass $m$ be driven off the body by $F_A(1 - u/V_A)$ over a stroke $s$, where $V$ is the body's speed and $u$ the arm's speed relative to it. The arm starts a time $\tau$ after the legs. The fist's speed is $V + u$ at the end of the stroke. This is Alexander's (1991) question, in a straight line.

![Two panels. Left: fist speed against the delay of the arm for three lengths of leg drive; each curve rises, peaks at 20, 70 and 120 ms, and then falls slightly to a plateau. Right: time from first movement rises steadily with the delay from 130 ms to 420 ms.](../figures/fig-02-two-stage-model.svg)

*Figure 3.1.* A two-stage model of a straight punch. $M$ = 45 kg, $m$ = 3.5 kg, $F_L$ = 900 N, $F_A$ = 350 N, $V_L$ = 2.2 m/s, $V_A$ = 9 m/s, $s$ = 0.5 m.

Now a delay helps. With 10 cm of leg drive the best delay is 70 ms; with 5 cm it is 20 ms and with 20 cm it is 120 ms (Figure 3.1). When the forces of legs and arm are each varied by 30% either way, the best delay for 10 cm stays between 50 and 80 ms. The measured medians of Chapter 5, 50 ms for the chest and 88 to 100 ms for the hips, fall in this range.

Three features of the result matter more than the agreement.

- **The gain is small.** The best delay beats no delay by 0.7%, 3.6% and 8.0% for the three lengths of drive. In the same model, the leg drive itself, 10 cm against none, is worth 16%.
- **Too early costs speed; too late costs time.** Past the optimum the speed falls by about half a percent and then stays level, because in the model the body coasts. What rises without limit is the time from first movement to contact: about 1 ms for every ms of delay.
- **The best delay depends on the drive.** A short jab with little push should have hips and hand almost together. A long rear straight should have them well apart. A single "correct" delay for all punches is not to be expected.

This suggests a reading of the synchrony found in short karate punches (Section 2.3): over a few centimetres the best delay is close to nothing. It is a hypothesis; the model was not tested on those data.

## 3.4 Balance

A standing body stays up without a step if its centre of mass stays over its base of support, the area under and between the feet. A moving body needs more. Treating it as an inverted pendulum of length $l$, Hof et al. (2005, abstract) showed that the point which must stay inside the base is

$$X = x + \dot x \sqrt{l/g} ,$$

the *extrapolated* centre of mass. With $l$ near 1 m, each 1 m/s of forward speed moves the critical point 0.32 m ahead of the centre of mass. The margin of stability $b$ is the distance from $X$ to the edge of the base; negative values demand a step, a clinch or a fall.

A lunge at 1 m/s from a stance 0.6 m long, with the mass central, uses up the whole half-stance of 0.3 m. Lunging punches are thrown from a base that has to be rebuilt.

**What it costs.** Balance is easiest to keep by not moving. A wide stance raises $b$ and slows the next step. A boxer whose mass never leaves the middle of the base has bought stability with reach, and is reachable in turn.

## 3.5 Exposure and guard

Let $h(t)$ be the distance from the guarding hand to the chin while the other hand punches. The simplest measure of cover is its mean,

$$C = \frac{\int_0^T h(t)\,dt}{T} ,$$

in units of body size. Smaller is better, all else equal. A fuller measure would integrate over the lines along which a counter could arrive. With $\Omega$ the set of directions from the opponent's shoulders to the chin and jaw, and $B(t)$ those blocked by gloves, forearms, shoulder or head position, exposure is

$$X_e = \frac{\int_0^T \mu(\Omega \setminus B(t))\,dt}{T} ,$$

with $\mu$ weighting directions by how likely they are to be used. Two boxers with the same $C$ can have different $X_e$: one with a hand by the cheek, one with the chin behind a raised lead shoulder.

$C$ can be measured on film; $X_e$ in general cannot, because $\mu$ belongs to the opponent. This is the first case in which the quality of interest and the measurable quantity are different things. The evidence of Section 2.5, that winners kept a lower guard for longer, is a reminder that they are.

## 3.6 Recovery

After full extension the arm must return before it can guard or strike. If the punch goes out in $T_o$ and comes back in $T_r$, then the arm is away for $T_o + T_r$, and the ratio $\rho = T_r / T_o$ says how the boxer spends that time. The ratio needs no clock, only a constant frame rate within the shot, which makes it the one timing measure that survives silent film (Section 2.10).

A low $\rho$ is good for defence. It is not free. A hand pulled back early in the punch reduces the push behind the contact, and a combination may leave the first hand out as a measure, a screen or a frame. A boxer with a slow return is therefore not always careless.

## 3.7 Seen against thrown

The opponent sees the punch start, decides, and moves. If detection and decision take $R$ and the evasive movement takes $S$, the defence succeeds when $R + S < T$, where $T$ is the time from the first visible sign to contact. With $R + S$ normally distributed with mean $\mu$ and standard deviation $\sigma$, the chance of success is $\Phi((T - \mu)/\sigma)$.

**Table 3.2.** Chance that a defence started by the punch itself is in time. Reaction 213 ms (Woods et al., 2015), standard deviation of the total 45 ms (assumed).

| Time from first sign to contact (ms) | Defence of 100 ms | Defence of 150 ms | Defence of 200 ms |
|---:|---:|---:|---:|
| 170 | <1% | <1% | <1% |
| 250 | 8% | 1% | <1% |
| 300 | 39% | 8% | 1% |
| 350 | 80% | 39% | 8% |
| 400 | 97% | 80% | 39% |
| 450 | >99% | 97% | 80% |

The reaction used is for the simplest possible task, so the table flatters the defender. The column to read is the steepness: between 250 and 400 ms the outcome turns over completely, at about 25 percentage points for each 30 ms near the middle. This gives the price of the delay in Section 3.3. A boxer who moves the hips 100 ms before the hand gains a few percent of speed. If the hips are visible, the opponent is given 100 ms, worth more than half the range of the table.

The conclusion is conditional and is stated as one: *if* an opponent can read the hips, a faster punch with a long lead is a worse punch. Whether opponents read the hips, the shoulder or the glove is an empirical matter that this paper does not settle.

## 3.8 Distance and angle

At distance $D$, a punch of mean speed $\bar v$ arrives after $D/\bar v$. Moving 0.2 m farther away adds roughly 30 to 40 ms at 5 to 7 m/s, which by Table 3.2 can be worth 25 points of defensive success. Distance is the cheapest defence there is.

It is symmetrical between equals: if I can reach you, you can reach me. Two things break the symmetry. Longer arms do so permanently. Angle does so briefly. If one boxer stands off the other's centre line by an angle $\theta$, the opponent's rear hand has to cross an extra distance of about $w \sin\theta$ for shoulders of width $w$, and the opponent's feet have to turn before the whole reach is available, while the first boxer's own line stays square. For $w$ = 0.4 m and $\theta$ = 30 degrees that is 0.2 m, again 30 to 40 ms. This is the arithmetic of footwork. It also explains why footwork is hard to score from film: the value of a step lies in the relation between two bodies and needs both, in three dimensions.

## 3.9 The choice of punches as a game

A punch that is always thrown is always expected. Let the attacker choose a row and the defender a column of a matrix $A$, whose entry $a_{ij}$ is the average worth to the attacker of punch $i$ against defence $j$. The attacker's best guarantee is the value of the game,

$$v = \max_{p}\,\min_{q}\; p^{\top} A\, q ,$$

over probability vectors $p$ and $q$.

**Table 3.3.** An illustrative game. The entries are invented to show the method and are not estimates.

| | High guard | Slip outside | Step back | Low guard |
|---|---:|---:|---:|---:|
| Lead straight | 0.30 | 0.10 | 0.25 | 0.50 |
| Rear straight | 0.35 | 0.05 | 0.30 | 0.90 |
| Lead hook | 0.55 | 0.80 | −0.10 | 0.70 |
| Body | 0.60 | 0.30 | 0.10 | 0.15 |

The solution throws the rear straight 78% of the time and the lead hook 22%, with a value of 0.21. The best single punch guarantees only 0.10. Mixing doubles the guarantee, and it does so with a punch, the hook, that loses to a step back.

Now improve one punch. Make every outcome of the rear straight 30% better. The value rises to 0.26, as it should. But the attacker's share of rear straights *falls*, from 78% to 74%, because the defender now guards against it more. A boxer with an excellent rear hand may be seen throwing it less often. Counting punches therefore does not reveal which is best, and "should have thrown the right more" is not a conclusion that the frequency of the right can support.

Mixing is not an accident of the numbers chosen. When the entries were disturbed at random 4,000 times (standard deviation 0.15), the best strategy was a mixture in 95% of the games. In such games, what can be tested is not frequency but equality: a boxer who mixes optimally should gain about as much from each punch in the mixture, the test applied in tennis and football (Section 2.11).

The game also bears on the meaning of technique. A slightly less efficient jab that looks exactly like the start of three other punches can be worth more than a perfect jab that looks like nothing else. The value of a motion includes what it hides.

## 3.10 Energy

If a punch needs $E$ joules at the body and muscle works at an efficiency $\eta$ of about a quarter, its metabolic cost is $E/\eta$. In Chapter 5 the kinetic energy of the whole body at the fist's peak speed is about 0.67 J per kilogram, or 50 J for 75 kg, so on the order of 200 J of fuel for each punch. Fifty such punches in a three-minute round cost 10 kJ, or 56 W averaged over the round, on top of the larger cost of moving and of holding the arms up. The figure is an order of magnitude and leaves out the work of stopping the arm and bringing it back.

The energy that reaches the target depends on effective mass and speed; the energy spent depends on everything that moved. An economical technique moves only what has to move. That pulls against Section 3.3, where moving the trunk is what makes the fist fast.

## 3.11 Where the qualities conflict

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
|---:|---:|---:|---:|---:|
| 0 | 6.7 | 122 | 0.00 | 250 |
| 5 | 7.5 | 147 | 0.33 | 612 |
| 10 | 7.8 | 185 | 0.48 | 717 |
| 20 | 8.1 | 243 | 0.68 | 855 |
| 35 | 8.4 | 302 | 0.89 | 978 |

The first 5 cm buy 0.8 m/s. The last 15 cm buy 0.25 m/s. Everything else gets steadily worse. All five rows are efficient: none is beaten by another on all counts. When speed, balance and time were each scaled from 0 to 1 and weighted at random 10,000 times, the best drive was none at all in 65% of draws, the maximum in 11%, and something between in 24%. A punch with nothing behind it was "perfect" for two thirds of the possible opinions about what matters.

The lesson is not that boxers should not use their legs. It is that a composite score reports its weights, and that a paper which gives only the score has kept back the important part.

## 3.12 Conclusions for measurement

Mechanics predicts that good boxing will look like a set of compromises that change with distance, purpose and opponent. A dominant technique is not to be expected. A scoring rule should therefore (a) state its weights, (b) show what happens when they change, (c) prefer qualities whose meaning does not depend on intentions the camera cannot see, and (d) refuse to name a best boxer when the name depends on the weights. The next chapter does this.
