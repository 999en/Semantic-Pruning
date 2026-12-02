# Benchmark RENUVER — glass_43_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1245 | 17.6% | 0.6429 | 0.6429 | 0.2093 | 0.2093 | 0.3158 | 0.3158 | 3.37 | 2.95 | +12.4% |
| 6 | 5763 | 3892 | 32.5% | 0.6429 | 0.6429 | 0.2093 | 0.2093 | 0.3158 | 0.3158 | 7.54 | 6.14 | +18.6% |
| 9 | 11648 | 7087 | 39.2% | 0.6429 | 0.6429 | 0.2093 | 0.2093 | 0.3158 | 0.3158 | 11.78 | 8.81 | +25.3% |
| 12 | 18747 | 10430 | 44.4% | 0.6429 | 0.6429 | 0.2093 | 0.2093 | 0.3158 | 0.3158 | 14.90 | 10.78 | +27.7% |
| 15 | 27445 | 14220 | 48.2% | 0.6429 | 0.6429 | 0.2093 | 0.2093 | 0.3158 | 0.3158 | 17.29 | 12.86 | +25.6% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
