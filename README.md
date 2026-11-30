# Thalamocortical vulnerability predicts the efficacy of non-invasive brain stimulation across autism spectrum disorder severity

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-green.svg)](requirements.txt)

Complete, standalone, offline-reproducible data, code, mathematical verification, and 600-DPI figure suite accompanying the umbrella review, frequentist graph-theoretical network meta-analysis (NMA), and **Thalamocortical Vulnerability–Neuromodulation (`TCM-NIBS`)** biophysical model in autism spectrum disorder (ASD).

> **Note on Peer-Review Isolation:** Per journal peer-review confidentiality requirements, this GitHub / Zenodo archive intentionally excludes all manuscript text, Word `.docx` files, supplementary prose documents, title pages, and cover letters.

---

## Key Scientific & Clinical Findings

1. **Umbrella Audit Across 34 Published SR/MAs:**
   - **AMSTAR-2 quality:** 7 High (20.6%), 15 Moderate (44.1%), 8 Low (23.5%), 4 Critically Low (11.8%).
   - **Ioannidis credibility:** **0** prior Class I (*Convincing*) or Class II (*Highly Suggestive*), 1 Class III, 1 Class III (downgraded open-label), 14 Class IV, 1 Non-Significant, 17 Qualitative; **de novo Tier-1 synthesis upgrades to Class II** (while adding Tier-2 downgrades to Class III).
   - **Redundancy:** Corrected Covered Area (`CCA`) overlap across 8 prior full-text SR/MAs = **11.76%** (*High*; max pairwise 39.3%; `tDCS` subnetwork 14.52%, `TMS` 13.59%), and **11.47%** across all 9 syntheses (85 unique primary studies, 163 occurrences).
2. **Tiered Sham-Controlled Synthesis (`k = 27` Non-Overlapping RCTs, `N = 1,413`, 13 Active NIBS Nodes):**
   - Overall pooled REML + HKSJ effect: ***g* = 0.547** [0.359, 0.735], *p* = 2.66 × 10⁻⁶, *I*² = 60.6%.
   - Restricting to blinded **clinician or objective cognitive task raters** (*k* = 13, *N* = 444): ***g* = 0.600** [0.391, 0.809], heterogeneity collapses to ***I*² = 16.5%** ($\tau^2 = 0.0068$).
   - Excess Significance Test: zero inflation (*O* = 12 vs *E* = 11.90, *p* = 0.970); Egger *p* = 0.667; trim-and-fill imputed = 0.
   - **Tier-2 Non-Sham Inflation (*k* = 10, *N* = 348):** Open-label/waitlist cohorts (including `MeRT`, open `rTMS`/`tDCS`, pilot `tFUS`) yield ***g* = 0.792** [0.534, 1.049] (meta-regression slope $\hat{\beta}_{\mathrm{open}} = +0.345$, *p*_perm = 0.0686).
3. **Severity-Stratified Empirical Leaders (`Table 3`):**
   - **Level 1 Mild ASD (*k* = 14, *N* = 477, *I*²_net = 18.8%):** Bilateral `dmPFC` deep TMS (`dTMS`, *g* = 1.380, SUCRA 94.3%), `rTPJ` transcranial pulse stimulation (`TPS`, *g* = 0.873, SUCRA 78.4%), cathodal L-DLPFC `c_tDCS` (*g* = 0.664, SUCRA 69.9%).
   - **Level 2 Moderate ASD (*k* = 10, *N* = 822, *I*²_net = 15.8%):** Central `Cz_SMA_PM` `HD_tDCS` (*g* = 1.629, SUCRA 98.8%), 40-Hz `rTPJ` `HD_tACS` (*g* = 0.970, SUCRA 71.6%), L-M1 accelerated `acTBS` (*g* = 0.916, SUCRA 70.7%).
   - **Level 3 Severe–Profound ASD (*k* = 3, *N* = 114, *I*²_net = 0.0%):** 850-nm `dmPFC` `tPBM` (*g* = 1.035, SUCRA 94.6%) and 12-week personalized frontoparietal `aiTBS` (*g* = 0.523 overall mITT; profound *d* = 0.60–1.01, SUCRA 65.7%) outperform null unaccelerated 20-session `iTBS` (*g* = 0.000).
