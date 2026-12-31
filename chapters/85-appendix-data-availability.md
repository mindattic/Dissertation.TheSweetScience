# Appendix A: Data and Code Availability

The analysis code, the measurements and the scoring rule are kept with the manuscript, in the folders `analysis` and `data`. Neither the films nor the motion-capture recordings are redistributed; Table A.1 says where they are held.

**Motion capture.** Carnegie Mellon University Graphics Lab motion capture database, subject 13, recordings 17 and 18, and subject 14, recordings 1, 2 and 3, in a public conversion to the BVH format whose notes state no restriction on use.

**Table A.1.** Films examined.

| Film | Date | Held by | Rights | Use |
|---|---|---|---|---|
| Gene Tunney newsreel, Pathé News | 1926 | Internet Archive, item GeneTunneyNewsreel | Published in the United States before 1931 | Training, Tunney and Dempsey |
| Gene Tunney vs Jack Dempsey | 22 September 1927 | Internet Archive, item GeneTunneyVsJackDempsey | As above | Fight, both |
| Jack Dempsey vs Gene Tunney | 23 September 1926 | Internet Archive, item JackDempseyVsGeneTunney | As above | Excluded: the boxers cannot be told apart by the stated clothing |
| Jack Dempsey versus Georges Carpentier | 2 July 1921 | Internet Archive, item JackDempseyVersusGeorgesCarpentier | As above | Excluded: both in white, and the copy is too small |
| Jack Dempsey vs Tommy Gibbons | 4 July 1923 | Internet Archive, item JackDempseyVersusTommyGibbons | As above | Not used |
| Bep van Klaveren in training, Polygoon newsreel | 20 June 1938 | Wikimedia Commons | Public domain | Training |
| Bep van Klaveren and François Sybille, Polygoon newsreel | 18 May 1931 | Wikimedia Commons | Public domain | Fight, boxers not named individually |
| Bep van Klaveren and Christoforides, Polygoon newsreel | 7 November 1938 | Wikimedia Commons | Public domain | As above |
| Bep van Klaveren and Assane Diouf, Polygoon newsreel | 19 June 1939 | Wikimedia Commons | Public domain | As above |
| Luc van Dam and Bep van Klaveren, Polygoon newsreel | 11 August 1947 | Wikimedia Commons | Public domain | As above |
| Portrait of Maïva Hamadouche (Objectif Tokyo 2020) | 2021 | Wikimedia Commons | CC BY 3.0 | Training |
| Pekka Kokkonen in training, Filmisepon katsaus 198 | 1961 | Wikimedia Commons | CC BY 3.0 | Training |

**Files.** `data/mocap_punches.csv` has one row for each captured punch and `data/film_punches.csv` one for each punch found on film. `data/models.json` holds the output of the models of Chapter 3, with every parameter in `analysis/models.py`. `data/validation_projection.json` and `data/validation_render.json` hold the two validations of Chapter 6. `data/film_results.json` holds the medians, intervals and rankings of Chapter 7. `analysis/SCORING_RULE.md` is the rule of Chapter 4 as first written, followed by the list of departures.

**Reproduction.** The films and recordings must be fetched from their holders. All random draws use fixed seeds.
