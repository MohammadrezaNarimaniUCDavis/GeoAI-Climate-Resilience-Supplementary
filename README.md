# GeoAI for Climate Resilience — Supplementary Archive

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24997169.svg)](https://doi.org/10.5281/zenodo.24997169)
[![License: CC BY 4.0](https://img.shields.io/badge/Data%20License-CC%20BY%204.0-blue.svg)](LICENSE)
[![Code License: MIT](https://img.shields.io/badge/Code%20License-MIT-green.svg)](LICENSE-CODE)
[![Version](https://img.shields.io/badge/version-1.1.0-0B3D5C.svg)](CITATION.cff)

> Open research materials for the Frontiers in Climate review  
> **Geospatial foundation models and deep learning for climate resilience: a review of transfer, uncertainty and decision readiness**  
> Manuscript ID **2071909** · Authors **Parastoo Farajpoor** & **Mohammadreza Narimani** · UC Davis  
> Archive version **1.1.0** · Released **2026-12-13**

This repository is the public companion to the revised manuscript. It holds the **search ledger, screening and coding tables, bibliographies, figure data, publication figures, and validation helpers** used in the descriptive evidence audit.

It does **not** redistribute the manuscript Word/PDF files or licensed publisher full texts.

---

## At a glance

| Item | Value |
|---|---|
| Database | OpenAlex Works API (`title_and_abstract.search`) |
| Fixed audit search date | **1 November 2026** |
| Queries | **35** (exact strings in `data/search/search_queries.csv`) |
| Primary candidates → verified → usable | **141 → 138 → 137** |
| Contextual corpus (models / benchmarks) | **37** (separate denominator) |
| Geography map (Figure 5) | **110** assignable studies · **86** ISO3 territories · **27** unassigned |
| Foundation-model fine-tuning subset | **10** studies |
| Main figures | **Figures 1–8** + **Supplementary Figure S1** |

```mermaid
flowchart LR
  A["OpenAlex<br/>35 queries"] --> B["Deduplicate"]
  B --> C["Prescreen"]
  C --> D["141 primary"]
  D --> E["138 verified"]
  E --> F["137 usable<br/>applications"]
  D -. no full text .-> X["3 records"]
  E -. narrative review .-> Y["P5368"]
  Z["37 contextual<br/>models / benchmarks"] -.-> F
```

---

## What's inside

| Path | What you get |
|---|---|
| [`data/search/`](data/search/) | Exact OpenAlex queries, hit/retrieved counts, selection-flow summary |
| [`data/screening/`](data/screening/) | Record-level screening ledger and title-twin links |
| [`data/bibliography/`](data/bibliography/) | Application corpus (n = 137) and contextual corpus (n = 37) |
| [`data/coding/`](data/coding/) | Extraction matrix, codebook, source-page locators |
| [`data/foundation/`](data/foundation/) | Fine-tuning inventory and shared-event links |
| [`data/uncertainty/`](data/uncertainty/) | Uncertainty reporting codes |
| [`data/geography/`](data/geography/) | Country counts plus the 27 unassigned records |
| [`data/figures/`](data/figures/) | Numeric values underlying quantitative panels |
| [`data/sensitivity/`](data/sensitivity/) | Post-audit OpenAlex sensitivity beyond the top-200 cap |
| [`data/reliability/`](data/reliability/) | Prespecified reliability sample and automated field checks |
| [`figures/`](figures/) | Finalized Figures 1–8 and Supplementary Figure S1 (PNG + TIFF) |
| [`code/`](code/) | Lightweight validation helpers |
| [`docs/`](docs/) | Selection, coding, sensitivity, and figure notes |

---

## Figures

Publication figures are provided as **TIFF** (submission quality) and **PNG** (quick preview). Captions live in the manuscript; this archive holds the image files and supporting data tables.

| Figure | Preview | Role |
|---|---|---|
| 1 | [PNG](figures/Figure_01.png) · [TIFF](figures/Figure_01.tif) | Two flood decisions and headline validation codes |
| 2 | [PNG](figures/Figure_02.png) · [TIFF](figures/Figure_02.tif) | EO foundation vs weather/climate model lineages |
| 3 | [PNG](figures/Figure_03.png) · [TIFF](figures/Figure_03.tif) | Uncertainty-related reporting in the 137-study corpus |
| 4 | [PNG](figures/Figure_04.png) · [TIFF](figures/Figure_04.tif) | Hazard × model-family tag matrix |
| 5 | [PNG](figures/Figure_05.png) · [TIFF](figures/Figure_05.tif) | Country-level geography of assignable studies |
| 6 | [PNG](figures/Figure_06.png) · [TIFF](figures/Figure_06.tif) | Headline validation designs by hazard |
| 7 | [PNG](figures/Figure_07.png) · [TIFF](figures/Figure_07.tif) | Holdouts in fine-tuning vs other applications |
| 8 | [PNG](figures/Figure_08.png) · [TIFF](figures/Figure_08.tif) | Decision-backward transfer tests |
| S1 | [PNG](figures/Figure_S1.png) · [TIFF](figures/Figure_S1.tif) | Selection flow (141 → 138 → 137) |

<p align="center">
  <img src="figures/Figure_S1.png" alt="Supplementary Figure S1 selection flow" width="720"/>
</p>

<p align="center"><em>Supplementary Figure S1 — selection flow for the application corpus.</em></p>

### Figure status (v1.1.0)

| Figure | Status |
|---|---|
| 1, 2, 8, S1 | Author-edited finals |
| 4, 5 | Revised for equal-bin / zero-count clarity |
| 3, 6, 7 | Unchanged from the prior submission files |

See [`figures/README.md`](figures/README.md) and [`figures/figure_status.csv`](figures/figure_status.csv).

---

## How to reproduce the headline checks

```bash
# optional: create a venv first
python -m pip install pandas

python code/validate_aggregates.py
python code/validate_audit.py
```

Expected behaviour: the scripts confirm that deposited tables match the manuscript denominators (137 usable applications, 37 contextual records, geography splits, and uncertainty exclusivity).

---

## Version history

| Version | Date | Notes |
|---|---|---|
| **1.1.0** | 2026-12-13 | Finalized Figures 1–8 + S1; unassigned-geography table; polished README and docs ([record](https://doi.org/10.5281/zenodo.25167668)) |
| 1.0.0 | 2026-12-09 | Initial public deposit ([record](https://doi.org/10.5281/zenodo.24997170)) |

The **concept DOI** always resolves to the latest version:  
**[10.5281/zenodo.24997169](https://doi.org/10.5281/zenodo.24997169)**

---

## Citation

Please cite the Frontiers article when available. For this data package:

```bibtex
@dataset{farajpoor_narimani_geoai_supp_1_1_0,
  author       = {Farajpoor, Parastoo and Narimani, Mohammadreza},
  title        = {Supplementary materials for: Geospatial foundation models and deep learning for climate resilience},
  year         = {2026},
  publisher    = {Zenodo},
  version      = {1.1.0},
  doi          = {10.5281/zenodo.24997169},
  url          = {https://doi.org/10.5281/zenodo.24997169}
}
```

Also see [`CITATION.cff`](CITATION.cff).

---

## License

| Content | License |
|---|---|
| Data tables, documentation, figures | [CC BY 4.0](LICENSE) |
| Validation scripts in `code/` | [MIT](LICENSE-CODE) |

---

## Links

- **Zenodo (latest):** https://doi.org/10.5281/zenodo.24997169
- **GitHub:** https://github.com/MohammadrezaNarimaniUCDavis/GeoAI-Climate-Resilience-Supplementary
- **Corresponding author:** Mohammadreza Narimani · University of California, Davis · mnarimani@ucdavis.edu
