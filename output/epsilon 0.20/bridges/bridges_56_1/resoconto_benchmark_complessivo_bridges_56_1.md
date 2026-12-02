# Benchmark RENUVER — bridges_56_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1475 | 19.4% | 0.9630 | 1.0000 | 0.4643 | 0.4643 | 0.6265 | 0.6341 | 10.90 | 9.13 | +16.2% |
| 6 | 5381 | 3753 | 30.3% | 0.8824 | 0.8750 | 0.5357 | 0.5000 | 0.6667 | 0.6364 | 40.09 | 29.17 | +27.3% |
| 9 | 8961 | 5598 | 37.5% | 0.8684 | 0.8378 | 0.5893 | 0.5536 | 0.7021 | 0.6667 | 81.59 | 53.30 | +34.7% |
| 12 | 14711 | 9021 | 38.7% | 0.8286 | 0.8571 | 0.5179 | 0.5357 | 0.6374 | 0.6593 | 149.91 | 101.37 | +32.4% |
| 15 | 18844 | 11651 | 38.2% | 0.8286 | 0.8684 | 0.5179 | 0.5893 | 0.6374 | 0.7021 | 239.46 | 175.79 | +26.6% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
