# gaia6 — ESA Gaia Mission & Datasets Reconnaissance

Reconnaissance repository and resource index for the **European Space Agency (ESA) Gaia mission** (DR1, DR2, EDR3, DR3, FPR, **DR4 launching 2 December 2026**, and DR5 $\ge 2030$).

> **Start here:** Read [**`BRIEFING.md`**](BRIEFING.md) for the full mission, instrument, data-release, DR4 architecture, caveats, and literature synthesis.

---

## Repository Structure

| Path | Description |
| :--- | :--- |
| [`BRIEFING.md`](BRIEFING.md) | **Primary deliverable:** Complete mission & dataset reconnaissance briefing |
| [`docs/papers_reading_notes.md`](docs/papers_reading_notes.md) | Paper-by-paper reading notes for all **32 downloaded arXiv papers** (with arXiv & Drive links) |
| [`docs/download_links.md`](docs/download_links.md) | Official bulk download pages (CDN77), TAP/ADQL mirrors, and ESA/DPAC software tools |
| [`docs/gaia_dr4_expected_tables.csv`](docs/gaia_dr4_expected_tables.csv) | Complete catalog of all **117 expected Gaia DR4 archive tables** (rows, volumes, protocols; 417.7 TB total) |
| [`docs/gaia_dr4_pv_and_supp_tables.csv`](docs/gaia_dr4_pv_and_supp_tables.csv) | 27 Gaia DR4 performance verification & bright-star supplementary NSS tables |
| [`docs/gaia_dr4_papers.csv`](docs/gaia_dr4_papers.csv) | All **87 Gaia DR4 papers** (summary, collaboration, performance verification, processing) |
| [`docs/gaia_dr3_catalogue_sizes.txt`](docs/gaia_dr3_catalogue_sizes.txt) | Official ESA per-table bulk sizes for Gaia DR3 (~10 TB total) |
| [`docs/gaia_cdn_bulk_index.json`](docs/gaia_cdn_bulk_index.json) | Machine-readable ESA CDN77 bulk download directory tree (`gdr1`–`gfpr`) |
| [`docs/drive_inventory.json`](docs/drive_inventory.json) | Exact Google Drive file IDs & URLs for all 45+ archived binary/PDF/XML resources |
| [`scripts/query_gaia_tap.py`](scripts/query_gaia_tap.py) | Lightweight stdlib TAP/ADQL query client (ESA + live AIP/ARI/CDS partner mirrors) |
| [`scripts/list_cdn_bulk.py`](scripts/list_cdn_bulk.py) | On-demand ESA CDN77 bulk download directory & file-size inspector |
| [`scripts/inspect_dr4_prerelease.py`](scripts/inspect_dr4_prerelease.py) | VOTable inspector for the June 2026 Gaia DR4 pre-release `epoch_astrometry` sample |
| [`scripts/requirements.txt`](scripts/requirements.txt) | Python ecosystem reference (`astroquery`, `GaiaXPy`, `gaiasupdate`, `PyGaia`, `gaiaunlimited`, `gaiadr3-zeropoint`) |

## Google Drive Vault (Binaries, PDFs & Pre-Release Data)

All 32 arXiv PDFs, the **1,231-page Draft Gaia DR4 Data Model PDF**, the **Gaia DR4 Pre-release 12-source Epoch Astrometry XML**, passbands, RUWE lookup tables, and live TAP schemas are stored in Google Drive (kept out of git to keep this repo lightweight):

- **Google Drive Folder:** https://drive.google.com/drive/folders/1jRvL_CzT1Z1hBZQzFEGC1eZWU9jjz3IJ
