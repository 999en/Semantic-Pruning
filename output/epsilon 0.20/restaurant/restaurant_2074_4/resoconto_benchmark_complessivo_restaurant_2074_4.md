# Benchmark RENUVER — restaurant_2074_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 23 | 8.0% | 0.5385 | 0.1429 | 0.0135 | 0.0019 | 0.0263 | 0.0038 | 7.90 | 6.23 | +21.1% |
| 6 | 124 | 88 | 29.0% | 0.5333 | 0.5429 | 0.0193 | 0.0183 | 0.0372 | 0.0354 | 34.22 | 26.84 | +21.6% |
| 9 | 445 | 304 | 31.7% | 0.2138 | 0.2148 | 0.0284 | 0.0280 | 0.0502 | 0.0495 | 141.31 | 115.88 | +18.0% |
| 12 | 1262 | 875 | 30.7% | 0.2467 | 0.2395 | 0.1075 | 0.1075 | 0.1498 | 0.1484 | 2148.77 | 1565.33 | +27.2% |
| 15 | 1961 | 1342 | 31.6% | 0.2594 | 0.2645 | 0.1427 | 0.1451 | 0.1841 | 0.1874 | 4771.12 | 3568.09 | +25.2% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
