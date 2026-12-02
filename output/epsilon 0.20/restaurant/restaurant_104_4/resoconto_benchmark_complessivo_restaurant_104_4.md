# Benchmark RENUVER — restaurant_104_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 23 | 8.0% | 1.0000 | 1.0000 | 0.0673 | 0.0673 | 0.1261 | 0.1261 | 9.55 | 9.32 | +2.4% |
| 6 | 124 | 88 | 29.0% | 0.9412 | 0.9412 | 0.1538 | 0.1538 | 0.2645 | 0.2645 | 64.43 | 24.00 | +62.8% |
| 9 | 445 | 291 | 34.6% | 0.9545 | 0.9545 | 0.2019 | 0.2019 | 0.3333 | 0.3333 | 110.00 | 34.66 | +68.5% |
| 12 | 1262 | 764 | 39.5% | 0.8485 | 0.8788 | 0.2692 | 0.2788 | 0.4088 | 0.4234 | 318.61 | 158.63 | +50.2% |
| 15 | 1961 | 1182 | 39.7% | 0.4898 | 0.4600 | 0.2308 | 0.2212 | 0.3137 | 0.2987 | 553.79 | 286.06 | +48.3% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