4. **Multiscale Thalamocortical *CPEB4* `me4` Biophysical Unification (`Tables 5–6`):**
   - Replicates HPA v25.1 *CPEB4* `me4` vulnerability (Alvarado et al., *Neuroscience* 620:395–407, 2027; `doi:10.5281/zenodo.23283585`) across all **13 thalamic nuclei**, identifying the top-7 highest-vulnerability cluster: *lateral thalamic nuclei* (47.3%), *nucleus rhomboideus* (49.6%), *LGB* (49.9%), *anteroventral* (50.7%), *reuniens* (51.0%), *VPL* (51.0%), and *centromedial* (51.4%).
   - Strict **zero-leakage nested LOSO-CV** across all 27 Tier-1 RCTs: 2-parameter biophysical drive $D_{\mathrm{TCM}}$ achieves **$R^2_{\mathrm{LOSO}} = +0.1895$**, weighted **$R^2_{\mathrm{w,LOSO}} = +0.2758$** (*p*_perm = 0.0026, $\Delta\mathrm{AIC}_c = 0.000$), whereas clinical/dose-only models fail ($R^2_{\mathrm{LOSO}} = -0.2878$) and erasing 13-nucleus *CPEB4* heterogeneity halves performance ($R^2_{\mathrm{LOSO}} = +0.0784$).
   - **Eq. (11)** reproduces Aktürk & Sack (2026) neurotypical `L-F3_L-P3` anti-phase superiority ($\tau_c = 18.625$ ms; $\Psi_{\mathrm{AP}} = 0.651$ vs $\Psi_{\mathrm{IP}} = 0.349$); **Eqs. (12)–(13)** explain Liu et al. (2026) Week-8 (`0.275`) to Week-12 (`1.088`) saddle-node attractor escape across $I_{\mathrm{crit}}(3) = 0.2749$.
   - **Optimal Precision Protocols Engaging Top-7 Vulnerable Thalamic Nuclei:** `HD_tDCS (Cz_SMA_PM)` (top-7 weight = 67%, *U* = 1.220/1.005/0.819), `aiTBS (L-DLPFC_FPN)` (64%, *U* = 1.113/0.913/0.744, 5% AE), `acTBS (L-M1)` (54%, *U* = 1.060/0.828/0.640), and `dTMS (Bilateral_dmPFC)` (68%, *U* = 0.951/0.681/0.491), stable across 2,000 Dirichlet connectome draws (Kendall $\tau_b \ge 0.979$).

---

## Repository Structure

```text
thalamocortical-nibs-asd-umbrella/
├── LICENSE                         # MIT License (Lenin González-Paz & Ysaías J. Alvarado)
├── README.md                       # Project documentation and reproduction guide
├── DATA_INSTRUCTIONS.md            # Provenance & SHA-256 verification instructions
├── CITATION.cff                    # Zenodo / GitHub software citation metadata
├── .zenodo.json                    # Zenodo deposit metadata
├── requirements.txt                # Python >=3.10 dependencies
├── environment.yml                 # Conda environment specification
├── run_all.py                      # Single-command end-to-end orchestrator
├── FILE_LIST_GitHub_Zenodo.txt     # Clean file inventory
├── data/
│   ├── verified_references.json    # 208 HTTP-200 verified bibliographic records
│   ├── dk68/                       # Desikan-Killiany 68-parcel structural connectome
│   ├── raw/                        # PubMed XML, EPMC JATS XML, CT.gov JSON, Zenodo 23283585
│   └── processed/                  # Curated CSV/JSON analysis tables
├── src/
│   ├── 01_fetch_and_curate_data.py
│   ├── 02_epidemiology_umbrella_nma.py
│   ├── 03_thalamocortical_biophysical_model.py
│   ├── 03b_sensitivity_and_robustness.py
│   ├── 04_generate_figures.py
│   ├── 05_independent_math_audit.py
│   └── 07_audit_all.py
├── results/
│   ├── math_audit_report.json      # 12/12 formal mathematical audit checks passed
│   └── tables/                     # All generated CSV tables & JSON diagnostics
└── figures/                        # Fig1-Fig6 & FigS1-FigS3 in 600-DPI PNG, PDF & SVG
```

---

## Quick Start & Offline Reproducibility

```bash
pip install -r requirements.txt
python run_all.py --from-processed
```

This single command verifies cached raw/processed tables, recomputes the entire umbrella appraisal, Rücker NMA, meta-regression, multiscale `TCM-NIBS` model, Saltelli–Sobol (`28,672` evaluations) + Dirichlet (`2,000` draws) sensitivity suite, regenerates all 27 figure files, passes all 12 independent first-principles mathematical checks (`src/05_independent_math_audit.py`), and runs the end-to-end integrity + peer-review isolation audit (`src/07_audit_all.py`).

For full raw-data re-curation from the included raw Zenodo `23283585` / DK68 / JATS XML / PubMed archives:

```bash
python run_all.py
```

---

## Citation

If you use this codebase or dataset, please cite both this software archive and the foundational *CPEB4* thalamocortical vulnerability study:

- González-Paz L, Alvarado YJ, Cardozo-Urdaneta A, Lossada C, Delgado A, Quintero M (2026). Reproducible pipeline and dataset: Multiscale thalamocortical *CPEB4* microexon vulnerability unifies non-invasive brain stimulation efficacy across autism spectrum severity. GitHub / Zenodo (`v1.0.0`).
- Alvarado YJ, Quintero M, Cardozo-Urdaneta A, Lossada C, Marrero-Ponce Y, Martinez-Rios F, Pérez-Castillo Y, Delgado A, González-Paz L (2027). Thalamocortical vulnerability in autism spectrum disorder: a computational model of CPEB4 mis-splicing. *Neuroscience* 620:395–407 (`doi:10.1016/j.neuroscience.2026.11.040`; Zenodo `doi:10.5281/zenodo.23283585`).
