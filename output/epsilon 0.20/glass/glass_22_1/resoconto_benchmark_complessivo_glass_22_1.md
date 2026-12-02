# Benchmark RENUVER — glass_22_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1410 | 6.7% | 1.0000 | 1.0000 | 0.2727 | 0.2727 | 0.4286 | 0.4286 | 3.39 | 2.96 | +12.5% |
| 6 | 5763 | 5015 | 13.0% | 1.0000 | 1.0000 | 0.2727 | 0.2727 | 0.4286 | 0.4286 | 7.59 | 6.83 | +9.9% |
| 9 | 11648 | 9680 | 16.9% | 1.0000 | 1.0000 | 0.2727 | 0.2727 | 0.4286 | 0.4286 | 10.92 | 9.78 | +10.4% |
| 12 | 18747 | 15256 | 18.6% | 1.0000 | 1.0000 | 0.2727 | 0.2727 | 0.4286 | 0.4286 | 14.43 | 12.76 | +11.6% |
| 15 | 27445 | 21305 | 22.4% | 1.0000 | 1.0000 | 0.2727 | 0.2727 | 0.4286 | 0.4286 | 15.29 | 13.04 | +14.7% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
