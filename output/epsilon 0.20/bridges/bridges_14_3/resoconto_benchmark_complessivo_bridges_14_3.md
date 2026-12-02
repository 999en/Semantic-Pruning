# Benchmark RENUVER — bridges_14_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1785 | 2.5% | 1.0000 | 1.0000 | 0.2857 | 0.2857 | 0.4444 | 0.4444 | 10.32 | 9.51 | +7.8% |
| 6 | 5381 | 5101 | 5.2% | 1.0000 | 1.0000 | 0.2857 | 0.2857 | 0.4444 | 0.4444 | 20.41 | 18.20 | +10.9% |
| 9 | 8961 | 8225 | 8.2% | 1.0000 | 1.0000 | 0.3571 | 0.3571 | 0.5263 | 0.5263 | 33.54 | 30.84 | +8.1% |
| 12 | 14711 | 13240 | 10.0% | 1.0000 | 1.0000 | 0.3571 | 0.3571 | 0.5263 | 0.5263 | 54.20 | 47.54 | +12.3% |
| 15 | 18844 | 16643 | 11.7% | 1.0000 | 1.0000 | 0.3571 | 0.3571 | 0.5263 | 0.5263 | 73.56 | 63.87 | +13.2% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
