# Hooks: angles, turns, feet and order

First version, 30 December 2026. Every number carries one of three marks:

- **[M]** measured by someone in a laboratory and published; source below, full text read.
- **[C]** measured here from motion capture. One lead hook only; no rear hook passed the test for one.
- **[E]** estimate, or what a coach teaches. No measurement was found.

Elbow angle is the inside angle: 180 is a straight arm. Heights are given with the boxer upright.

## Values to use

| | Lead hook | Rear hook |
|---|---|---|
| Elbow at load | 55 [C, one punch]; use 60-80 [E] | use 60-85 [E] |
| Elbow at impact | 98 ± 8 to 101 ± 6 [M1, hook in general]; use 90-110 | 117 ± 23 elite, 113 ± 18 junior [M2]; use 95-120 |
| Elbow against shoulder at impact | level: 3 cm below [C, one punch] | not measured |
| Elbow against fist at impact | 12 cm below the fist [C, one punch] | not measured |
| Forearm slope, elbow to fist | up 35 [C, one punch, a high one]; level to up 20 for a chin-height target [E] | not measured |
| Chest turn, load to impact | 88-94 [C, one punch]; use 70-90 | no measured rear hook. Rear straight: 67, middle half 53-77 [C, 59 punches], and 73 trunk range in elite boxers [M3]. Use 75-95 [E] |
| Hip turn, load to impact | 62-65 [C, one punch]; use 45-65 | rear straight 48, middle half 32-59 [C]; use 50-70 [E] |
| Lead foot turn on its ball | 1 [C, one punch: that boxer did not pivot]; coaches ask for a pivot, commonly drawn at 45-90. Use 45 [E] | 5-15 [E]; 11 in the rear straight [C] |
| Rear foot turn on its ball | 9 [C, one punch]. Haislet ends with the right toe pointing straight to the side [E1] | 30-50, heel up [E]; 19 in the rear straight and 42 in four rear uppercuts [C] |
| When the feet turn | feet turn fastest 50-150 ms before the fist is fastest [C]: with the hips or just ahead of them | the same: about 60 ms before in the rear straight, 110 in the rear uppercut [C] |
| Weight | disputed, see below | onto the lead leg: 59 ± 26 % on the lead foot at impact in elite boxers [M2]; Haislet agrees [E1] |

## Order

Hips, then chest, then fist.

- Our one lead hook [C]: hips fastest 142 ms and chest 117 ms before the fist's fastest moment.
- Straights [C]: hips 88 (lead) and 100 ms (rear) before the fist, chest 50 ms before.
- Haislet's instruction for the left hook [E1] is the same order in words: hip and shoulder turn first while the hand stays where it is, and the bent arm is
  whipped round only when the body has used up the shoulder's range.
- Estimated for a full hook: hips lead the fist by 100-140 ms, chest by 50-110 ms. In the first third of the punch the fist should hardly move relative to the room.
  Feet start with the hips or slightly before.

## Common departures from the measured pattern

These are ways in which a hook can depart from the evidence above. How often boxers make them was not measured.

1. The arm swings on a still body. The body turns 60-95 degrees at the chest, and the arm mostly rides on it.
2. Hips and chest turn together. The chest should trail the hips by about 25-50 ms, so for a moment the waist is wound.
3. The feet stay planted. At least the foot on the punching side turns, heel up.
4. The elbow angle opens during the swing. It should stay near 90-120 once the arm is moving; a hook that goes past about 140 is a swing.

## Where sources disagree

- **Weight in the lead hook.** Haislet puts it over a straight *rear* leg at the finish. A force-plate study [M4] found the opposite at impact for the left hook: 454 N
  under the front foot and 97 N under the rear, after a rear drive of 1041 N. Both styles are taught. The measured one is: drive off the rear foot, finish on the front.
- **Elbow in the rear hook.** 98-103 in one laboratory [M1], 113-117 with a spread of about 20 in another [M2]. A wide range is acceptable.
- **Knee at impact.** 144 ± 10 [M2], against 157 ± 10 [M1].

## Not known

- No study was found that measured how far either foot pivots in a hook, or chest and hip turn in degrees for a hook. Those rows lean on one captured punch, on straights and on coaching.
- Stanley and colleagues (2018) measured hooks in three dimensions and may have some of this. The full text could not be opened, so nothing here comes from it.

## Sources

- [M1] Bingul, Bulgan, Tore, Bal and Aydin (2018), *Journal of Education and Training Studies* 6(3a), doi 10.11114/jets.v6i3a.3153, Table 1. Eight boxers, sandbag, 120 Hz. Doesn't say which hand; its reported hand
  speed (1.6 m/s) is far below every other study, so treat it with care.
- [M2] Dinu and Louis (2020), *Frontiers in Sports and Active Living* 2, 598861, Table 1. Fifteen elite and eight junior boxers, inertial suit, rear hand. Foot shares are computed from the centre of mass, not a force plate.
- [M3] Wan and Liu (2026), doi 10.1186/s13102-026-01738-1. Seventeen elite boxers, straights only.
- [M4] Stewart et al. (2025), *Bioengineering* 12(12), 1355, doi 10.3390/bioengineering12121355.
- [E1] Haislet (1940), *Boxing*, The Ronald Press, pp. 41-46 (read in a transcription).
- [C] `analysis/hooks_mocap.py`, `analysis/turns_mocap.py`; `data/mocap_hooks.csv`, `data/mocap_turns.json`. Two people of unknown skill, shadow-boxing, no target.
