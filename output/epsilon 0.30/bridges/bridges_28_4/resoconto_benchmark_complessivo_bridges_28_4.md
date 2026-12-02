# Benchmark RENUVER — bridges_28_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9 | 8961 | 7725 | 13.8% | 0.9444 | 0.8333 | 0.6071 | 0.5357 | 0.7391 | 0.6522 | 64.62 | 58.41 | +9.6% |
| 15 | 18844 | 16436 | 12.8% | 0.9474 | 0.8421 | 0.6429 | 0.5714 | 0.7660 | 0.6809 | 135.69 | 124.19 | +8.5% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
