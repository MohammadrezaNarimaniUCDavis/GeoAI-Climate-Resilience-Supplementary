# Supplementary materials: GeoAI for climate resilience evidence audit

**Manuscript:** *Geospatial foundation models and deep learning for climate resilience: a review of transfer, uncertainty and decision readiness*  
**Journal:** Frontiers in Climate (manuscript ID 2071909)  
**Authors:** Parastoo Farajpoor & Mohammadreza Narimani (University of California, Davis)  
**Archive version date:** 2026-12-08

This repository contains the **open research materials** that support the descriptive evidence audit reported in the article: search documentation, screening and coding tables, bibliographies, figure data, and validation scripts.

It does **not** contain the manuscript text, licensed publisher full texts, or private PDF stores.

## Contents

| Path | Description |
|---|---|
| `data/search/` | Exact OpenAlex queries, hit/retrieved counts, and selection-flow summary |
| `data/screening/` | Record-level screening ledger and title-twin links |
| `data/bibliography/` | Application corpus (n = 137) and contextual model/benchmark corpus (n = 37) |
| `data/coding/` | Study-level extraction matrix, codebook, and source-page locators for consequential codes |
| `data/foundation/` | Foundation-model fine-tuning inventory and shared-event links |
| `data/uncertainty/` | Uncertainty reporting codes for the application corpus |
| `data/geography/` | Country-code summary used for the geography figure |
| `data/figures/` | Machine-readable values underlying quantitative figure panels |
| `data/sensitivity/` | Post-audit OpenAlex sensitivity analysis beyond the original top-200 retrieval |
| `data/reliability/` | Prespecified reliability sample design and automated field checks |
| `figures/` | Supplementary Figure S1 (selection flow) |
| `code/` | Lightweight validation helpers |
| `docs/` | Concise methods notes for selection, coding, and sensitivity analysis |

## Study design in brief

- Database: OpenAlex Works API (`title_and_abstract.search`)
- Search date for the fixed audit: **1 November 2026**
- Application corpus: **137** usable full-text hazard-application studies (from 138 verified records; 141 primary candidates)
- Contextual corpus: **37** Earth-observation foundation models, weather/climate models, and benchmarks (separate denominator)
- The sensitivity analysis uses a later OpenAlex index snapshot and does not revise the fixed audit denominators

## Citation

Please cite the Frontiers article when available. For this data package, cite: Farajpoor & Narimani (2026), [https://doi.org/10.5281/zenodo.24997170](https://doi.org/10.5281/zenodo.24997170).

## License

- Data tables and documentation: [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE)
- Code scripts: MIT (see file headers / `LICENSE-CODE`)

## Contact

Corresponding author: Mohammadreza Narimani — University of California, Davis  
GitHub: https://github.com/MohammadrezaNarimaniUCDavis

