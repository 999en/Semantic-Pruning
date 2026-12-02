# Benchmark RENUVER — bridges_70_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1438 | 21.4% | 0.9706 | 0.9667 | 0.4714 | 0.4143 | 0.6346 | 0.5800 | 14.82 | 10.89 | +26.5% |
| 6 | 5381 | 4105 | 23.7% | 0.8636 | 0.8636 | 0.5429 | 0.5429 | 0.6667 | 0.6667 | 53.17 | 39.85 | +25.1% |
| 9 | 8961 | 6667 | 25.6% | 0.8298 | 0.8511 | 0.5571 | 0.5714 | 0.6667 | 0.6838 | 93.23 | 72.69 | +22.0% |
| 12 | 14711 | 11221 | 23.7% | 0.8511 | 0.8723 | 0.5714 | 0.5857 | 0.6838 | 0.7009 | 156.29 | 127.53 | +18.4% |
| 15 | 18844 | 14478 | 23.2% | 0.8222 | 0.8444 | 0.5286 | 0.5429 | 0.6435 | 0.6609 | 214.12 | 176.69 | +17.5% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
