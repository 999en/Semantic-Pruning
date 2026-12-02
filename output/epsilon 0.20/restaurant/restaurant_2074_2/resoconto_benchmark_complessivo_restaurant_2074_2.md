# Benchmark RENUVER — restaurant_2074_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 23 | 8.0% | 0.7083 | 0.7083 | 0.0164 | 0.0164 | 0.0320 | 0.0320 | 7.85 | 6.89 | +12.2% |
| 6 | 124 | 110 | 11.3% | 0.6970 | 0.7031 | 0.0222 | 0.0217 | 0.0430 | 0.0421 | 33.39 | 27.44 | +17.8% |
| 9 | 445 | 376 | 15.5% | 0.5978 | 0.5934 | 0.0265 | 0.0260 | 0.0508 | 0.0499 | 88.85 | 74.15 | +16.5% |
| 12 | 1262 | 1046 | 17.1% | 0.6156 | 0.6152 | 0.1220 | 0.1210 | 0.2036 | 0.2023 | 985.85 | 853.55 | +13.4% |
| 15 | 1961 | 1579 | 19.5% | 0.5062 | 0.5039 | 0.1581 | 0.1572 | 0.2410 | 0.2396 | 2291.98 | 2102.94 | +8.2% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
