# Appendix A: Data and Code Availability

The analysis code and the measurements are kept with the manuscript, in the folders `analysis` and `data`. The motion-capture recordings are not redistributed.

**Motion capture.** Carnegie Mellon University Graphics Lab motion capture database, subject 13, recordings 17 and 18, and subject 14, recordings 1, 2 and 3, in a public conversion to the BVH format whose notes state no restriction on use.

**Files.** `data/mocap_punches.csv` has one row for each captured punch, `data/mocap_summary.json` the medians and intervals of Chapter 4, `data/mocap_turns.json` the turns of trunk and feet, and `data/mocap_hooks.csv` the hook. `data/models.json` holds the output of the models of Chapter 3, with every parameter in `analysis/models.py`.

**Programs.** `analysis/mocap_study.py` is the second analysis of Section 4.2 and `analysis/original_mocap.py` the first; `analysis/audit_timing.py` is the audit. `analysis/figures.py` draws the figures.

**Reproduction.** The recordings must be fetched from their holder. All random draws use fixed seeds.
