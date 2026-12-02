# Benchmark RENUVER — bridges_28_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1648 | 9.9% | 1.0000 | 1.0000 | 0.3929 | 0.3929 | 0.5641 | 0.5641 | 8.65 | 7.85 | +9.2% |
| 6 | 5381 | 4633 | 13.9% | 0.9231 | 0.9231 | 0.4286 | 0.4286 | 0.5854 | 0.5854 | 26.14 | 22.07 | +15.6% |
| 9 | 8961 | 7756 | 13.4% | 0.9444 | 0.8333 | 0.6071 | 0.5357 | 0.7391 | 0.6522 | 49.14 | 43.40 | +11.7% |
| 12 | 14711 | 12955 | 11.9% | 0.9474 | 0.8947 | 0.6429 | 0.6071 | 0.7660 | 0.7234 | 78.97 | 70.07 | +11.3% |
| 15 | 18844 | 16496 | 12.5% | 0.9474 | 0.8421 | 0.6429 | 0.5714 | 0.7660 | 0.6809 | 115.95 | 101.44 | +12.5% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
