# Benchmark RENUVER — bridges_28_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9 | 8961 | 7653 | 14.6% | 0.9500 | 1.0000 | 0.6786 | 0.7143 | 0.7917 | 0.8333 | 53.12 | 58.55 | -10.2% |
| 15 | 18844 | 16086 | 14.6% | 0.8947 | 1.0000 | 0.6071 | 0.6786 | 0.7234 | 0.8085 | 145.25 | 124.71 | +14.1% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
