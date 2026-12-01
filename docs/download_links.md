# ESA Gaia Official Download Pages, Archives & Endpoints

> **Recon Policy:** Full Gaia bulk catalogues range from **~10 TB (Gaia DR3)** to **~418 TB (Gaia DR4)**. Do **not** blindly mirror full bulk tables unless targeting a specific sky/HEALPix slice or compact table. Use TAP/ADQL queries or selective CDN77 HEALPix downloads below.

---

## 1. Primary Archives & Live TAP/ADQL Endpoints

| Service | Web Portal | TAP Base URL | Status (as of 1 Dec 2026) |
| :--- | :--- | :--- | :--- |
| **ESA Gaia Science Archive (Primary Legacy Archive)** | https://gea.esac.esa.int/archive/ | `https://gea.esac.esa.int/tap-server/tap` | Temporarily offline in **Gaia DR4 deployment freeze** ahead of 2 Dec 2026 launch |
| **AIP Partner Data Centre (Potsdam, Germany)** | https://gaia.aip.de/ | `https://gaia.aip.de/tap` | **Live** (DR1, DR2, EDR3, DR3, FPR) |
| **ARI Partner Data Centre (Heidelberg, Germany)** | https://gaia.ari.uni-heidelberg.de/ | `https://gaia.ari.uni-heidelberg.de/tap` | **Live** (DR1, DR2, EDR3, DR3, FPR) |
| **CDS VizieR Partner Data Centre (Strasbourg, France)** | https://vizier.cds.unistra.fr/ | `https://tapvizier.cds.unistra.fr/TAPVizieR/tap` | **Live** (Catalogue `I/355/gaiadr3`, etc.) |
| **ASI SSDC Partner Data Centre (Italy)** | https://gaia.ssdc.asi.it/ | `https://gaia.ssdc.asi.it/` | Partner Data Centre |
| **Flatiron Institute CCA (New York, USA)** | https://gaia.flatironinstitute.org/ | Partner mirror (bulk & science hub) | Partner Data Centre |

### Affiliate Data Centres (Public Web Access)
- **Observatoire de Paris-Meudon / GEPI (France):** https://www.cosmos.esa.int/web/gaia/data-access#AffiliateDataCentres
- **NAOJ (Japan)**, **PIC Barcelona (Spain)**, **Kapteyn Astronomical Institute (Netherlands)**, **STScI (USA)**

---

## 2. Official ESA Bulk Download Repository (CDN77)

All bulk tables are distributed as gzipped Enhanced CSV (`.csv.gz` ECSV) partitioned by HEALPix source-ID ranges.
- **Root File Browser:** https://cdn.gea.esac.esa.int/Gaia/
- **Underlying S3-Compatible Listing API:** `https://gaia.eu-1.cdn77-storage.com/?prefix=Gaia/&delimiter=/`
- **Programmatic Inspection (no huge downloads):** Run `python3 scripts/list_cdn_bulk.py --prefix Gaia/gdr3/`

### Release Bulk Download Directories

| Release | Browse URL | Total Bulk Size | Key Subdirectories |
| :--- | :--- | :--- | :--- |
| **Gaia DR1** | https://cdn.gea.esac.esa.int/?prefix=Gaia/gdr1/ | ~550 GB | `gaia_source/`, `tgas_source/` |
| **Gaia DR2** | https://cdn.gea.esac.esa.int/?prefix=Gaia/gdr2/ | ~1.3 TB | `gaia_source/`, `gaia_source_with_rv/`, `light_curves/`, `ruwe/`, `sso_*`, `vari_*` |
| **Gaia EDR3** | https://cdn.gea.esac.esa.int/?prefix=Gaia/gedr3/ | ~1.3 TB | `gaia_source/`, `cross_match/`, `auxiliary/`, `simulation/`, `ECSV_headers/` |
| **Gaia DR3** | https://cdn.gea.esac.esa.int/?prefix=Gaia/gdr3/ | **~10 TB** (SI) | `gaia_source/` (757 GB), `Spectroscopy/` (`xp_continuous_mean_spectrum` 3.7 TB, `rvs_mean_spectrum` 21 GB), `Astrophysical_parameters/` (`mcmc_samples_gsp_phot` 3.3 TB, `astrophysical_parameters` 258 GB), `Photometry/` (`epoch_photometry` 74 GB), `Non-single_stars/`, `Variability/`, `Extra-galactic/`, `Solar_system/`, `Performance_verification/` |
| **Gaia FPR** | https://cdn.gea.esac.esa.int/?prefix=Gaia/gfpr/ | ~Tens of GB | `Crowded_fields/` (ω Cen), `Extra-galactic/` (GravLens), `Solar_system/`, `Spectroscopy/` (DIBs), `Variability/` (LPV RVs) |
| **Gaia DR4** *(scheduled 2 Dec 2026)* | https://cdn.gea.esac.esa.int/?prefix=Gaia/gdr4/ *(expected on launch)* | **~417.7 TB** (117 tables) | Epoch data (`xp_epoch_spectrum` 119 TB, `epoch_image` 113 TB, `epoch_astrometry` 62 TB, `rvs_epoch_spectrum` 49 TB, `epoch_photometry_ccd` 23 TB), plus `gaia_source` (586 GB), `all_source_*` (~1.4 TB) |

> Full per-table DR3 sizes are saved in [`gaia_dr3_catalogue_sizes.txt`](gaia_dr3_catalogue_sizes.txt), full DR4 expected sizes (all 117 tables) in [`gaia_dr4_expected_tables.csv`](gaia_dr4_expected_tables.csv), and the complete machine-readable CDN77 link tree in [`gaia_cdn_bulk_index.json`](gaia_cdn_bulk_index.json).

