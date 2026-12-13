# Selection methods

1. Thirty-five OpenAlex title-and-abstract queries covering 2015–2026 (search date **1 November 2026**).
2. Deduplication by DOI / title key, then exact normalized-title twin removal.
3. Automated title/abstract prescreen (retracted items; out-of-scope patterns; missing-abstract flags).
4. Primary audit candidates (**n = 141**) selected for evaluation-design coding.
5. Verified coded records (**n = 138**); usable application records (**n = 137**).
6. Contextual corpus (**n = 37**) of foundation models, weather/climate models, and benchmarks maintained as a separate denominator.

Record-level transitions are in `data/screening/screening_ledger.csv`.  
Supplementary Figure S1 summarizes the flow visually.
