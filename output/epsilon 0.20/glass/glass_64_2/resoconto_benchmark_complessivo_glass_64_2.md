# Benchmark RENUVER — glass_64_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1306 | 13.6% | 0.8000 | 0.8000 | 0.2500 | 0.2500 | 0.3810 | 0.3810 | 3.73 | 3.05 | +18.3% |
| 6 | 5763 | 4424 | 23.2% | 0.7619 | 0.7619 | 0.2500 | 0.2500 | 0.3765 | 0.3765 | 7.59 | 6.27 | +17.4% |
| 9 | 11648 | 8113 | 30.3% | 0.7619 | 0.7619 | 0.2500 | 0.2500 | 0.3765 | 0.3765 | 11.93 | 8.84 | +25.8% |
| 12 | 18747 | 11600 | 38.1% | 0.7619 | 0.7619 | 0.2500 | 0.2500 | 0.3765 | 0.3765 | 15.29 | 10.37 | +32.2% |
| 15 | 27445 | 15454 | 43.7% | 0.7619 | 0.7619 | 0.2500 | 0.2500 | 0.3765 | 0.3765 | 19.71 | 13.02 | +34.0% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
