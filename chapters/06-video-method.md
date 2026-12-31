# Chapter 6: What a Camera Can Tell

## 6.1 The problem

A film of a boxer is flat, sampled at 16 to 30 frames a second, blurred during the fastest movements, and read by software that places each joint a little wrongly in every frame. This chapter measures what survives. Two tests are used. In the first, the motion-capture punches of Chapter 5, for which the truth is known, are projected on an imaginary film and degraded in controlled steps. In the second, a shaded human figure moving with the captured motion is rendered as video and given to the same joint-finding software that reads the film.

## 6.2 First test: projection

Each recording was viewed by an imaginary camera at hip height, from the side and from 30 and 60 degrees away from it. The frame rate was set to 12, 16, 18, 24, 30, 60 and 120 per second, with the starting instant chosen at random, and with the averaging over time that an open shutter produces. Errors were added to each joint: none, 3%, 6% and 10% of a torso length, with a tendency to persist from one frame to the next as real tracking errors do. For a torso of half a metre, 3% is 1.5 cm. The procedure of Chapter 4 was then run and each recovered punch matched with the true one.

![Two panels of lines against frame rate. With perfect joints, cover stays near 1, recovery rises from 0.6 to 1, and hip lead passes 0.5 only from 18 frames a second. With 3 percent joint error, cover stays above 0.9, recovery between 0.57 and 0.76, and hip lead between 0.1 and 0.37 at every frame rate.](../figures/fig-03-what-film-keeps.svg)

*Figure 6.1.* Correlation between the value measured on the imaginary film and the true value, side view.

**Table 6.1.** What is recovered at 24 frames a second. $r$ is the correlation with the truth. "Missed" is the share of true punches not found.

| Joint error | Camera | Missed | Cover $r$ | Balance $r$ | Recovery $r$ | Hip lead $r$ | Chest lead $r$ |
|---|---|---:|---:|---:|---:|---:|---:|
| None | Side | 6% | 0.99 | 1.00 | 0.85 | 0.63 | 0.46 |
| 3% | Side | 17% | 0.97 | 0.99 | 0.59 | 0.37 | 0.45 |
| 3% | 30° off | 44% | 0.87 | 0.37 | 0.63 | 0.19 | 0.23 |
| 3% | 60° off | 88% | 0.76 | −0.13 | 0.19 | 0.43 | 0.21 |
| 6% | Side | 35% | 0.90 | 0.95 | 0.56 | 0.14 | 0.19 |
| 6% | 30° off | 54% | 0.81 | 0.41 | 0.51 | 0.06 | 0.22 |

### 6.2.1 Timing

**The order of hips, chest and fist cannot be measured on such film.** With an error of 3% the hips' lead correlates with the truth at 0.37 from the side and 0.19 from 30 degrees away. The typical error of a single lead is 42 to 50 ms, half the quantity itself.

The frame rate is only part of the reason. With perfect joints, 24 frames a second give 0.63, and 60 give 0.86. With an error of 3% the correlation is 0.31 at 60 and 0.36 at 120 frames a second. The turning of the hips seen from the side appears as a change of a few centimetres in the apparent distance between two hip joints; its speed is a derivative of that small number, and an error of a centimetre or two swamps it. A faster camera supplies more frames of the same error. Better timing needs a second camera, or a sensor on the pelvis.

This answers a natural hope for old film. High-speed scans of historic fights would not reveal whose hips led.

### 6.2.2 What survives

**Cover** survives nearly everything: 0.87 or better at 24 frames a second with a 3% error and a camera up to 30 degrees off.

**Balance** survives only from the side. From 30 degrees away it falls to 0.37, because one foot is then nearer the camera and the flat distance between the feet no longer measures the stance.

**Recovery** survives with a correlation near 0.6 and a bias of about −0.3: the outward movement is so short (four frames) that it is measured as one frame too long, which makes the ratio too small. The bias is the same for every boxer filmed at one rate and does not favour anyone, but it forbids comparing film with the laboratory, or films of different frame rates with each other.

**Punches are missed.** At 16 frames a second half are missed even from the side, and from 60 degrees off nearly all. The ones found are not a random sample. They are the longer and more extended ones.

## 6.3 Second test: rendered figures

The first test assumes how large the joint errors are. The second is meant to measure them. A shaded, jointed figure was animated with three of the motion-capture recordings and drawn as video at 24 frames a second, from the side and from 45 degrees away, with the true position of every joint stored for each frame. The videos are to be read by the same software as the film, and the results compared with the stored positions.

**This test has been prepared and has not yet been run.** Until it is, the joint error on film is unknown, and Table 6.1 has to be read as "if the error is this large, then". Errors on grainy film of the 1920s are likely to be larger than on a clean rendered figure, so the second test will give a lower bound.

## 6.4 The gate applied

**Table 6.2.** The gate of Section 4.5, on the evidence of the first test.

| Indicator | From the side | From 30 degrees off | Decision |
|---|---|---|---|
| Cover | Passes | Passes | Scored |
| Recovery | Passes, with a bias of about −0.3 | Passes | Scored |
| Balance | Passes | Fails | Described, not scored, because the angle of a film camera is not known |
| Order | Fails | Fails | Not measurable |
| Readiness | Not tested | Not tested | Open until the second test |

The decision on balance was recorded after this test and before any film was measured. Two of the five indicators are left with certainty. Both describe the arms. What can be scored on film is a small part of what was defined in Chapter 3, and it leaves out the part, segment timing, that first motivates the question.

## 6.5 Footage

Only footage that may lawfully be copied and analysed was used: films held by Wikimedia Commons as public domain or under an open licence, and films held by the Internet Archive that were published in the United States before 1931 and are in the public domain there by age. Sites whose terms forbid downloading were not used. The clips are listed in Appendix A with source, licence, date and frame rate. They were not redistributed; only measurements were kept.

**Identity comes from the source.** No software was used to recognise faces. A boxer in a fight was identified only where the source or the film's own titles say who is who, or where the clothing that the film assigns to a named boxer can be told apart in every shot. The practice excludes more film than any other rule in this study. The 1926 championship film of Gene Tunney and Jack Dempsey is one example: its title card says that Dempsey wears the lighter trunks, and in the surviving copy the two pairs cannot be told apart.

**People studied** are professional athletes in public performances, filmed for the public.

## 6.6 Reading the film

The procedure is fixed as follows. Joint positions are estimated with RTMPose in its largest configuration, which returns 26 points including the feet, on people first located by a separate detector (Jiang et al., 2023). Cuts between shots are found from sudden changes in the picture. Within a shot, each person is followed from frame to frame by the position of the torso, and a track ends when it is lost for more than two frames. Repeated frames, common in transfers of silent film, are removed and the effective frame rate computed from the remainder. Then the procedure of Chapter 4 is applied without change.
