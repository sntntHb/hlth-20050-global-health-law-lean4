# HLTH-20050: Pure Lean 4 Formal Resolution of HLTH-20050: Global Health Law, Binding Treaty Compliance, Health-Worker Migration, and TRIPS Medicine Access

[![Verify Lean 4](https://github.com/sntntHb/hlth-20050-global-health-law-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20050-global-health-law-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25486645.svg)](https://doi.org/10.5281/zenodo.25486645)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20050** (Lawrence O. Gostin and Allyn L. Taylor, *"Global Health Law: A Definition and Grand Challenges"*, *Public Health Ethics*, Vol. 1, Issue 1, pp. 53–63, 2008, `doi:10.1093/phe/phn005`).

## Verification
```bash
lean -o GlobalHealthLawResolution.olean GlobalHealthLawResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25486645`](https://doi.org/10.5281/zenodo.25486645)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25486644`](https://doi.org/10.5281/zenodo.25486644)