---

## 3. Gaia DR4 Pre-release, Documentation & Auxiliary Files (Already Archived in Drive)

All compact, high-value files below have **already been downloaded and uploaded** to the project Google Drive folder `gaia/` ([Drive Folder](https://drive.google.com/drive/folders/1jRvL_CzT1Z1hBZQzFEGC1eZWU9jjz3IJ)):

| Resource | Official Source URL | Local/Drive Status |
| :--- | :--- | :--- |
| **Gaia DR4 Draft Data Model (1,231 pp PDF)** | https://anonftp.cosmos.esa.int/pub/GAIA_PUBLIC_DATA/Gaia_DR4/dr4-prerelease/gaia-dr4-prerelease-draft-data-model_2026-06-26.zip | Stored in Drive `docs_and_datamodels/` (both ZIP and extracted PDF) |
| **Gaia DR4 Pre-release Epoch Astrometry (12 sources VOTable XML)** | https://anonftp.cosmos.esa.int/pub/GAIA_PUBLIC_DATA/Gaia_DR4/dr4-prerelease/gaia-dr4-prerelease-epoch-astrometry_2026-06-26.zip | Stored in Drive `prerelease_and_auxiliary/` (both ZIP and extracted XML) |
| **Gaia DR3 Preliminary Data Model PDF** | https://www.cosmos.esa.int/documents/29201/5432054/DraftDataModel-DR3.pdf/d2049ffb-2cea-2581-4b66-2ea859686018 | Stored in Drive `docs_and_datamodels/` |
| **Gaia (E)DR3 Passbands & Zeropoints** | https://www.cosmos.esa.int/web/gaia/edr3-passbands | Stored in Drive `prerelease_and_auxiliary/` |
| **Gaia DR3 RUWE Auxiliary Lookup Tables** | https://www.cosmos.esa.int/web/gaia/dr3-auxiliary-data | Stored in Drive `prerelease_and_auxiliary/` |
| **ESA Gaia DR4 Content & Overview Pages** | https://www.cosmos.esa.int/web/gaia/dr4 & https://www.cosmos.esa.int/web/gaia/data-release-4 | Scraped to [`gaia_dr4_expected_tables.csv`](gaia_dr4_expected_tables.csv) & [`gaia_dr4_pv_and_supp_tables.csv`](gaia_dr4_pv_and_supp_tables.csv) |
| **ESA Gaia DR4 Papers List (87 papers)** | https://www.cosmos.esa.int/web/gaia/dr4-papers | Scraped to [`gaia_dr4_papers.csv`](gaia_dr4_papers.csv) |
| **ESA Gaia Online Documentation Portals** | DR3: https://gea.esac.esa.int/archive/documentation/GDR3/ <br> FPR: https://gea.esac.esa.int/archive/documentation/FPR/ <br> DR4 *(live on launch)*: https://www.cosmos.esa.int/web/gaia/dr4-papers | Online portals (check after 2 Dec 2026 DR4 cutover) |

---

## 4. Official ESA/DPAC & Community Software Repositories

| Tool / Package | Repository / Docs URL | Purpose |
| :--- | :--- | :--- |
| **`astroquery.gaia`** | https://docs.astropy.org/projects/astroquery/en/latest/gaia/gaia.html | Official Python TAP+ & DataLink client for the ESA Gaia Archive |
| **`gaiasupdate`** *(DR4)* | https://github.com/esa/gaia-supdate & https://esa.github.io/gaia-supdate/ | Refit astrometric source parameters from Gaia DR4 `epoch_astrometry` time series |
| **`gaia-jupyter-notebooks`** | https://github.com/esa/gaia-jupyter-notebooks (incl. `data-release-4-tutorials/`) | Official ESA Jupyter tutorials for DR3 DataLink & DR4 epoch astrometry |
| **`gaia-bhthree`** | https://github.com/esa/gaia-bhthree/tree/gaia-dr4-prerelease | ESA Gaia BH3 & DR4 pre-release astrometry analysis notebooks |
| **`GaiaXPy`** | https://github.com/gaia-dpci/GaiaXPy | Official DPAC package for BP/RP (`XP`) continuous spectra calibration & synthetic photometry |
| **`PyGaia`** | https://github.com/agabrown/PyGaia | Official astrometric/photometric/spectroscopic error models (DR3/DR4/DR5) & coordinate transforms |
| **`gaiaunlimited`** | https://github.com/gaia-unlimited/gaiaunlimited | Empirical & statistical Gaia survey selection functions (DR3 & DR4) |
| **`gaiadr3_zeropoint`** | https://gitlab.com/icc-ub/public/gaiadr3_zeropoint | Lindegren et al. (2021) parallax zero-point bias correction (`zpt`) |
| **`gaiaedr3-flux-excess-correction`** | https://github.com/agabrown/gaiaedr3-flux-excess-correction | Riello et al. (2021) corrected BP/RP flux excess factor `C*` |
| **`astrometry-inference-tutorials`** | https://github.com/agabrown/astrometry-inference-tutorials | Luri et al. (2018) Bayesian distance inference from noisy parallaxes |
| **Gaia Sky** | https://www.cosmos.esa.int/web/gaia/gaia-sky | Real-time 3D interactive Milky Way visualization engine |
| **Gaia Photometric Science Alerts** | https://gsaweb.ast.cam.ac.uk/alerts/home | Near-real-time transient / microlensing / supernova alerts |
