# Model / benchmark extraction protocol (v1.0, 2 Nov 2026)

Purpose: populate Table 3 (foundation-model landscape), Figure 2 (lineage) and Figure 3 (architecture
patterns) with facts taken only from the papers themselves. One JSON object per paper, one per line, in
`Outputs/Evidence/raw/coding_fm/<BATCH>.jsonl`. Read only `_private_fulltext/<KEY>.txt` (pages are
marked `<<<PAGE n>>>`). Never use memory or outside sources for any value. If a value is not stated, write
`"not_reported"`.

## Fields (all papers)

| field | content |
|---|---|
| key | e.g. `FM_Prithvi2` |
| fulltext_ok | true if the text is the paper named in the key |
| paper_kind | `eo_foundation_model`, `weather_climate_model`, `benchmark_dataset`, `benchmark_evaluation` |
| model_or_dataset_name | as written |
| arxiv_version_note | version/date printed on the first page if any, else `not_reported` |
| domain_inputs | list from: `optical_ms`, `optical_rgb_vhr`, `hyperspectral`, `sar`, `thermal_ir`, `dem_static`, `lidar`, `reanalysis_gridded`, `weather_station`, `text`, `location_coords`, `time_series_pixel`, `other:<x>` |
| sensors_or_sources | verbatim list (e.g. "Sentinel-2", "ERA5", "HLS") |
| temporal_input | `single_date`, `multi_temporal`, `autoregressive_rollout`, `not_reported` |
| architecture | short phrase as written (e.g. "ViT-L encoder with 3D patch embedding") |
| backbone_family | `vit`, `swin`, `cnn`, `gnn`, `neural_operator`, `diffusion`, `hybrid_physics_ml`, `transformer_other`, `other:<x>` |
| largest_params | as written with unit (e.g. "600M") or `not_reported` |
| pretraining_objective | list from: `masked_reconstruction`, `contrastive`, `generative_any_to_any`, `distillation_self`, `vision_language_contrastive`, `supervised_regression_next_state`, `diffusion_denoising`, `location_contrastive`, `none_benchmark` |
| pretraining_data | verbatim-condensed description incl. size (samples / TB / years) and spatial coverage |
| spatial_resolution | input GSD or grid spacing as written |
| hazard_evaluations | list of objects `{hazard, task, dataset, metric, result, comparison, locator}`; hazard from `flood`, `wildfire`, `drought`, `heat`, `cryosphere`, `compound`, `damage`, `tropical_cyclone`, `extreme_precipitation`, `none` |
| extreme_event_verification | for weather models: what extremes are verified (e.g. cyclone tracks, 2-m temperature extremes) and how; else `not_applicable` |
| uncertainty | `ensemble`, `probabilistic_generative`, `none`, `other:<x>` |
| weights_released / code_released | `yes` (with URL text if printed), `no`, `no_statement` |
| licence_stated | as written or `no_statement` |
| stated_limitations | ≤50 words, paraphrased from the paper's own limitations |
| key_finding_for_review | ≤40 words: what the paper shows that matters for hazard applications (paraphrase, factual) |
| quotes | ≥3 objects `{field, page, text}`; text ≤40 words copied exactly from the page; must support pretraining_data, largest_params (if reported), and every hazard_evaluations entry |
| confidence | `high`, `medium`, `low` |
| notes | anything ambiguous |

## Rules
- Benchmark papers: `hazard_evaluations` lists the hazard tasks the benchmark contains and the headline finding
  across models (e.g. "GFMs did not consistently beat supervised UNet"); give the exact numbers only if printed.
- Copy numbers exactly. Do not convert units. If several model sizes exist, report the largest and note others.
- A quote must be on the page you state (±1 page tolerated by the verifier); avoid quoting across page breaks.
- Do not code from figures you cannot read; the text layer is the evidence.
