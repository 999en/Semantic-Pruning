# Benchmark RENUVER — restaurant_2074_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 16 | 36.0% | 0.5490 | 0.5490 | 0.0135 | 0.0135 | 0.0264 | 0.0264 | 8.43 | 7.96 | +5.5% |
| 6 | 124 | 68 | 45.2% | 0.5949 | 0.6026 | 0.0227 | 0.0227 | 0.0437 | 0.0437 | 37.83 | 27.97 | +26.0% |
| 9 | 445 | 207 | 53.5% | 0.5315 | 0.5133 | 0.0284 | 0.0280 | 0.0540 | 0.0530 | 104.80 | 59.02 | +43.7% |
| 12 | 1262 | 724 | 42.6% | 0.5950 | 0.5869 | 0.1268 | 0.1254 | 0.2091 | 0.2066 | 1009.98 | 588.16 | +41.8% |
| 15 | 1961 | 1162 | 40.7% | 0.4670 | 0.4661 | 0.1533 | 0.1524 | 0.2309 | 0.2297 | 2575.75 | 1336.98 | +48.1% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
