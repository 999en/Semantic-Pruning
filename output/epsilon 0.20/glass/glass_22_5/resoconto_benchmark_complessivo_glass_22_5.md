# Benchmark RENUVER — glass_22_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1319 | 12.7% | 0.8889 | 0.8889 | 0.3636 | 0.3636 | 0.5161 | 0.5161 | 3.24 | 2.87 | +11.7% |
| 6 | 5763 | 4217 | 26.8% | 0.8889 | 0.8889 | 0.3636 | 0.3636 | 0.5161 | 0.5161 | 7.27 | 5.98 | +17.7% |
| 9 | 11648 | 7605 | 34.7% | 0.8889 | 0.8889 | 0.3636 | 0.3636 | 0.5161 | 0.5161 | 12.91 | 8.73 | +32.4% |
| 12 | 18747 | 11351 | 39.5% | 0.8889 | 0.8889 | 0.3636 | 0.3636 | 0.5161 | 0.5161 | 13.53 | 9.64 | +28.8% |
| 15 | 27445 | 15459 | 43.7% | 0.8889 | 0.8889 | 0.3636 | 0.3636 | 0.5161 | 0.5161 | 14.70 | 11.02 | +25.1% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
