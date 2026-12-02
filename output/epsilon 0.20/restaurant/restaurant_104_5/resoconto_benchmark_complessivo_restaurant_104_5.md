# Benchmark RENUVER — restaurant_104_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 17 | 32.0% | 0.8750 | 0.8750 | 0.0673 | 0.0673 | 0.1250 | 0.1250 | 9.12 | 7.05 | +22.7% |
| 6 | 124 | 67 | 46.0% | 0.9231 | 0.9167 | 0.1154 | 0.1058 | 0.2051 | 0.1897 | 46.35 | 12.25 | +73.6% |
| 9 | 445 | 248 | 44.3% | 0.9375 | 0.9375 | 0.1442 | 0.1442 | 0.2500 | 0.2500 | 88.09 | 25.89 | +70.6% |
| 12 | 1262 | 750 | 40.6% | 0.8636 | 0.8636 | 0.1827 | 0.1827 | 0.3016 | 0.3016 | 366.71 | 220.32 | +39.9% |
| 15 | 1961 | 1147 | 41.5% | 0.5135 | 0.4722 | 0.1827 | 0.1635 | 0.2695 | 0.2429 | 634.61 | 335.34 | +47.2% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
