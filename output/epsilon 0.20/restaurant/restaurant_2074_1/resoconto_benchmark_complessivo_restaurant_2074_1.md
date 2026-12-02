# Benchmark RENUVER — restaurant_2074_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 21 | 16.0% | 0.6000 | 0.4595 | 0.0145 | 0.0082 | 0.0282 | 0.0161 | 7.75 | 5.77 | +25.6% |
| 6 | 124 | 88 | 29.0% | 0.5976 | 0.5976 | 0.0236 | 0.0236 | 0.0455 | 0.0455 | 32.43 | 13.20 | +59.3% |
| 9 | 445 | 329 | 26.1% | 0.5781 | 0.5703 | 0.0357 | 0.0352 | 0.0672 | 0.0663 | 98.32 | 56.80 | +42.2% |
| 12 | 1262 | 898 | 28.8% | 0.6169 | 0.6095 | 0.1196 | 0.1181 | 0.2003 | 0.1979 | 932.10 | 771.21 | +17.3% |
| 15 | 1961 | 1392 | 29.0% | 0.4975 | 0.4959 | 0.1451 | 0.1461 | 0.2247 | 0.2257 | 2376.74 | 1687.65 | +29.0% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
