# Benchmark RENUVER — restaurant_2074_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 23 | 8.0% | 0.6136 | 0.6136 | 0.0130 | 0.0130 | 0.0255 | 0.0255 | 9.53 | 8.77 | +7.9% |
| 6 | 124 | 84 | 32.3% | 0.6508 | 0.6667 | 0.0198 | 0.0193 | 0.0384 | 0.0375 | 34.71 | 22.13 | +36.2% |
| 9 | 445 | 301 | 32.4% | 0.5341 | 0.5402 | 0.0227 | 0.0227 | 0.0435 | 0.0435 | 96.05 | 62.08 | +35.4% |
| 12 | 1262 | 877 | 30.5% | 0.6412 | 0.6446 | 0.1172 | 0.1172 | 0.1981 | 0.1983 | 1092.72 | 1118.67 | -2.4% |
| 15 | 1961 | 1354 | 31.0% | 0.4682 | 0.4681 | 0.1384 | 0.1379 | 0.2136 | 0.2130 | 2593.48 | 1793.68 | +30.8% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
