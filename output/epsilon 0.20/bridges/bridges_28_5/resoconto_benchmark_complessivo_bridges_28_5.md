# Benchmark RENUVER — bridges_28_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1660 | 9.3% | 1.0000 | 1.0000 | 0.3929 | 0.3929 | 0.5641 | 0.5641 | 8.79 | 7.82 | +11.1% |
| 6 | 5381 | 4645 | 13.7% | 1.0000 | 1.0000 | 0.5714 | 0.5714 | 0.7273 | 0.7273 | 28.13 | 23.50 | +16.5% |
| 9 | 8961 | 7791 | 13.1% | 0.9412 | 0.8824 | 0.5714 | 0.5357 | 0.7111 | 0.6667 | 46.14 | 39.18 | +15.1% |
| 12 | 14711 | 13075 | 11.1% | 0.9412 | 0.9412 | 0.5714 | 0.5714 | 0.7111 | 0.7111 | 79.79 | 70.92 | +11.1% |
| 15 | 18844 | 16852 | 10.6% | 0.9444 | 0.9444 | 0.6071 | 0.6071 | 0.7391 | 0.7391 | 110.19 | 97.16 | +11.8% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
