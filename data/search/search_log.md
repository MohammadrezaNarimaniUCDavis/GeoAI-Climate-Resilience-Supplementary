# Search log

Run date: 2026-11-01. Database: OpenAlex Works API, `title_and_abstract.search`, years 2015–2026.
The anonymous daily budget limited retrieval to the first 200 records per query, ranked by OpenAlex relevance.
Queries were not rerun after that day. Title-only leads (earlier draft + seed lists) were resolved separately against Crossref and the official arXiv API (`02_resolve_leads.py`).
DBLP was not used (anti-bot challenge). Semantic Scholar was not used (anonymous rate limits).

## Query table

| ID | Family | Hits reported | Retrieved | Query |
|---|---|---:|---:|---|
| Q01 | broad | 829 | 200 | `("foundation model" OR "self-supervised" OR "pretrained" OR "pre-trained") AND ("remote sensing" OR "Earth observation" OR satellite OR Sentinel OR Landsat OR MODIS) AND (flood OR wildfire OR drought OR disaster OR hazard OR "burned area" OR heatwave)` |
| Q02 | broad | 370 | 200 | `"geospatial foundation model" OR "geospatial foundation models"` |
| Q03 | broad | 224 | 200 | `"Earth observation foundation model" OR "remote sensing foundation model" OR "remote sensing foundation models" OR "Earth observation foundation models"` |
| Q04 | technical | 517 | 200 | `("masked autoencoder" OR "contrastive learning" OR "self-supervised") AND ("remote sensing" OR satellite) AND (multispectral OR Sentinel-2 OR SAR OR "Sentinel-1")` |
| Q05 | technical | 825 | 200 | `(SAR AND optical) AND ("contrastive" OR "pretraining" OR "pre-training" OR "fusion") AND ("deep learning" OR "neural network" OR "convolutional" OR transformer OR "U-Net")` |
| Q06 | flood | 739 | 200 | `(flood OR inundation) AND (SAR OR "Sentinel-1") AND ("deep learning" OR "neural network" OR "convolutional" OR transformer OR "U-Net")` |
| Q07 | flood | 301 | 200 | `(flood OR inundation) AND (mapping OR segmentation OR extent) AND (transformer OR "foundation model" OR Prithvi)` |
| Q08 | flood | 1277 | 200 | `(flood OR inundation) AND ("remote sensing" OR "Earth observation" OR satellite OR Sentinel OR Landsat OR MODIS) AND ("domain adaptation" OR generalization OR transferability OR "unseen")` |
| Q09 | wildfire | 229 | 200 | `("burned area" OR "burnt area" OR "burn scar") AND ("deep learning" OR "neural network" OR "convolutional" OR transformer OR "U-Net") AND (Sentinel-2 OR Landsat OR MODIS OR VIIRS OR SAR)` |
| Q10 | wildfire | 339 | 200 | `("active fire" OR "fire detection") AND ("deep learning" OR "neural network" OR "convolutional" OR transformer OR "U-Net") AND (satellite OR VIIRS OR MODIS OR Landsat OR GOES OR Himawari)` |
| Q11 | wildfire | 1047 | 200 | `(wildfire OR "fire spread") AND (prediction OR forecasting) AND ("deep learning" OR "neural network" OR "convolutional" OR transformer OR "U-Net")` |
| Q12 | wildfire | 274 | 200 | `("fire danger" OR "wildfire risk" OR "wildfire susceptibility") AND ("deep learning" OR "machine learning") AND ("remote sensing" OR "Earth observation" OR satellite OR Sentinel OR Landsat OR MODIS)` |
| Q13 | wildfire | 175 | 175 | `("burn severity" OR "fire severity") AND ("machine learning" OR "deep learning") AND ("remote sensing" OR "Earth observation" OR satellite OR Sentinel OR Landsat OR MODIS)` |
| Q14 | drought | 706 | 200 | `drought AND (monitoring OR mapping OR detection) AND ("deep learning" OR "neural network" OR "convolutional" OR transformer OR "U-Net") AND ("remote sensing" OR "Earth observation" OR satellite OR Sentinel OR Landsat OR MODIS)` |
| Q15 | drought | 1074 | 200 | `drought AND (forecasting OR prediction) AND ("machine learning" OR "deep learning") AND ("soil moisture" OR vegetation OR satellite)` |
| Q16 | drought | 36 | 36 | `("vegetation forecasting" OR "vegetation response" OR "Earth surface forecasting") AND ("deep learning" OR "neural network" OR "convolutional" OR transformer OR "U-Net") AND (drought OR extreme)` |
| Q17 | heat | 528 | 200 | `(heatwave OR "heat wave" OR "extreme heat") AND (forecasting OR prediction) AND ("deep learning" OR "neural network" OR "convolutional" OR transformer OR "U-Net")` |
| Q18 | heat | 818 | 200 | `("land surface temperature" OR "urban heat") AND ("deep learning" OR "neural network" OR "convolutional" OR transformer OR "U-Net") AND (satellite OR Landsat OR MODIS OR ECOSTRESS)` |
| Q19 | cryosphere | 855 | 200 | `(snow OR "snow water equivalent" OR snowpack OR "snow cover") AND ("deep learning" OR "neural network" OR "convolutional" OR transformer OR "U-Net") AND ("remote sensing" OR "Earth observation" OR satellite OR Sentinel OR Landsat OR MODIS)` |
| Q20 | compound | 192 | 192 | `("post-fire" OR postfire OR "burned watershed") AND (debris OR runoff OR flood OR snow) AND (remote OR satellite OR "machine learning")` |
| Q21 | compound | 535 | 200 | `("compound event" OR "compound hazard" OR "cascading hazard" OR "multi-hazard") AND ("machine learning" OR "deep learning")` |
| Q22 | forecast | 1267 | 200 | `("machine learning" OR "deep learning" OR "neural network") AND ("medium-range" OR "global weather") AND forecast` |
| Q23 | forecast | 3867 | 200 | `(GraphCast OR "Pangu-Weather" OR FourCastNet OR GenCast OR Aurora OR FuXi OR NeuralGCM) AND (extreme OR evaluation OR verification)` |
| Q24 | evaluation | 640 | 200 | `("spatial cross-validation" OR "spatial autocorrelation" OR "spatial block") AND ("deep learning" OR "machine learning") AND (mapping OR "remote sensing")` |
| Q25 | evaluation | 694 | 200 | `("domain shift" OR "distribution shift" OR "out-of-distribution") AND ("remote sensing" OR satellite OR "Earth observation")` |
| Q26 | evaluation | 1545 | 200 | `("uncertainty quantification" OR calibration OR "conformal prediction") AND ("deep learning" OR "neural network" OR "convolutional" OR transformer OR "U-Net") AND ("remote sensing" OR satellite OR geoscience)` |
| Q27 | evaluation | 41058 | 200 | `("explainable artificial intelligence" OR "explainable AI" OR XAI OR interpretability) AND ("remote sensing" OR geoscience OR "Earth observation" OR climate)` |
| Q28 | evaluation | 684 | 200 | `(benchmark) AND ("foundation model" OR "foundation models" OR "self-supervised") AND ("remote sensing" OR "Earth observation" OR geospatial)` |
| Q29 | review | 284 | 200 | `(review OR survey) AND ("foundation model" OR "foundation models") AND ("remote sensing" OR "Earth observation" OR geospatial)` |
| Q30 | review | 1804 | 200 | `(review OR survey) AND ("deep learning" OR "machine learning" OR "artificial intelligence") AND (flood OR wildfire OR drought OR "natural hazard" OR "climate extremes" OR disaster) AND ("remote sensing" OR "Earth observation" OR satellite OR Sentinel OR Landsat OR MODIS)` |
| Q31 | flood | 569 | 200 | `("damage assessment" OR "building damage") AND ("deep learning" OR "neural network" OR "convolutional" OR transformer OR "U-Net") AND (satellite OR xBD OR "post-disaster")` |
| Q32 | technical | 205 | 200 | `("vision-language" OR "vision language" OR multimodal large language) AND ("remote sensing" OR "Earth observation") AND (disaster OR flood OR fire OR damage)` |
| Q33 | technical | 519 | 200 | `("parameter-efficient" OR LoRA OR adapter OR "linear probing" OR "fine-tuning") AND ("foundation model" OR "foundation models") AND ("remote sensing" OR "Earth observation" OR geospatial)` |
| Q34 | flood | 1201 | 200 | `(flood OR streamflow) AND (forecasting OR prediction) AND (LSTM OR "deep learning") AND (ungauged OR global OR operational)` |
| Q35 | broad | 769 | 200 | `("artificial intelligence" OR "machine learning") AND ("extreme weather" OR "climate extremes" OR "extreme events") AND (review OR perspective)` |

