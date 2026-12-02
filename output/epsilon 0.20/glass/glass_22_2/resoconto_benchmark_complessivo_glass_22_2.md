# Benchmark RENUVER — glass_22_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1287 | 14.8% | 0.6667 | 0.6667 | 0.1818 | 0.1818 | 0.2857 | 0.2857 | 3.14 | 2.82 | +10.3% |
| 6 | 5763 | 4468 | 22.5% | 0.6667 | 0.6667 | 0.1818 | 0.1818 | 0.2857 | 0.2857 | 7.00 | 5.90 | +15.6% |
| 9 | 11648 | 8311 | 28.6% | 0.6667 | 0.6667 | 0.1818 | 0.1818 | 0.2857 | 0.2857 | 9.84 | 8.59 | +12.7% |
| 12 | 18747 | 12063 | 35.7% | 0.6667 | 0.6667 | 0.1818 | 0.1818 | 0.2857 | 0.2857 | 12.57 | 10.51 | +16.4% |
| 15 | 27445 | 16275 | 40.7% | 0.6667 | 0.6667 | 0.1818 | 0.1818 | 0.2857 | 0.2857 | 14.71 | 12.38 | +15.9% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
