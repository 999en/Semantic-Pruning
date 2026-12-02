# Benchmark RENUVER — glass_64_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1373 | 9.1% | 0.8182 | 0.8182 | 0.1406 | 0.1406 | 0.2400 | 0.2400 | 3.26 | 2.93 | +10.1% |
| 6 | 5763 | 4709 | 18.3% | 0.9091 | 0.9091 | 0.1562 | 0.1562 | 0.2667 | 0.2667 | 7.52 | 6.36 | +15.4% |
| 9 | 11648 | 8761 | 24.8% | 0.9091 | 0.9091 | 0.1562 | 0.1562 | 0.2667 | 0.2667 | 10.89 | 9.23 | +15.2% |
| 12 | 18747 | 13279 | 29.2% | 0.9091 | 0.9091 | 0.1562 | 0.1562 | 0.2667 | 0.2667 | 14.76 | 11.67 | +20.9% |
| 15 | 27445 | 18414 | 32.9% | 0.9091 | 0.9091 | 0.1562 | 0.1562 | 0.2667 | 0.2667 | 18.72 | 14.23 | +24.0% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
