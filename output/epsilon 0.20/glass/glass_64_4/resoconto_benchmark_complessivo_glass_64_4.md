# Benchmark RENUVER — glass_64_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1074 | 28.9% | 0.5882 | 0.5882 | 0.1562 | 0.1562 | 0.2469 | 0.2469 | 4.21 | 3.11 | +26.2% |
| 6 | 5763 | 3465 | 39.9% | 0.5882 | 0.5882 | 0.1562 | 0.1562 | 0.2469 | 0.2469 | 8.52 | 5.75 | +32.5% |
| 9 | 11648 | 6403 | 45.0% | 0.5882 | 0.5882 | 0.1562 | 0.1562 | 0.2469 | 0.2469 | 12.66 | 7.49 | +40.9% |
| 12 | 18747 | 9433 | 49.7% | 0.5882 | 0.5882 | 0.1562 | 0.1562 | 0.2469 | 0.2469 | 16.09 | 9.68 | +39.8% |
| 15 | 27445 | 12951 | 52.8% | 0.5882 | 0.5882 | 0.1562 | 0.1562 | 0.2469 | 0.2469 | 20.69 | 11.89 | +42.5% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
