# Benchmark RENUVER — bridges_56_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1521 | 16.9% | 0.9615 | 0.9615 | 0.4464 | 0.4464 | 0.6098 | 0.6098 | 10.43 | 8.48 | +18.7% |
| 6 | 5381 | 4338 | 19.4% | 0.9655 | 0.9655 | 0.5000 | 0.5000 | 0.6588 | 0.6588 | 33.45 | 26.00 | +22.3% |
| 9 | 8961 | 6925 | 22.7% | 0.8824 | 0.8824 | 0.5357 | 0.5357 | 0.6667 | 0.6667 | 67.59 | 55.79 | +17.5% |
| 12 | 14711 | 11294 | 23.2% | 0.8824 | 0.8857 | 0.5357 | 0.5536 | 0.6667 | 0.6813 | 118.78 | 92.49 | +22.1% |
| 15 | 18844 | 14282 | 24.2% | 0.8788 | 0.8485 | 0.5179 | 0.5000 | 0.6517 | 0.6292 | 173.48 | 136.27 | +21.4% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
