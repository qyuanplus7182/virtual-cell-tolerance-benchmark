# Compliance statement

This document records (1) the vendor-terms audit for the OrbitCell cloud API
used throughout the study and (2) the licensing status of every public dataset
used, together with the attribution we adopt.

## 1. OrbitCell vendor-terms audit

OrbitCell is a proprietary closed-weight commercial system
([vendor repository](https://github.com/lanbai212/OrbitCell), Zhang Cheng
et al. 2026, Zenodo doi:10.5281/zenodo.24947912). Its release terms restrict
three things; our audit against the published repository contents:

| Vendor restriction | Our usage | Verdict |
|---|---|---|
| 4(a) Use predictions to train, distill, fine-tune, or benchmark-align competing models | No training/distillation code exists in this repository; CellGemma was scored against the same *public* ground truth (Parse dictionary), never calibrated to OrbitCell outputs | Compliant |
| 4(b) Reverse-engineer, probe, or extract internal model parameters/server mechanisms | Interop-only: the custom-baseline upload re-implements OrbitCell's own `input_data` interface so results are reproducible without the SDK; no model parameters were extracted and no vendor source code is redistributed (marker scan: zero verbatim blocks). Third parties can reproduce with the **official SDK** (`client.predict(input_data=...)`) | Compliant |
| 4(c) Resell/redistribute API keys or commercial access | Keys live in local environment variables only; zero keys in the repository (scan-verified) | Compliant |

Scope: the vendor's public cloud service is designated for "academic and
non-commercial research exploration" — exactly our use case. The vendor's
public announcement of a Lightweight-Edition optimization (+20–30% zero-shot
gains) deployed during our study window independently confirms the cross-day
backend drift we measured (see README, Reproducibility discipline).

Citation requested by the vendor:

```bibtex
@techreport{zhang2026orbitcell,
  title       = {OrbitCell: A Unified Multi-Omics Cellular World Model},
  author      = {Zhang, Cheng and Wen, Shuai and Li, Shihong and Chen, Xiaowei and Chen, Runsheng},
  institution = {Zenodo},
  year        = {2026},
  doi         = {10.5281/zenodo.24947912},
  url         = {https://doi.org/10.5281/zenodo.24947912}
}
```

## 2. Data sources and licensing

This benchmark uses the following public datasets, all for non-commercial
academic research. We acknowledge the original submitters and cite the
associated accessions and publications. We do **not** redistribute raw data —
only derived statistics (delta vectors, correlation matrices, summaries),
which are analysis outputs; see each source for download instructions.

| Dataset | Role | Attribution | License notes |
|---|---|---|---|
| Parse Human Cytokine Dictionary | T1 truth; 87-factor blind screen | Oesinghaus et al. 2025, "A single-cell cytokine dictionary of human peripheral blood", doi:10.64898/2025.12.12.693897 (PMID 41510257); code: github.com/theislab/HumanCytokineDict (no LICENSE file; see paper) | **Underlying single-cell data: CC BY-NC 4.0** (per Parse Biosciences / Allen Institute statements); article versions carry their own licenses (preprint CC-BY-NC-ND; published text CC BY 4.0). Non-commercial use; commercial use of the data → contact Parse Biosciences |
| GSE217762 / GSE230651 (super-series) | Kidney tolerance scRNA; Azim tolerance axis | Azim et al. 2023, Am J Transplant, doi:10.1016/j.ajt.2023.04.035, PMID 37201755 | GEO open (NCBI policy); article copyright reserved (author manuscript, text-mining/fair use) |
| GSE224445 | Korean blind-test cohort | Bae et al. 2023, HLA, doi:10.1111/tan.15061, PMID 37038287 | GEO open; article copyright reserved (Wiley/HLA, no PMC) |
| GSE173879 | Senolytic truth (OIS/DDIS ± navitoclax) | Evans et al. 2023, Aging Biology, doi:10.59368/agingbio.20230008, PMID 39781544 | GEO open; companion paper **CC BY-NC-ND 4.0** (non-commercial, no derivatives of the article) |
| GSE276742 | Decomposition cohort (88,940 cells) | Joo D, Hwang B, Kim D, Lee S, Cho Y (Yonsei University), GEO GSE276742, public 2026 — **no publication listed ("citation missing" on GEO as of 2026-12)**; not fabricated | GEO open |
| GSE22229 | Newell tolerance axis | Newell et al. 2010, J Clin Invest, doi:10.1172/JCI39933, PMID 20501946 | GEO open; article © 2010 ASCI, copyright reserved |
| GSE28842 | Bohne tolerance axis | Bohne et al. 2012, J Clin Invest, doi:10.1172/JCI59411, PMID 22156196 | GEO open; article © 2012 ASCI, copyright reserved |
| GSE47755 | 250-sample kidney chip (third state: chronic rejection) | PMIDs 17910029 (2008) **and** 25629549 (Kidney Int 2015, doi:10.1038/ki.2014.395) — both cited | GEO open; companion paper **CC BY-NC-ND 3.0** |
| GPL570 / GPL8798 annotations | Probe→symbol mapping | NCBI GEO platform records | Public domain per NCBI data policies ("NCBI itself places no restrictions on the use or distribution of the data") |

Posture: this project is non-commercial academic research — compatible with
every CC **NC** term above. The **ND** terms attach to the companion
*articles*; we do not redistribute or adapt those texts, and the derived
statistical result files here are analysis outputs rather than redistributions
of any dataset. All accessions and PMIDs above were verified through NCBI
official APIs (E-utilities).

## 3. Software license

Repository code: MIT (see [LICENSE](../LICENSE)). The MIT license covers the
code in this repository; it does not modify, supersede, or extend the
dataset/vendor licenses above, which remain binding on their own terms.

## 4. AI disclosure

See the README section *"Declaration of generative AI and AI-assisted
technologies"* (models used as tools under human direction and verification;
AI systems are not authors). Contact for any rights concern: open an issue or
reach **@qyuanplus7182** — verified concerns are addressed promptly.
