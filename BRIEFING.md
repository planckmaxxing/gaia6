# ESA Gaia Mission & Datasets — Reconnaissance Briefing

**Date of Recon:** 1 December 2026  
**Mission Phase:** Post-Operations (Spacecraft passivated 27 March 2025; DPAC data production active through DR5 $\ge$ 2030)  
**Imminent Milestone:** **Gaia Data Release 4 (Gaia DR4)** scheduled for **2 December 2026** (ESA Gaia Science Archive currently in DR4 deployment freeze; Partner Data Centres AIP/ARI/CDS & ESA CDN77 are live)  
**Google Drive Resource Vault:** [`gaia/`](https://drive.google.com/drive/folders/1jRvL_CzT1Z1hBZQzFEGC1eZWU9jjz3IJ) (45+ archived papers, data models, pre-release datasets, auxiliary calibrations, and schemas; ~305 MB stored out of 5 TB quota)

---

## 1. Executive Summary

**Gaia** (Global Astrometric Interferometer for Astrophysics, ESA Horizon 2000+ Cornerstone Mission, successor to Hipparcos) is the European Space Agency's flagship all-sky space astrometry, photometry, and spectroscopy observatory. Launched on **19 December 2013** into a Lissajous orbit around the Sun–Earth **L2** Lagrange point, Gaia continuously scanned the celestial sphere for **10.5 years (126 months)** until routine science observations ended on **15 January 2025** (last targeted observation 10 January 2025), followed by technology tests, transfer to a heliocentric retirement orbit, and final passivation on **27 March 2025**. The mission formally entered ESA's post-operations phase on **1 July 2025**.

Although the spacecraft is dark, **most of Gaia's scientific data are only now entering public release**:
- **Gaia DR3** (June 2022) covered only the first **34 months** (~27% of the collected mission) and totaled **~10 TB**.
- **Gaia DR4** (**2 December 2026**) covers the first **66 months (5.5 years)**, expands to **~2.79 billion total processed sources** (~2.00 billion in consolidated `gaia_source`), introduces **117 core archive tables + 27 performance verification & supplementary tables**, and explodes in size to **~417.7 TB** (>40× DR3) by publishing **all lower-level epoch time series** (astrometry, CCD images, photometry, BP/RP spectra, and RVS spectra) alongside an exoplanet candidate catalogue, dormant black holes, and 2D PSF-subtracted residual images.
- **Gaia DR5** (**not before end of 2030**) will process the complete **10.5-year (126-month)** legacy dataset, shrinking proper-motion uncertainties by another ~2× relative to DR4 (expanding the volume probed at fixed proper-motion precision by **~23×** vs DR3/DR4 baselines).

---

## 2. Spacecraft, Payload & Measurement Principles

*Primary sources: Gaia Collaboration (Prusti et al. 2016, `1609.04153`), Perryman (2025, `2509.10883`), ESA Cosmos.*

### 2.1 Mission & Orbit Parameters
| Parameter | Specification |
| :--- | :--- |
| **Launch** | 19 December 2013, 09:12:19 UTC, Soyuz ST-B / Fregat-MT (flight VS06), Kourou |
| **Operational Orbit** | Lissajous orbit around Sun–Earth L2 (~1.5 million km from Earth; arrived 8 Jan 2014) |
| **Prime Contractor** | Airbus Defence & Space (PLM Toulouse, M-SVM Friedrichshafen, E-SVM Stevenage) |
| **Thermal Shield** | 10.2 m deployable sunshield (keeps optical bench at ~110 K / $-163^\circ\text{C}$; carries solar arrays) |
| **End of Science Ops** | 15 January 2025 (126 months / 10.5 years of science telemetry; ~3 trillion observations) |
| **Passivation** | 27 March 2025 (placed into heliocentric disposal orbit; post-ops began 1 July 2025) |

### 2.2 Dual-Telescope Optics & Global Astrometry
Gaia performs **absolute global astrometry** rather than differential narrow-field astrometry:
- **Two identical telescopes** with $1.45 \times 0.50\text{ m}$ silicon-carbide primary mirrors and $35\text{ m}$ effective focal length view two fields of view (FoVs) separated by a rigid **basic angle of $106.5^\circ$**, combined onto a **single shared focal plane**.
- Measuring simultaneous crossing times of stars separated by $106.5^\circ$ locks the entire celestial sphere into a rigid global network, directly measuring **absolute parallaxes** without relying on local background stars.
- A dedicated on-board laser interferometer, the **Basic-Angle Monitor (BAM)**, continuously tracks micro-arcsecond thermal/spin-synchronous variations in the $106.5^\circ$ basic angle (published for the first time in DR4 as `bam_observation`, 2.3 TB).

### 2.3 Scanning Law
- **Spin period:** 6 hours ($60''\text{/s}$ scan rate; great-circle strip $\sim 0.7^\circ$ wide).
- **Precession:** Spin axis maintains a constant **$45^\circ$ solar aspect angle** while precessing around the Sun direction with a **63.12-day period** (producing a cycloid-like sky coverage).
- **Cadence:** Every sky location is scanned ~12 times/year (~70 FoV transits over 5 years, ~140 over 10.5 years; ~9 astrometric CCD crossings per FoV transit).

### 2.4 Gigapixel Focal Plane (106 CCDs, ~938 Megapixels)
The $1.0 \times 0.5\text{ m}$ focal plane houses **106 custom CCDs** ($4500 \times 1966$ pixels each; $10\,\mu\text{m} \times 30\,\mu\text{m}$ pixels corresponding to $59\text{ mas}$ along-scan [AL] × $177\text{ mas}$ across-scan [AC]), operated in **Time-Delayed Integration (TDI)** drift-scan mode with **12 TDI gates** to shorten exposure time and prevent saturation for bright stars ($G < 12$):

1. **Sky Mapper (SM — 14 CCDs):** Autonomous on-board detection of point-like sources down to $G \approx 20.7$ (handling densities up to ~750,000 stars/deg$^2$); distinguishes FoV 1 vs FoV 2 and assigns small readout windows.
2. **Astrometric Field (AF — 62 CCDs):** White-light $G$-band ($330\text{–}1050\text{ nm}$); measures high-precision 1D along-scan centroid transit times and broad-band $G$ fluxes.
3. **Blue & Red Photometers (BP/RP — 7 + 7 = 14 CCDs):** Low-resolution fused-silica prism spectrophotometers covering **BP** ($330\text{–}680\text{ nm}$, dispersion $3\text{–}27\text{ nm/pix}$) and **RP** ($640\text{–}1050\text{ nm}$, dispersion $7\text{–}15\text{ nm/pix}$). Essential both for chromatic PSF calibration and astrophysical characterization (`XP` spectra).
4. **Radial Velocity Spectrometer (RVS — 12 CCDs):** High-resolution ($R \approx 11{,}500$) near-IR integral-field grating spectrograph around the **Ca II triplet ($845\text{–}872\text{ nm}$)** down to $G_{\rm RVS} \approx 16$ (handling up to ~35,000 stars/deg$^2$). Measures Doppler radial velocities, rotational broadening (`vbroad`), stellar parameters, chemical abundances, and Diffuse Interstellar Bands (DIBs at 862.1 & 864.8 nm).
5. **Metrology (BAM — 2 CCDs; WFS — 2 CCDs):** Basic-Angle Monitor & Wavefront Sensors for real-time optical alignment monitoring.

---

## 3. Data Processing Architecture (DPAC)

Raw telemetry is downlinked to ESA's deep-space stations and processed by the pan-European **Data Processing and Analysis Consortium (DPAC)** (~450+ scientists/engineers across >20 countries), organized into **9 Coordination Units (CUs)** operating across 6 Data Processing Centres (ESAC Madrid, CNES Toulouse, IoA Cambridge, UB/CESCA Barcelona, OATO Turin, Geneva):

```mermaid
flowchart LR
    SC["Gaia Spacecraft (L2 Telemetry)"] --> CU1["CU1: System Architecture"]
    CU2["CU2: Simulations (GOG/GUMS)"] -.-> CU3
    CU1 --> CU3["CU3: Core Astrometry (AGIS / BAM / Crowded Fields)"]
    CU3 --> CU4["CU4: Object Processing (NSS / Exoplanets / SSO / Ext. Objects)"]
    CU3 --> CU5["CU5: Photometry & BP/RP XP Spectra"]
    CU3 --> CU6["CU6: RVS Spectroscopy & Radial Velocities"]
    CU5 --> CU7["CU7: Variability (VariPipe)"]
    CU5 --> CU8["CU8: Astrophysical Parameters (Apsis / FLAME / DSC)"]
    CU6 --> CU8
    CU3 --> CU9["CU9: Validation & Gaia Archive (ESDC + Partner DCs)"]
    CU4 --> CU9
    CU5 --> CU9
    CU6 --> CU9
    CU7 --> CU9
    CU8 --> CU9
```

At the mathematical heart of CU3 sits **AGIS (Astrometric Global Iterative Solution)**, which jointly solves for billions of source astrometric parameters ($\alpha, \delta, \varpi, \mu_{\alpha*}, \mu_\delta$), continuous spacecraft attitude splines, geometric/chromatic CCD calibrations, and global relativistic parameters (PPN $\gamma$, Galactic aberration).

---

## 4. Complete Data Release Evolution (DR1 → DR5)

| Release | Release Date | Data Span | Ref. Epoch | Total Sources | Full Astrometry (5p/6p) | Radial Velocities | Spectra (`XP` / `RVS`) | Archive Size | Headline Additions |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **DR1** | 14 Sep 2016 | 14 mo | J2015.0 | 1.14B | 2.06M (TGAS) | — | — | ~550 GB | First $G$ photometry + positions; TGAS Hipparcos/Tycho-2 astrometry; 3,194 Cepheids/RRL |
| **DR2** | 25 Apr 2018 | 22 mo | J2015.5 | 1.69B | 1.33B | 7.22M | — | ~1.3 TB | First Gaia-only 5p astrometry, $G_{\rm BP}/G_{\rm RP}$, 550k variables, 14k asteroids, Gaia-CRF2 (557k QSOs) |
| **EDR3** | 3 Dec 2020 | 34 mo | J2016.0 | 1.81B | 1.47B (585M 5p + 882M 6p) | *(DR2 copied)* | — | ~1.3 TB | ~2× better proper motions, ~30% better parallaxes, colour-dependent LSF/PSF, Gaia-CRF3 (1.61M QSOs) |
| **DR3** | 13 Jun 2022 | 34 mo | J2016.0 | 1.81B | 1.47B *(same as EDR3)* | 33.81M | 219.2M XP / 1.00M RVS | **~10 TB** | First mean XP & RVS spectra, 470M Apsis params, 1.59B classifications, 10.5M variables, 814k NSS, 158k SSOs, GAPS (1.26M M31 light curves) |
| **FPR** | 10 Oct 2023 | 34–66 mo | J2016.0+ | Focused | +526,587 in $\omega$ Cen | 9,614 LPV time series | 6M stacked ISM DIBs | Tens of GB | 5 targeted previews: $\omega$ Cen SIF crowded-field catalog, 381 GravLens QSOs, LPV RV time series, 862.1/864.8 nm DIB maps, 156.8k 66-mo asteroid orbits |
| **DR4** | **2 Dec 2026** | **66 mo (5.5 yr)** | **J2017.5** | **2.79B** (2.00B in `gaia_source`) | **~2.79B** (`all_source_astrometry`) | **312.2M** (`all_source_rvs`) | **1.82B XP mean / 250M RVS mean + ALL epoch spectra** | **~417.7 TB** | **All epoch time series** (astrometry, images, photometry, XP, RVS), consolidated best-model `gaia_source`, 5.9M two-body orbits, exoplanet catalogue, dormant BHs, 7M `residual_image`s, 49/51 brightest stars |
| **DR5** | $\ge$ End of 2030 | **126 mo (10.5 yr)** | ~J2019.8 | ~2.5–3B+ | Complete legacy | ~150M–350M+ | Full 10.5-yr epoch & mean | PB-scale | Complete Gaia Legacy Archive; ~2× better PMs vs DR4 (~23× volume gain), $\le 1\,\mu\text{as}$ systematic floor goal, $0.1''$ double-star resolution, $<1\text{–}2\text{ nHz}$ GW limits |

---

## 5. Deep Dive: Gaia Data Release 4 (2 December 2026)

*Primary sources: ESA Gaia DR4 Content Table (14 Sep 2026), Draft Gaia DR4 Data Model PDF (1,231 pp, May 2026), DR4 Pre-release Epoch Astrometry XML (June 2026), and 2024–2026 DR4 arXiv papers.*

### 5.1 Architectural Paradigm Shifts from DR3 → DR4
1. **40× Volume Explosion (10 TB → 417.7 TB):** Across **117 core archive tables** (96 TAP, 21 DataLink; **62 brand-new product types**) plus **27 Performance Verification & supplementary tables** (144 tables total). Almost the entire volume comes from **Data Level 1 (pixel/image)** and **Data Level 2 (epoch time-series)** products served via **DataLink**.
2. **Consolidated `gaia_source` vs. Complete `all_source_*` Tables:**
   - Unlike DR1–DR3 (where `gaia_source` forced a single-star model on every object), DR4's **`gaia_source`** (**2,000,033,276 rows, 586 GB**) is a high-quality consolidated catalogue where parameters come from the **best-suited model** (e.g., binary-star model instead of single-star when appropriate!).
   - Every processed source (**2,793,009,568 sources**) is published in four dedicated pipeline tables: `all_source_astrometry` (610 GB), `all_source_photometry` (755 GB), `all_source_flags` (44 GB), and `all_source_rvs` (312.2M rows, 28 GB), linked via `all_source_match` (219.6M rows) to `gaia_source_environment` (SEAPipe, 217.2M rows) and `crowded_field_source` (19.7M rows).
3. **Full Multi-Modal Time Series ("From Still to Film"):**
   - **Largest DR4 tables:**

| Table Name | Data Level | Protocol | Rows / Records | Volume | Description |
| :--- | :--- | :--- | ---: | ---: | :--- |
| `xp_epoch_spectrum` | DL2 | DataLink | 121,070,897,406 | **119 TB** | Transit-level BP/RP epoch spectra |
| `epoch_image` | DL1 | DataLink | 129,754,155,338 | **113 TB** | Pre-processed, sky-projected individual CCD pixel samples |
| `epoch_astrometry` | DL2 | DataLink | 129,625,750,708 | **62 TB** | Individual AL/AC astrometric transit measurements (37 fields) |
| `rvs_epoch_spectrum` | DL2 | DataLink | 6,910,785,949 | **49 TB** | Barycentric normalized FoV-transit RVS spectra |
| `epoch_photometry_ccd` | DL2 | DataLink | 121,845,163,512 | **23 TB** | CCD-transit level $G$-band photometry time series |
| `xp_continuous_mean_spectrum` | DL3 | DataLink | 1,824,229,813 | **22 TB** | Mean BP/RP spectra (8.3× DR3!) |
| `mcmc_samples_gsp_phot` | DL4 | DataLink | 998,981,564 | **9.3 TB** | GSP-Phot MCMC posterior samples |
| `epoch_photometry` | DL2 | DataLink | 121,845,163,512 | **7.2 TB** | FoV-transit light curves in $G, G_{\rm BP}, G_{\rm RP}$ |
| `bam_observation` | DL1 | TAP | 14,611,182 | **2.3 TB** | On-board Basic-Angle Monitor interferometer data |
| `onboard_detection_af_xp` | DL1 | TAP | 154,760,472,468 | **1.9 TB** | Sky Mapper on-board detection logs (AF/XP) |
| `rvs_mean_spectrum` | DL3 | DataLink | 250,022,127 | **1.8 TB** | Rest-frame normalized mean RVS spectra (**250× DR3!**) |
| `xp_epoch_crowding` | DL2 | DataLink | 62,849,341,218 | **1.1 TB** | Treated & untreated BP/RP transit crowding metadata |

4. **Headline New Science Catalogues in DR4:**
   - **Exoplanets & Substellar Companions:** Performance-verification tables `gaia_exoplanet_candidates`, `rv_combined_orbital_solutions`, `rv_constrained_single_systems`, `rv_constrained_multiple_systems`, plus `vari_planetary_transit` (1,007 candidates).
   - **Dormant Black Holes & Multiples:** `bh_two_body_orbit` (building on the pre-release discovery of **Gaia BH3**, $32.70 \pm 0.82\,M_\odot$, 11.6-yr orbit, 590 pc, `2404.10486`), `nss_two_body_orbit` (**5.90M orbits**, >13× DR3!), `nss_resolved_pair` (22.83M physically bound pairs), `nss_acceleration_astro` (3.37M), `nss_multiple_orbits` (16,681 $\ge 3$-body systems), and `nss_masses` (4.32M).
   - **2D Imaging & Crowded Fields:** `residual_image` (7.04M 2D PSF-subtracted multi-transit images around primaries, 346 GB), `gaia_source_environment` (217.2M secondary sources via SEAPipe), `crowded_field_image` (12,314 calibrated FITS images, 584 GB), and `bright_source_astrometry` (49 of the 51 brightest stars in the sky via special observation mode).
   - **Expanded Variability & Spectroscopy:** `vari_summary` (**403.1M sources**), `vari_classifier_result` (315.1M), `vari_rotation_modulation` (18.2M), `vari_eclipsing_binary` (2.39M), `vari_flaring_star` (89k, NEW), `vari_yso` (218k, NEW), `ap_xp` (**1.00B sources**), `ap_rvs` & `ap_chem` (**35.8M sources**, 6.4× DR3), and `spurious_signal` (1.98B sources, diagnosing scan-angle artifacts).

### 5.2 Anatomy of `epoch_astrometry` (Verified from June 2026 Pre-Release VOTable)
The official June 2026 pre-release (`GAIA_DR4_PRERELEASE_EPOCH_ASTROMETRY_RAW.xml`, 12 illustrative sources including **Gaia BH3**, **Gaia-4**, **HD 114762**, and 3 CRF3 QSOs) uses **VOTable 1.4 (`BINARY2` stream)** with `TIMESYS`: `refposition="BARYCENTER"`, `timeorigin="2455197.5"` (JD 2010.0), `timescale="TCB"`, and **37 columns**:
- Core geometry/time arrays (per CCD in a FoV transit): `obs_time_tcb` (ns), `obs_time_bary_corr` (ns), `scan_pos_angle` (deg), `zeta` (deg), `parallax_factor_al`, `parallax_factor_ac`, `colour_factor_al`, `colour_factor_ac`.
- Astrometric measurements: `centroid_pos_al` (mas), `centroid_pos_ac` (mas), `calculated_pos_ac` (mas), `centroid_pos_error_al` (mas), `centroid_pos_error_ac` (mas), `agis_source_excess_noise` (mas), `nu_eff_used_in_astrometry` ($\mu\text{m}^{-1}$).
- Quality & instrument flags: `used_by_agis_al`, `used_by_agis_ac`, `transit_acq_flags`, `transit_proc_flags`, `ccd_proc_flags`, `multipeak`, `blended`, `gates`, `source_dist_to_last_ci` (charge injection distance), `ac_rate`, `sub_pixel_coord`, `mu`.
- ESA provides **`gaiasupdate`** (`https://github.com/esa/gaia-supdate`) specifically to refit source astrometry directly from these `epoch_astrometry` arrays.

> Complete 117-table DR4 inventory: [`docs/gaia_dr4_expected_tables.csv`](docs/gaia_dr4_expected_tables.csv) | 27 PV/supplementary tables: [`docs/gaia_dr4_pv_and_supp_tables.csv`](docs/gaia_dr4_pv_and_supp_tables.csv) | All 87 planned/published DR4 papers: [`docs/gaia_dr4_papers.csv`](docs/gaia_dr4_papers.csv).

---

## 6. Scientific Performance & Critical Caveats ("Gotchas")

### 6.1 Astrometric Precision Scaling Model (ESA Science Performance / `PyGaia`)
Predicted sky-averaged parallax standard error $\sigma_\varpi$ for $3 \le G \le 20.7$:

$$\sigma_\varpi\,[\mu\text{as}] = T_{\rm factor} \cdot \sqrt{40 + 800\,z + 30\,z^2}, \qquad z = \max\!\left[10^{0.4(13-15)},\; 10^{0.4(G-15)}\right]$$

where $T_{\rm factor} = 0.749$ (**DR4**) and $0.527$ (**DR5**).

| $G$ Mag | DR3 Median $\sigma_\varpi$ | DR4 Predicted $\sigma_\varpi$ | DR5 Predicted $\sigma_\varpi$ | Proper-Motion Scaling $\sigma_\mu / \sigma_\varpi$ |
| :--- | ---: | ---: | ---: | :--- |
| **13** | 15–20 $\mu\text{as}$ | 10 $\mu\text{as}$ | 7 $\mu\text{as}$ | **EDR3/DR3:** $0.96\,\sigma_\varpi$ ($\mu\text{as/yr}$) |
| **15** | 20–30 $\mu\text{as}$ | 22 $\mu\text{as}$ | 16 $\mu\text{as}$ | **DR4:** $0.54\,\sigma_\varpi$ ($\mu\text{as/yr}$) |
| **17** | 70 $\mu\text{as}$ | 59 $\mu\text{as}$ | 42 $\mu\text{as}$ | **DR5:** $0.27\,\sigma_\varpi$ ($\mu\text{as/yr}$) |
| **20** | 500 $\mu\text{as}$ | 462 $\mu\text{as}$ | 325 $\mu\text{as}$ | Position $\sigma_0 = 0.75\,\sigma_\varpi$ across all releases |

*Note:* Bright stars ($G < 13$) are governed by TDI-gate calibration systematics rather than photon noise. DR4's new semi-analytic drift-scan PSF model (`2602.20906`) specifically targets residual systematics in the $G = 11\text{–}13$ regime.

### 6.2 Essential Methodological Caveats (from the Papers We Read)
1. **Never Invert Noisy Parallaxes ($d \neq 1/\varpi$):** As shown by Luri et al. (2018, `1804.09376`), inverting $\varpi$ fails catastrophically once $\sigma_\varpi/\varpi \gtrsim 0.1\text{–}0.2$, and cutting $\varpi \le 0$ biases your sample. Always forward-model in parallax space or use Bayesian distance posteriors with physical priors.
2. **Parallax Zero-Point Bias:** In EDR3/DR3, parallaxes carry a systematic negative offset (median $\sim -17\,\mu\text{as}$ for QSOs) varying with $G$, colour ($\nu_{\rm eff}$), ecliptic latitude, and 5p vs 6p solution (Lindegren et al. 2021, `2012.01742`). Always apply `gaiadr3_zeropoint` for DR3 (and watch for the dedicated DR4 parallax-bias paper on 2 Dec 2026!).
3. **RUWE & Unresolved Multiplicity:** `ruwe` (Renormalised Unit Weight Error, nominal clean single-star cut $\text{RUWE} < 1.4$) is sensitive to unresolved binaries and crowding; Castro-Ginard et al. (2024, summarized in `2503.01533`) show the optimal threshold varies with sky position.
4. **BP/RP Flux Excess Factor ($C^*$):** Because BP/RP windows are larger than AF windows, crowded or extended sources suffer background contamination. Use the colour-corrected excess factor $C^*$ (Riello et al. 2021, `2012.01916`) to reject blended photometry.
5. **Non-Persistent `source_id` Across Releases:** Source IDs can split, merge, or change between DR1 → DR2 → DR3 → DR4. **Never join DR3 and DR4 directly on `source_id`**; always use the official **`gaiadr4.dr3_neighbourhood`** table (2.45B rows, 29 GB)!
6. **Selection Function Is Non-Uniform:** Completeness drops in crowded regions (Galactic plane, bulge, globular clusters) and follows the scanning law. Use **`gaiaunlimited`** (Brown 2025, `2503.01533`; calibrated with the empirical $M_{10}$ metric) whenever doing population/density inference.
7. **DR4 Orbit Period-Mass Degeneracy Beyond 5.5 Years:** Yahalomi et al. (Nov 2026, `2611.06915`) demonstrate on 15.1M simulated DR4 systems that astrometric *detection* and *period localization* decouple for periods $> 5.5\text{ yr}$: most astrometrically accelerating stars in DR4 will have detectable curvature without tightly constrained masses unless combined with RVs or direct imaging.
8. **FLAME Masses/Ages for Giants:** Creevey et al. (2026, `2607.00264`) report ~500M stars in DR4 FLAME with 20–40% age uncertainty (solar-like) and 10–20% (giants), noting giant masses/ages are highly sensitive to input atmospheric parameters ($T_{\rm eff}, \text{[M/H]}$).

---

## 7. Papers & Literature Synthesis

We downloaded, verified, and read **32 core arXiv papers** spanning the full mission lifecycle (2016–2026), including **all 6 Gaia DR4 papers already live on arXiv** plus the 271-page Perryman (2025) monograph and all 5 Focused Product Release papers.

- **Detailed per-paper notes & takeaways:** [`docs/papers_reading_notes.md`](docs/papers_reading_notes.md)
- **Full 87-paper DR4 publication manifest (2 summary, 5 collaboration, 15 performance verification, 65 processing papers):** [`docs/gaia_dr4_papers.csv`](docs/gaia_dr4_papers.csv)

---

## 8. Data Access, Download Pages & Starter Code

- **Full Download Pages, TAP Mirrors & Software Directory:** [`docs/download_links.md`](docs/download_links.md)
- **ESA Bulk Download CDN77 Browser:** https://cdn.gea.esac.esa.int/Gaia/ (full release/category URL map in [`docs/gaia_cdn_bulk_index.json`](docs/gaia_cdn_bulk_index.json))
- **Operational Note (1 Dec 2026):** `https://gea.esac.esa.int/archive/` is temporarily in maintenance deployment for **Gaia DR4 (2 Dec 2026)**. Partner Data Centres **AIP (`https://gaia.aip.de/tap`)** and **ARI (`https://gaia.ari.uni-heidelberg.de/tap`)** are live right now for DR1–FPR queries, and their full live TAP table schemas are archived in Drive.
- **Lightweight Recon Scripts in this Repo (`scripts/`):**
  - [`scripts/query_gaia_tap.py`](scripts/query_gaia_tap.py) — stdlib IVOA TAP/ADQL client with ESA/AIP/ARI/CDS mirror selection and DR3/DR4 query templates.
  - [`scripts/list_cdn_bulk.py`](scripts/list_cdn_bulk.py) — inspects ESA CDN77 S3 prefixes & file sizes without downloading multi-GB archives.
  - [`scripts/inspect_dr4_prerelease.py`](scripts/inspect_dr4_prerelease.py) — inspects the June 2026 Gaia DR4 pre-release `epoch_astrometry` VOTable schema & rows.
  - [`scripts/requirements.txt`](scripts/requirements.txt) — curated Python package stack (`astroquery`, `GaiaXPy`, `gaiasupdate`, `PyGaia`, `gaiaunlimited`, `gaiadr3-zeropoint`).

---

## 9. Google Drive Vault Inventory (`gaia/`)

All downloaded papers, official ESA data models, pre-release datasets, auxiliary files, and live TAP schemas (~305 MB total) have been organized and uploaded to the project Google Drive folder **[`gaia/`](https://drive.google.com/drive/folders/1jRvL_CzT1Z1hBZQzFEGC1eZWU9jjz3IJ)**:

| Drive Subfolder | Drive Link | Contents |
| :--- | :--- | :--- |
| **`papers/01_mission_and_reviews/`** | [Open Folder](https://drive.google.com/drive/folders/1QFRGd9tsehlndE6e03EohPQfNWCswYh8) | 4 PDFs (68.6 MB): Prusti 2016 Mission, Salgado 2017 Archive, Brown 2025 10-Yr Review, Perryman 2025 271-pp Monograph |
| **`papers/02_dr1_dr2_edr3/`** | [Open Folder](https://drive.google.com/drive/folders/1HuU1nHz-BdmpzFPGiRsSH3dQzRAi0ZeI) | 7 PDFs (64.3 MB): DR1/DR2/EDR3 summaries, Luri 2018 Parallaxes, Lindegren 2021 Astrometry & Parallax Bias, Riello 2021 Photometry |
| **`papers/03_dr3_and_fpr/`** | [Open Folder](https://drive.google.com/drive/folders/1YH9MjW9xQshjEGrMaK6AsJ2Om8NKjxJt) | 15 PDFs (138.9 MB): DR3 summary + BP/RP + RVS + Apsis + GAPS + Multiplicity + Extragalactic + SSO + Variability + all 5 FPR papers |
| **`papers/04_dr4_and_prerelease/`** | [Open Folder](https://drive.google.com/drive/folders/1KyyflBc8B3yZjA-s62jDFlpUHDFp6DRj) | 6 PDFs (25.1 MB): Gaia BH3, SEAPipe, DR4 Drift-Scan PSF, DR4 Extragalactic DSC, DR4 FLAME Masses/Ages, DR4 Epochalypse |
| **`docs_and_datamodels/`** | [Open Folder](https://drive.google.com/drive/folders/1seRH0wSKnV4iDnq_PpZFWURbvacmFJ_o) | 3 files (6.7 MB): **1,231-page Draft Gaia DR4 Data Model PDF** (+ original ZIP), Gaia DR3 Draft Data Model PDF |
| **`prerelease_and_auxiliary/`** | [Open Folder](https://drive.google.com/drive/folders/1mGaGGeeaWYh3rB3kVZtDECuqzGC9i2uE) | 4 files (2.8 MB): **Gaia DR4 Pre-release 12-source Epoch Astrometry VOTable XML** (+ ZIP), EDR3/DR3 Passbands & Zeropoints, RUWE DR3 tables |
| **`catalogs_and_schemas/`** | [Open Folder](https://drive.google.com/drive/folders/1nJcBZyf8cyEB6Ca7rXP7dulRx-I2AZKG) | 6 files (2.1 MB): DR4 117-table CSV, DR4 27 PV/supp table CSV, DR4 87-paper CSV, CDN77 bulk link tree JSON, live AIP & ARI TAP XML schemas |

*Full file-by-file Drive ID & URL mapping is stored in [`docs/drive_inventory.json`](docs/drive_inventory.json).*
