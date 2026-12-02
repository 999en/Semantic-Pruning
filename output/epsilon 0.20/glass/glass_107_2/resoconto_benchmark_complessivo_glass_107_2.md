# Benchmark RENUVER — glass_107_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1177 | 22.1% | 0.6296 | 0.5926 | 0.1589 | 0.1495 | 0.2537 | 0.2388 | 3.86 | 2.98 | +22.8% |
| 6 | 5763 | 3621 | 37.2% | 0.6429 | 0.6429 | 0.1682 | 0.1682 | 0.2667 | 0.2667 | 8.66 | 5.89 | +32.0% |
| 9 | 11648 | 6610 | 43.3% | 0.6429 | 0.6429 | 0.1682 | 0.1682 | 0.2667 | 0.2667 | 13.30 | 8.60 | +35.3% |
| 12 | 18747 | 9614 | 48.7% | 0.6207 | 0.6429 | 0.1682 | 0.1682 | 0.2647 | 0.2667 | 19.78 | 11.71 | +40.8% |
| 15 | 27445 | 13004 | 52.6% | 0.6207 | 0.6429 | 0.1682 | 0.1682 | 0.2647 | 0.2667 | 24.04 | 14.49 | +39.7% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
