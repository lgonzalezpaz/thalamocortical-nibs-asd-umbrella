# Data Sources and Provenance Instructions

Every numerical figure in this repository is traced strictly to public, open-access, or peer-reviewed primary sources with zero synthetic or imputed clinical arms.

## 1. Molecular & Developmental Transcriptomic Data
- **Human Protein Atlas (HPA) v25.1 & BrainSpan / STRING v12.0 Cache**:
  - Sourced from Alvarado et al. (2027, *Neuroscience* 620:395–407, DOI: `10.1016/j.neuroscience.2026.11.040`) archival dataset `10.5281/zenodo.23283585` (`NSC-26-2238_code_data_v1.1.zip`, SHA-256 verified in `data/raw/sha256_manifest.json`).
  - Cached raw files inside `data/raw/zenodo_23283585/data/`: `hpa_8genes.tsv` (966 brain samples across 193 subregions), `hpa_SRSF11_RNPS1.tsv`, `hpa_subregions_8genes.tsv`, `hpa_subregions_SRSF11_RNPS1.tsv`, `columns_metadata.csv`, `genes8.csv`, `genes2.csv`, `sc_10genes.tsv`, `string_v12_model10_20260928.tsv`.

## 2. Structural Connectome (`dk68`)
- Stored in `data/dk68/` (`dk68_centres.txt`, `dk68_orientations.txt`, `dk68_regions.txt`, `dk68_tract_lengths.txt`, `dk68_weights.txt`), matching the 68-region Desikan–Killiany cortical parcellation with streamline counts and fiber tract lengths (mm).

## 3. Clinical Trials & Umbrella Systematic Reviews / Meta-Analyses
- **Bibliographic Verification**: 208 HTTP-200 verified entries in `data/verified_references.json` audited against NCBI PubMed E-utilities, PubMed Central (86 cached full-text JATS XMLs in `data/raw/epmc_xml/`), Europe PMC (`epmc_SR_MA.csv`, `epmc_RCT_TRIALS.csv`), ClinicalTrials.gov API v2 (`ctgov_asd_nibs.json`), and CrossRef.
- **Tier Separation Rules (`data/processed/nibs_asd_primary_trials.csv`)**:
  - `Tier1_ShamRCT` (`primary_nma_include=True`): Parallel and crossover randomized sham-controlled ASD trials with verbatim extractable effect sizes and variance estimates ($k = 27$ unique contrasts, $N = 1,413$). Standardized uniformly so **Hedges' $g > 0$ denotes symptom improvement / clinical benefit**.
  - `Tier1_ActiveBridgeRCT` & `Tier1_ShamRCT_Overlap` (`primary_nma_include=False`): Head-to-head active comparators (e.g., AOFC-cTBS vs standard cTBS) and single-session/same-cohort overlap reports retained exclusively for secondary network connectivity and sensitivity checks.
  - `Tier2_OpenWaitlist` (`primary_nma_include=False`): Waitlist-controlled, quasi-experimental, or single-arm pre-post open-label trials (e.g., QEEG-rTMS / MeRT, open-label tDCS, waitlist LF-rTMS, pilot tFUS) analyzed in strictly separate benchmark strata to quantify open-label effect-size inflation.
  - `Mechanistic_Benchmark_NT` (`primary_nma_include=False`): Aktürk & Sack (2026, *Cortex* 205:154–175) neurotypical dual-site left F3–P3 HD-tACS benchmark ($N=42$), used solely to validate the `dk68` phase-lagged oscillatory resonance term (Eq. 11) and never pooled into ASD clinical efficacy.

## 4. Offline Reproducibility
Run:
```bash
python run_all.py --from-processed
```
to execute the complete curation check, umbrella/NMA/meta-regression pipeline, biophysical modeling & nested LOSO-CV, Saltelli–Sobol & Dirichlet sensitivity analyses, 600 DPI figure generation, independent mathematical audit, and end-to-end repository audit with zero external network dependency.
