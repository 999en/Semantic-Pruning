# Benchmark RENUVER — restaurant_104_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 13 | 48.0% | 0.8571 | 0.8571 | 0.0577 | 0.0577 | 0.1081 | 0.1081 | 10.28 | 8.45 | +17.9% |
| 6 | 124 | 52 | 58.1% | 0.8125 | 0.8125 | 0.1250 | 0.1250 | 0.2167 | 0.2167 | 51.60 | 15.73 | +69.5% |
| 9 | 445 | 237 | 46.7% | 0.8421 | 0.8421 | 0.1538 | 0.1538 | 0.2602 | 0.2602 | 109.23 | 28.85 | +73.6% |
| 12 | 1262 | 698 | 44.7% | 0.6562 | 0.6562 | 0.2019 | 0.2019 | 0.3088 | 0.3088 | 411.55 | 190.84 | +53.6% |
| 15 | 1961 | 1065 | 45.7% | 0.4634 | 0.4634 | 0.1827 | 0.1827 | 0.2621 | 0.2621 | 639.40 | 345.50 | +46.0% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
