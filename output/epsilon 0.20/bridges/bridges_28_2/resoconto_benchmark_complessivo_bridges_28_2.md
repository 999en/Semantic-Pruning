# Benchmark RENUVER — bridges_28_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1633 | 10.8% | 1.0000 | 1.0000 | 0.4286 | 0.4286 | 0.6000 | 0.6000 | 9.39 | 9.14 | +2.7% |
| 6 | 5381 | 4749 | 11.7% | 0.9474 | 0.9474 | 0.6429 | 0.6429 | 0.7660 | 0.7660 | 29.15 | 26.23 | +10.0% |
| 9 | 8961 | 7684 | 14.3% | 0.9500 | 1.0000 | 0.6786 | 0.7143 | 0.7917 | 0.8333 | 54.43 | 49.37 | +9.3% |
| 12 | 14711 | 12677 | 13.8% | 0.9474 | 1.0000 | 0.6429 | 0.6786 | 0.7660 | 0.8085 | 86.43 | 78.12 | +9.6% |
| 15 | 18844 | 16145 | 14.3% | 0.8947 | 1.0000 | 0.6071 | 0.6786 | 0.7234 | 0.8085 | 113.52 | 99.70 | +12.2% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
