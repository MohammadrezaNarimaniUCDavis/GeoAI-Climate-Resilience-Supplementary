# Codebook for the application-study evidence audit

This codebook defines the fields used in `application_coding.csv`.

## Uncertainty display note

The audit stores a single `uncertainty` string per study. Figure categories therefore summarize mutually exclusive reporting labels rather than overlapping physical uncertainty sources.

---

# Evidence-coding protocol for the evaluation-design and geography audit

Version 1.0 (1 Nov 2026). This protocol is applied identically to every primary study in the audit sample. Coders (human or AI-assisted) code **only from the study's own full text** in `_private_fulltext/<KEY>.txt`; page markers appear as `<<<PAGE n>>>`. If something is not stated, code `not_reported`. Never infer from the title, from general knowledge, or from other papers.

## Output

One JSON object per study, written as a line to `Outputs/Evidence/raw/coding/<batch>.jsonl`, with exactly these keys:

| key | type | allowed values / rule |
|---|---|---|
| `key` | str | e.g. `P1652` |
| `fulltext_ok` | bool | false if the text is not the study (wrong paper, front matter only, garbled). Then fill only `key`, `fulltext_ok`, `notes` |
| `hazards` | list | any of `flood`, `wildfire`, `drought`, `heat`, `cryosphere` (snow, glacier, avalanche, lake ice), `compound` (explicitly multi-hazard, cascading, or compound), `damage` (impact or building damage after any hazard), `other` |
| `task` | list | `detection_mapping` (extent, active fire, burned area, water), `severity_impact` (severity, damage, depth), `forecast` (any lead time > 0), `susceptibility_risk`, `variable_retrieval` (e.g. SWE, LST, soil moisture), `dataset_benchmark` |
| `modalities` | list | `optical_ms` (decametric multispectral, e.g. Sentinel-2, Landsat, HLS), `optical_vhr` (≤ 5 m, PlanetScope, WorldView, aerial RGB), `sar`, `thermal_ir`, `passive_microwave`, `lidar`, `geostationary`, `coarse_optical` (MODIS, VIIRS reflectance), `uav`, `reanalysis_met` (ERA5, NWP, gridded climate), `dem_static` (DEM, land cover, soils), `in_situ` (gauges, stations, field plots), `text_social`, `other` |
| `sensors` | list of str | named sensors or products as stated (e.g. "Sentinel-1 GRD", "MODIS MCD64A1") |
| `model_family` | list | `cnn` (classification CNN), `fcn_unet` (encoder–decoder segmentation), `rnn_lstm`, `convlstm_spatiotemporal`, `transformer_vit`, `gnn`, `gan_diffusion`, `physics_hybrid` (explicit physics constraint or model coupling), `gfm_finetune` (a named pretrained EO/geo foundation model, e.g. Prithvi, SatMAE, SAM, CLIP-type VLM), `vlm_llm`, `classical_ml` (RF, SVM, XGBoost as a compared model), `other` |
| `pretraining` | str | `none`, `imagenet`, `eo_selfsupervised` (authors' own SSL on EO), `named_gfm:<name>`, `not_reported` |
| `study_area_verbatim` | str | ≤ 30 words copied from the text describing **where the data/events are** (not author affiliation) |
| `countries_iso3` | list | ISO3 codes of countries whose territory is covered by train **or** test data. If the study uses a global benchmark spanning many countries without listing them, use `[]` and set `global_or_multi=true` |
| `global_or_multi` | bool | true if the data cover ≥ 5 countries or are described as global or continental |
| `named_events` | list of str | e.g. "2021 Germany floods", "Camp Fire 2018" |
| `test_split` | list | **primary design(s) used for the headline result**: `random` (random pixel/patch/tile split from the same scenes or events), `spatial_block` (spatially separated blocks or tiles within the same events/regions), `held_out_event` (whole events unseen in training), `held_out_region` (different region, basin, country, or site unseen in training), `held_out_time` (later period or year unseen), `held_out_sensor` (train on one sensor, test on another), `cross_validation_random`, `cross_validation_spatial`, `no_independent_test`, `not_reported` |
| `ood_test_reported` | bool | true if **any** reported result (headline or not) is on held-out event, region, time, or sensor data |
| `baselines` | list | `operational_product` (e.g. CEMS GFM, MODIS active fire, USDM, threshold/Otsu chain used operationally), `index_threshold` (spectral index or threshold method, not necessarily operational), `classical_ml`, `other_dl`, `physical_model`, `none` |
| `uncertainty` | str | `none`, `ensemble`, `bayesian_mc_dropout`, `probabilistic_output_calibrated` (calibration assessed), `probabilistic_output_uncalibrated`, `conformal`, `other:<desc>` |
| `xai` | str | `none`, `used_not_evaluated` (saliency/SHAP shown only), `evaluated` (faithfulness or expert agreement tested) |
| `code_available` | str | `yes` (URL given), `on_request`, `no_statement` |
| `data_available` | str | `yes`, `on_request`, `no_statement` |
| `weights_released` | str | `yes`, `no_statement` |
| `operational_claim` | str | `deployed` (states use in an operational service), `nrt_capable` (claims near-real-time capability or reports latency), `none` |
| `latency_reported` | bool | inference or processing time, or data-to-product latency, is reported |
| `headline_result` | str | one quantitative result with metric, units, and test context (≤ 40 words), e.g. "IoU 0.78 on held-out Bolivia event (Sen1Floods11)" |
| `headline_locator` | str | `p.<page>`, plus table or figure if applicable |
| `limitations_stated` | str | ≤ 40 words, paraphrased |
| `quotes` | list of objects | **2–4** verbatim snippets (≤ 40 words each) supporting `test_split`, `study_area_verbatim`, and the headline result: `{"field": "...", "page": n, "text": "..."}`. Copy exactly from the text file, including hyphenation artifacts if needed. Quotes are verified automatically, and any unverifiable quote invalidates the record |
| `confidence` | str | `high`, `medium`, or `low` (for the `test_split` code) |
| `notes` | str | anything ambiguous; ≤ 60 words |

## Decision rules

1. **Headline result** = the result the abstract or conclusion emphasizes. Code `test_split` for that result. Use `ood_test_reported` for any additional out-of-distribution experiment.
2. *Random vs held-out*: if train and test tiles come from the same events or scenes, the design is `random`, even if the tiles do not overlap. Benchmarks with an officially held-out event (for example, the Sen1Floods11 Bolivia split) count as `held_out_event` **only** if the paper reports results on that split.
3. *Cross-validation*: `cross_validation_spatial` only if folds are explicitly spatial (blocks, regions, or basins). Otherwise `cross_validation_random`.
4. *Forecast studies*: a test on a later period is `held_out_time`. Leave-basins-out is `held_out_region`.
5. Benchmark or dataset papers are coded as studies when they report baseline models. Mark `task` to include `dataset_benchmark`.
6. If the text is ambiguous, choose the **less** favorable code (for example, `random` rather than `spatial_block`), set `confidence` to `low`, and explain in `notes`.
7. Never record author affiliation as study area.
