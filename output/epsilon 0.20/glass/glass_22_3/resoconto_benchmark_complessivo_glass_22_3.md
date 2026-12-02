# Benchmark RENUVER — glass_22_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1293 | 14.4% | 0.5714 | 0.5714 | 0.1818 | 0.1818 | 0.2759 | 0.2759 | 3.36 | 2.97 | +11.6% |
| 6 | 5763 | 4105 | 28.8% | 0.5714 | 0.5714 | 0.1818 | 0.1818 | 0.2759 | 0.2759 | 8.04 | 5.82 | +27.6% |
| 9 | 11648 | 7260 | 37.7% | 0.5714 | 0.5714 | 0.1818 | 0.1818 | 0.2759 | 0.2759 | 10.85 | 7.93 | +26.9% |
| 12 | 18747 | 10412 | 44.5% | 0.5714 | 0.5714 | 0.1818 | 0.1818 | 0.2759 | 0.2759 | 13.82 | 9.25 | +33.1% |
| 15 | 27445 | 14213 | 48.2% | 0.5714 | 0.5714 | 0.1818 | 0.1818 | 0.2759 | 0.2759 | 16.00 | 11.35 | +29.1% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
