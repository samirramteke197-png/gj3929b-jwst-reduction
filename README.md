# GJ 3929 b — JWST Eureka! Data Reduction & POSEIDON Modeling

Data reduction pipeline configurations, analysis notebooks, extracted light curves, and atmospheric forward models for **GJ 3929 b** using **Eureka!** and **POSEIDON**.

**Author:** Samir Ramteke

## Repository Structure
- `eureka_reduction/`
  - Root scripts & notebooks (`run-stages.ipynb`, `run_stages.py`, `AI_run.ipynb`, `model1.ipynb`, `plot_to_csv.py`)
  - Pipeline control files (`S1_gj3929b.ecf` – `S4_gj3929b.ecf`)
  - `eclipse1/` – `eclipse4/`: per-eclipse `.ecf` / `.epf` configs and extracted CSV products (e.g., `lightcurve_15microns.csv`)
- `poseidon_modeling/`
  - `gj3929b.ipynb`: POSEIDON forward modeling notebook
  - Modeled secondary eclipse CSV spectra (`12–18 µm` and `0.5–30 µm`)

## Notes on Large Data Files
Raw/calibrated JWST `.fits` files, CRDS caches, and large `.h5` intermediate products are intentionally excluded via `.gitignore`. Place the corresponding MAST FITS data inside your local Eureka! data directory and update local paths in the `.ecf` files before re-running Stages 1–6.

## Quick Setup
```bash
pip install -r requirements.txt
```
