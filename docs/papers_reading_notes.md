# Gaia Mission & Datasets — Reading Notes on 32 Core arXiv Papers

All 32 PDFs below were downloaded from arXiv, verified, read for key methods/findings/numbers, and archived in the project Google Drive folder [`gaia/papers/`](https://drive.google.com/drive/folders/1X_l2ihTlM9kkDVZxrW69Kk39xYk67cKZ).

---

## 1. Mission Foundation, Archive Architecture & Post-Operations Reviews (`01_mission_and_reviews/`)

1. **[1609.04153] Gaia Collaboration (Prusti et al. 2016) — *The Gaia Mission*** (A&A 595, A1)  
   - **Drive:** [1609.04153_Prusti_2016_The_Gaia_Mission.pdf](https://drive.google.com/file/d/1INiIHU3afgPRI5xh30OpImAPp21C-1Ck/view) | **arXiv:** https://arxiv.org/abs/1609.04153  
   - **Key Takeaways:** Canonical reference for the Gaia spacecraft (built by Airbus DS), payload module, dual 1.45 × 0.50 m silicon-carbide telescopes separated by a 106.5° basic angle, 35 m effective focal length, 106-CCD gigapixel focal plane (SM, AF, BP, RP, RVS, BAM, WFS), TDI drift-scan operation with 12 gates, Sun–Earth L2 Lissajous orbit, 6-hour spin / 63-day precession / 45° solar aspect scanning law, on-board autonomous detection down to $G \approx 20.7$, and DPAC ground processing organization.

2. **[1710.10509] Salgado et al. (2017) — *The ESA Gaia Archive: Data Release 1***  
   - **Drive:** [1710.10509_Salgado_2017_ESA_Gaia_Archive_DR1.pdf](https://drive.google.com/file/d/1ancrLpeozgkFcR5XDofFpuKv4tr6-SrN/view) | **arXiv:** https://arxiv.org/abs/1710.10509  
   - **Key Takeaways:** Documents the ESAC Science Data Centre (ESDC) architecture of the Gaia Archive: IVOA TAP/TAP+ REST backend, ADQL query engine, PostgreSQL/Q3C/HEALPix spatial indexing, user authentication/quota tables, and DataLink protocol for serving non-tabular epoch/spectral products.

3. **[2503.01533] Anthony G. A. Brown (2025) — *Gaia: Ten Years of Surveying the Milky Way and Beyond***  
   - **Drive:** [2503.01533_Brown_2025_Gaia_Ten_Years_Surveying_Milky_Way.pdf](https://drive.google.com/file/d/1fx8bE8dqyXEWP1I8kcOCMo8XNxgswOaR/view) | **arXiv:** https://arxiv.org/abs/2503.01533  
   - **Key Takeaways:** Post-observations synthesis by the DPAC Executive Chair. Confirms science observations ended **15 January 2025** (~2.5 billion sources over 10.5 years). Details the **GaiaUnlimited** empirical selection function ($M_{10}$ parameter calibrated against DECaPS and HST globular clusters), RUWE binary selection thresholds, and the leap from DR3 (34 mo) → DR4 (66 mo, full epoch time series, thousands of exoplanets) → DR5 (126 mo / 10.5 yr, ~23× larger volume for fixed proper-motion precision, internal dwarf-galaxy kinematics to ~100 kpc, gravitational-wave limits at $< 1\text{–}2\text{ nHz}$).

4. **[2509.10883] Michael Perryman (2025) — *Space Astrometry with Gaia: Advances in Understanding our Galaxy*** (271 pp monograph)  
   - **Drive:** [2509.10883_Perryman_2025_Space_Astrometry_with_Gaia_Review.pdf](https://drive.google.com/file/d/1NawvcXktp4qBKAcZ0FA2EJt9Ayoc8Trj/view) | **arXiv:** https://arxiv.org/abs/2509.10883  
   - **Key Takeaways:** Encyclopedic 271-page reference written by the former ESA Gaia Project Scientist. Covers historical astrometry & Hipparcos, satellite optics & CCD windows, AGIS mathematical formulation, relativistic light deflection (Sun/Jupiter), perspective acceleration & Galactic aberration, Solar System asteroid orbits/masses/spectra, white dwarf crystallization & DA/DB bifurcation, black hole binaries (Gaia BH1/BH2/BH3), Milky Way disk/halo/streams/rotation curve, Local Group (LMC/SMC/M31/dSphs), end of operations, DR4/DR5 outlook, and post-Gaia concepts (e.g., GaiaNIR).

---

## 2. DR1, DR2 & EDR3 Core Releases and Calibration (`02_dr1_dr2_edr3/`)

5. **[1609.04172] Gaia Collaboration (Brown et al. 2016) — *Gaia DR1: Summary of the astrometric, photometric, and survey properties***  
   - **Drive:** [1609.04172_Brown_2016_Gaia_DR1_Summary.pdf](https://drive.google.com/file/d/1yaDJBPikLC7nT0jPRu1X7KHvnHlGWzMY/view) | **arXiv:** https://arxiv.org/abs/1609.04172  
   - **Key Takeaways:** First 14 months (J2015.0): 1.14B sources with positions + $G$-band photometry; 2.06M stars with 5-parameter astrometry via the Tycho-Gaia Astrometric Solution (TGAS); 3,194 Cepheids/RR Lyrae light curves.

6. **[1804.09365] Gaia Collaboration (Brown et al. 2018) — *Gaia DR2: Summary of the contents and survey properties***  
   - **Drive:** [1804.09365_Brown_2018_Gaia_DR2_Summary.pdf](https://drive.google.com/file/d/1DjnHJvYCKcu722JEaGs_962VRB7fr3-i/view) | **arXiv:** https://arxiv.org/abs/1804.09365  
   - **Key Takeaways:** 22 months (J2015.5): First self-contained Gaia-only 5-parameter astrometry for 1.33B sources (1.69B total), $G_{\rm BP}/G_{\rm RP}$ photometry (1.38B), 7.22M median RVs, 14,099 asteroids, 550k variable stars, and 557k Gaia-CRF2 QSOs.

7. **[1804.09376] Luri et al. (2018) — *Gaia DR2: Using Gaia Parallaxes***  
   - **Drive:** [1804.09376_Luri_2018_Gaia_DR2_Using_Gaia_Parallaxes.pdf](https://drive.google.com/file/d/1CDMepMRO-bKtBL-lwbAF2eCjl1c6MWez/view) | **arXiv:** https://arxiv.org/abs/1804.09376  
   - **Key Takeaways:** **Mandatory methodology paper for all Gaia users.** Proves why naive $d = 1/\varpi$ inversion produces severe bias and asymmetric/unbounded errors whenever $\sigma_\varpi/\varpi \gtrsim 0.1\text{–}0.2$, why discarding negative parallaxes introduces sample truncation bias, and establishes Bayesian forward-modelling in parallax space (with explicit spatial/luminosity priors and handling of spatial error correlations).

8. **[2012.01533] Gaia Collaboration (Brown et al. 2021) — *Gaia EDR3: Summary of the contents and survey properties***  
   - **Drive:** [2012.01533_Brown_2021_Gaia_EDR3_Summary.pdf](https://drive.google.com/file/d/1EGjgc4h-Q_3BdmudTSrNx8Fzr1VNbJfM/view) | **arXiv:** https://arxiv.org/abs/2012.01533  
   - **Key Takeaways:** 34 months (J2016.0): 1.812B sources total, 1.468B with full astrometry (585M 5-param + 882M 6-param with `pseudocolour`), 1.61M Gaia-CRF3 QSOs. Proper-motion precision improved ~2× over DR2; parallax precision ~30% better; systematics markedly reduced.

9. **[2012.03380] Lindegren et al. (2021) — *Gaia EDR3: The Astrometric Solution***  
   - **Drive:** [2012.03380_Lindegren_2021_Gaia_EDR3_Astrometric_Solution.pdf](https://drive.google.com/file/d/1klqZzc_pcmL7FwS2b5BBsXoTY33twi-J/view) | **arXiv:** https://arxiv.org/abs/2012.03380  
   - **Key Takeaways:** Details the AGIS 3.2 astrometric solution, first use of colour-dependent LSF/PSF calibrations (`nu_eff_used_in_astrometry`), 5-parameter vs 6-parameter solutions, RUWE definition, and angular covariance of systematic errors.

10. **[2012.01742] Lindegren et al. (2021) — *Gaia EDR3: Parallax Bias versus Magnitude, Colour, and Position***  
    - **Drive:** [2012.01742_Lindegren_2021_Gaia_EDR3_Parallax_Bias.pdf](https://drive.google.com/file/d/1Z-7g3mMwzs6Tnt3i_sy_GxoSQH8JZBND/view) | **arXiv:** https://arxiv.org/abs/2012.01742  
    - **Key Takeaways:** Maps the global parallax zero-point offset ($Z_5, Z_6 \approx -17\,\mu\text{as}$ median on QSOs, with complex step changes at $G=11, 13$ from TDI gates and dependence on $\nu_{\rm eff}$ and ecliptic latitude $\beta$) using QSOs, physical wide binaries, and LMC stars. Provides the official `gaiadr3_zeropoint` correction recipe.

11. **[2012.01916] Riello et al. (2021) — *Gaia EDR3: Photometric Content and Validation***  
    - **Drive:** [2012.01916_Riello_2021_Gaia_EDR3_Photometric_Content_Validation.pdf](https://drive.google.com/file/d/1NKfJEXYWlab0VWdejwoyKy4Wzn9cFW45/view) | **arXiv:** https://arxiv.org/abs/2012.01916  
    - **Key Takeaways:** Documents $G, G_{\rm BP}, G_{\rm RP}$ internal/external calibration, the bright-star ($G<13$) and 6-parameter $G$-band magnitude corrections (subsequently applied directly in DR3), and the colour-corrected BP/RP flux excess factor $C^*$ for filtering blended/extended sources.

---

## 3. Gaia DR3 & Focused Product Release (FPR) (`03_dr3_and_fpr/`)

12. **[2208.00211] Gaia Collaboration (Vallenari et al. 2023) — *Gaia DR3: Summary of the content and survey properties***  
    - **Drive:** [2208.00211_Vallenari_2023_Gaia_DR3_Summary.pdf](https://drive.google.com/file/d/1FZKCMGZUe3CuvarTNUyRisE4taIVOKh6/view) | **arXiv:** https://arxiv.org/abs/2208.00211  
    - **Key Takeaways:** Master DR3 overview (34 mo, J2016.0, same astrometry/photometry as EDR3 with $G$-mag fix): 33.8M RVs, 219M BP/RP mean spectra, 1.0M RVS mean spectra, 470M Apsis astrophysical parameters, 1.59B source classifications, 10.5M variables (24 classes), 813k non-single stars, 158k SSOs (60.5k reflectance spectra), 6.6M QSO & 4.8M galaxy candidates, and GAPS (1.26M light curves around M31).

13. **[2206.06143] De Angeli et al. (2023) — *Gaia DR3: Processing and validation of BP/RP low-resolution spectral data***  
    - **Drive:** [2206.06143_DeAngeli_2023_Gaia_DR3_BPRP_Processing_Validation.pdf](https://drive.google.com/file/d/1AKCfRuyfmaZjHHa9hsU_6mdwLGeXz7nc/view) | **arXiv:** https://arxiv.org/abs/2206.06143  
    - **Key Takeaways:** Explains the continuous Hermite-polynomial basis function representation (55 BP + 55 RP coefficients) of the 219M `xp_continuous_mean_spectrum` products, truncation flags, and internal calibration.

14. **[2206.06205] Montegriffo et al. (2023) — *Gaia DR3: External calibration of BP/RP low-resolution spectroscopic data***  
    - **Drive:** [2206.06205_Montegriffo_2023_Gaia_DR3_BPRP_External_Calibration.pdf](https://drive.google.com/file/d/18p3y3XtyXBo0T-McylYmM1UKJ9NIOJ6I/view) | **arXiv:** https://arxiv.org/abs/2206.06205  
    - **Key Takeaways:** Defines the instrument model transforming continuous XP basis coefficients into absolute flux-calibrated sampled spectra and synthetic photometry (`GaiaXPy` / GSPC).

15. **[2206.05902] Katz et al. (2023) — *Gaia DR3: Properties and validation of the radial velocities***  
    - **Drive:** [2206.05902_Katz_2023_Gaia_DR3_Radial_Velocities_Validation.pdf](https://drive.google.com/file/d/1VB6ufnLaP1iJOi2aI_tTIhweW9vHYhmz/view) | **arXiv:** https://arxiv.org/abs/2206.05902  
    - **Key Takeaways:** 33.8M radial velocities ($G_{\rm RVS} \lesssim 14$, $3100 < T_{\rm eff} < 14500\text{ K}$), precision ~1.3 km/s at $G_{\rm RVS}=12$ to ~6.4 km/s at $G_{\rm RVS}=14$, hot-star ($T_{\rm eff}>8500\text{ K}$) systematic trends, and `vbroad` rotational broadening (3.5M stars).

16. **[2206.05864] Creevey et al. (2023) — *Gaia DR3: Astrophysical Parameters Inference System (Apsis) I***  
    - **Drive:** [2206.05864_Creevey_2023_Gaia_DR3_Apsis_I_Overview.pdf](https://drive.google.com/file/d/1S4YtDwj09ZYejTF44i2u66z7XStoL1eV/view) | **arXiv:** https://arxiv.org/abs/2206.05864  
    - **Key Takeaways:** Architecture of the 13 Apsis modules (DSC, GSP-Phot, GSP-Spec, FLAME, MSC, ESP-HS/CS/ELS/UCD, OA, QSOC, UGC, TGE) producing stellar parameters, 13-element RVS chemical abundances (2.5M stars), and all-sky extinction maps.

17. **[2206.05591] Evans et al. (2023) — *Gaia DR3: The Gaia Andromeda Photometric Survey (GAPS)***  
    - **Drive:** [2206.05591_Evans_2023_Gaia_DR3_GAPS_Andromeda_Photometric_Survey.pdf](https://drive.google.com/file/d/1RboU0YYFnpLoZHQQndoebVqQq1oeUQYH/view) | **arXiv:** https://arxiv.org/abs/2206.05591  
    - **Key Takeaways:** Preview of DR4-style all-source epoch photometry: light curves in $G, G_{\rm BP}, G_{\rm RP}$ for all 1,257,319 sources inside a 5.5° radius around M31.

18. **[2206.05595] Arenou et al. (2023) — *Gaia DR3: Stellar Multiplicity, a Teaser for the Hidden Treasure***  
    - **Drive:** [2206.05595_Arenou_2023_Gaia_DR3_Stellar_Multiplicity.pdf](https://drive.google.com/file/d/1c9mbknHs5LpO7cQr60t-UEPSeJPm3fm6/view) | **arXiv:** https://arxiv.org/abs/2206.05595  
    - **Key Takeaways:** 813,687 non-single star solutions (169k astrometric orbits, 187k SB1/SB2 spectroscopic orbits, 87k eclipsing binaries, plus acceleration & VIM solutions); highlights compact object / substellar candidates and Thiele-Innes ↔ Campbell conversions.

19. **[2206.05681] Gaia Collaboration (Bailer-Jones et al. 2023) — *Gaia DR3: The Extragalactic Content***  
    - **Drive:** [2206.05681_BailerJones_2023_Gaia_DR3_Extragalactic_Content.pdf](https://drive.google.com/file/d/1k2RoVcRJCvDtvDcklo0eUwJNzdZwKWNw/view) | **arXiv:** https://arxiv.org/abs/2206.05681  
    - **Key Takeaways:** Characterizes the 6.6M QSO and 4.8M galaxy candidate tables, high-purity subsamples (`purified` ~1.9M QSOs, ~2.9M galaxies), redshift validation, and host-galaxy surface brightness profiles.

20. **[2206.05561] Gaia Collaboration (Tanga et al. 2023) — *Gaia DR3: The Solar System Survey***  
    - **Drive:** [2206.05561_Tanga_2023_Gaia_DR3_Solar_System_Survey.pdf](https://drive.google.com/file/d/11GcudsI-2y8qCB4YaCj1vfUhOnInUia0/view) | **arXiv:** https://arxiv.org/abs/2206.05561  
    - **Key Takeaways:** 158,152 Solar System objects (including 31 planetary satellites), 23.3M CCD astrometric transits with sub-mas AL precision, 154,741 orbital solutions, and 60,518 mean BP/RP asteroid reflectance spectra.

21. **[2206.06416] Eyer et al. (2023) — *Gaia DR3: Summary of the Variability Processing and Analysis***  
    - **Drive:** [2206.06416_Eyer_2023_Gaia_DR3_Variability_Summary.pdf](https://drive.google.com/file/d/1Ur1ZdozezPiPTUvU4tXR8f3PsLJw3esC/view) | **arXiv:** https://arxiv.org/abs/2206.06416  
    - **Key Takeaways:** 10.51M classified variable sources across 24 variability types (9.5M stars + ~1M AGN), including 2.18M eclipsing binaries, 1.72M LPVs, 272k RR Lyrae, 15k Cepheids, 363 microlensing events, and 214 planetary transit candidates.

22. **[2310.06551] Gaia Collaboration (Weingrill et al. 2023) — *Gaia FPR: Half a Million New Sources in ω Centauri***  
    - **Drive:** [2310.06551_Gaia_FPR_2023_Omega_Centauri_SIF_Images.pdf](https://drive.google.com/file/d/1oj8rOMRKbl-sr7fnyChRVjXF7SGRsgbu/view) | **arXiv:** https://arxiv.org/abs/2310.06551  
    - **Key Takeaways:** First public validation of the 2D Service Interface Function (SIF) crowded-field pipeline: recovered 526,587 new sources in the core of $\omega$ Centauri missed by standard on-board windowing — directly previewing DR4's `crowded_field_*` tables.

23. **[2310.06295] Gaia Collaboration (Krone-Martins et al. 2023) — *Gaia FPR: Strongly Lensed Quasars (GravLens)***  
    - **Drive:** [2310.06295_Gaia_FPR_2023_Gravitationally_Lensed_Quasars.pdf](https://drive.google.com/file/d/16dLvxvJa3a3MAPj9VHRSfcorQXluLmeK/view) | **arXiv:** https://arxiv.org/abs/2310.06295  
    - **Key Takeaways:** Analyzed environments of 3,760,032 quasars using DBSCAN clustering on raw transits (0.18″ optical resolution), identifying 4,760,920 multiplet components and 381 high-probability strong gravitational lens candidates.

24. **[2310.06051] Gaia Collaboration (Trabucchi et al. 2023) — *Gaia FPR: Radial Velocity Time Series of Long-Period Variables***  
    - **Drive:** [2310.06051_Gaia_FPR_2023_LPV_Radial_Velocity_TimeSeries.pdf](https://drive.google.com/file/d/1jLz-wRmyAot0ne7vfxDJ2FXirlvIJVX7/view) | **arXiv:** https://arxiv.org/abs/2310.06051  
    - **Key Takeaways:** Published epoch radial velocity time series (mean 24 epochs/star) for 9,614 LPVs ($6 \lesssim G \lesssim 14$; top-quality 6,093 subset) as a preview of DR4's full `rvs_epoch_*` time series.

25. **[2310.06175] Gaia Collaboration (Schultheis et al. 2023) — *Gaia FPR: Spatial Distribution of Two Diffuse Interstellar Bands***  
    - **Drive:** [2310.06175_Gaia_FPR_2023_Diffuse_Interstellar_Bands.pdf](https://drive.google.com/file/d/1lp_oG748-uzU2Wts827x9tgkMburq0Tv/view) | **arXiv:** https://arxiv.org/abs/2310.06175  
    - **Key Takeaways:** Stacked ~6M RVS target spectra ($|b| < 65^\circ$) against 160k high-latitude reference spectra to map the 862.1 nm and 864.8 nm DIBs across a 3D Galactic voxel grid (HEALPix level 5 × 29 distance bins).

26. **[2310.14699] Gaia Collaboration (David et al. 2023) — *Gaia FPR: Asteroid Orbital Solutions (66 Months)***  
    - **Drive:** [2310.14699_Gaia_FPR_2023_Asteroid_Orbital_Solutions.pdf](https://drive.google.com/file/d/1Y_EdY9GLv4hiM01EtNNeDTGqlcFmMM6a/view) | **arXiv:** https://arxiv.org/abs/2310.14699  
    - **Key Takeaways:** Released 66-month epoch astrometry (same baseline as DR4!) and dramatically improved orbits for 156,823 asteroids, achieving ~20× higher orbital precision than DR3.

---

## 4. Gaia DR4 Pre-release, Processing & Community Benchmark Papers (`04_dr4_and_prerelease/`)

27. **[2404.10486] Gaia Collaboration (Panuzzo et al. 2024) — *Discovery of a Dormant 33 $M_\odot$ Black Hole in Pre-release Gaia Astrometry (Gaia BH3)***  
    - **Drive:** [2404.10486_Panuzzo_2024_Gaia_BH3_33Msun_BlackHole_DR4_Prerelease.pdf](https://drive.google.com/file/d/1n-fCZ0Z5cDYaCMVbCcr9BEXqqn1db9zz/view) | **arXiv:** https://arxiv.org/abs/2404.10486  
    - **Key Takeaways:** First Gaia DR4 collaboration paper! Discovered during DR4 NSS validation: a $32.70 \pm 0.82\,M_\odot$ dormant black hole in an 11.6-year wide binary at 590 pc (`source_id = 4318465066420528000`, included in the DR4 pre-release epoch astrometry XML!), independently confirmed by Gaia RVs. Its companion is a very metal-poor halo giant belonging to the disrupted globular cluster stream ED-2 — confirming that high-mass stellar-origin BHs (like LIGO/Virgo sources) form from metal-poor progenitors.

28. **[2310.03562] Harrison et al. (2023) — *SEAPipe: The Source Environment Analysis Pipeline***  
    - **Drive:** [2310.03562_Harrison_2023_SEAPipe_Source_Environment_Analysis_DR4.pdf](https://drive.google.com/file/d/18PVgiSPAvN2p9kbIHVhZoNJIPt8pYHrS/view) | **arXiv:** https://arxiv.org/abs/2310.03562  
    - **Key Takeaways:** Describes the DR4 SEAPipe pipeline that stacks 1D multi-transit window data into 2D reconstructed images, subtracts the central primary PSF (`residual_image`, 7.04M images in DR4), and detects faint nearby secondary companions missed on-board (`gaia_source_environment`, 217.2M sources in DR4).

29. **[2602.20906] Rowell et al. (2026) — *Gaia DR4: Modelling of Drift-Scan Related Effects in Gaia's Point Spread Function*** (A&A 708, A174)  
    - **Drive:** [2602.20906_Gaia_DR4_2026_DriftScan_PSF_Modelling.pdf](https://drive.google.com/file/d/1tzhcNQOGmEO96Gc8Dh-HQ-g4L2qaD9lM/view) | **arXiv:** https://arxiv.org/abs/2602.20906  
    - **Key Takeaways:** Deployed directly in DR4 cyclic processing. Analytically models along-scan and across-scan drift-scan smearing plus empirical colour & within-CCD spatial response variations, yielding major astrometric & photometric residual reductions especially at $G = 11\text{–}13$ (TDI-gate regime).

30. **[2605.23388] Jamal et al. (2026) — *Performance Analysis of Extragalactic Classifications in Gaia DR4*** (A&A 711, A62)  
    - **Drive:** [2605.23388_Gaia_DR4_2026_Extragalactic_Classifications_Performance.pdf](https://drive.google.com/file/d/134oUnf2JKO7wKqR9I7dXR_uZ1YdtB1Y9/view) | **arXiv:** https://arxiv.org/abs/2605.23388  
    - **Key Takeaways:** Benchmarks DR4's Discrete Source Classifier (`ap_class` & new `ap_class_ir` combining Gaia + CatWISE2020 mid-IR photometry). At $G < 20$, best classifiers reach $\ge 88\%$ completeness and $\ge 96\%$ purity for QSOs/galaxies; adding CatWISE boosts $G > 20$ completeness by +9 to +29 percentage points. Purity-focused combinations yield ~2M QSOs and ~1.3M galaxies.

31. **[2607.00264] Creevey et al. (2026) — *Stellar Masses and Ages in Gaia DR4 from FLAME***  
    - **Drive:** [2607.00264_Gaia_DR4_2026_FLAME_Stellar_Masses_Ages.pdf](https://drive.google.com/file/d/1JlbrJboS7DKquxb0KXRpmiKhqPrZ0kx1/view) | **arXiv:** https://arxiv.org/abs/2607.00264  
    - **Key Takeaways:** Documents DR4 FLAME (analytical $L, R, \Delta v_{\rm grav}$ + classical/Bayesian stellar evolution inference) covering **~500 million stars** (up from 128M in DR3!). Relative age uncertainties are 20–40% for solar-like stars and 10–20% for giants; warns that giant masses/ages remain strongly sensitive to input atmospheric parameters ($T_{\rm eff}, \text{[M/H]}$).

32. **[2611.06915] Yahalomi et al. (Nov 2026) — *Preparing for the Gaia DR4 Epochalypse: Simulated Epoch Astrometry for Substellar Companion Orbit-Modeling Benchmarks***  
    - **Drive:** [2611.06915_Gaia_DR4_2026_Epochalypse_Simulated_Epoch_Astrometry.pdf](https://drive.google.com/file/d/1S1x6wgvPyJCtZHqF4Rj-6QODKGeMXGW3/view) | **arXiv:** https://arxiv.org/abs/2611.06915  
    - **Key Takeaways:** Community benchmark published 4 weeks before DR4 launch: simulates 15.12M injected 0-, 1-, and 2-companion systems ($1\,M_{\rm Mars}$–$80\,M_{\rm Jup}$, 0.03–100 au) onto 5.04M stars within 500 pc. Crucial strategic finding: **detection and period localization decouple beyond the 5.5-yr DR4 baseline** — systems showing significant astrometric curvature without fully constrained periods/masses will vastly outnumber fully characterizable orbits, making joint RV/imaging follow-up and careful priors essential.