## Family totals (reported hits; overlapping)

| Family | Queries | Sum of reported hits |
|---|---:|---:|
| broad | 4 | 2192 |
| technical | 4 | 2066 |
| flood | 5 | 4087 |
| wildfire | 5 | 2064 |
| drought | 3 | 1816 |
| heat | 2 | 1346 |
| cryosphere | 1 | 855 |
| compound | 2 | 727 |
| forecast | 2 | 5134 |
| evaluation | 5 | 44621 |
| review | 2 | 2088 |

## Deduplication and automated title prescreen

- Raw records retrieved: 6803
- Unique after DOI or title key: 6092
- Near-duplicate title twins removed: 225
- Unique records entering prescreen: 5867
- X1 retracted (OpenAlex `is_retracted`): 6
- X2 out-of-scope title keyword: 211
- X3 no abstract (flagged, kept for title screening): 986
- Pass title prescreen: 4664

Prescreen rules are in `Outputs/Code/lit/03_dedupe_prescreen.py`. X3 records were kept because an absent abstract is not itself an exclusion reason.

## Title/abstract screening for the coded audit set

From the 4,664 + 986 flagged records, 141 primary studies were selected for full-text coding of evaluation design (hazard × role: application, benchmark, generalisation).
Selection favoured (i) 2019–2026 primary studies of flood, wildfire, drought, heat, cryosphere, compound hazards, or damage mapping; (ii) open or repository full texts when available; (iii) studies that report a test protocol; (iv) coverage of under-represented hazards even at lower citation counts.
Competing reviews, EO foundation-model papers, weather foundation-model papers, and method papers were tracked separately (seed leads + OpenAlex) and are not in the 141-study audit counts.

## Full-text access (audit set, live counts)

status
no-open-fulltext         72
fulltext                 28
fulltext-html-browser    23
fulltext-repository      13
fulltext-arxiv            5

Coded primary records at time of writing: 45 usable; 1 excluded at full text.

Institutionally licensed PDFs, if later supplied by the author, are stored only under `_private_fulltext/manual/` and are never committed.
