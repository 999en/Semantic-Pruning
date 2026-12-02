# Benchmark RENUVER — glass_86_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1002 | 33.7% | 0.6923 | 0.6923 | 0.2093 | 0.2093 | 0.3214 | 0.3214 | 3.54 | 2.55 | +27.9% |
| 6 | 5763 | 3078 | 46.6% | 0.6667 | 0.6667 | 0.2093 | 0.2093 | 0.3186 | 0.3186 | 8.21 | 5.27 | +35.7% |
| 9 | 11648 | 5733 | 50.8% | 0.6667 | 0.6667 | 0.2093 | 0.2093 | 0.3186 | 0.3186 | 12.98 | 7.84 | +39.6% |
| 12 | 18747 | 8511 | 54.6% | 0.6667 | 0.6667 | 0.2093 | 0.2093 | 0.3186 | 0.3186 | 17.39 | 10.02 | +42.4% |
| 15 | 27445 | 11817 | 56.9% | 0.6667 | 0.6667 | 0.2093 | 0.2093 | 0.3186 | 0.3186 | 21.59 | 12.72 | +41.1% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
