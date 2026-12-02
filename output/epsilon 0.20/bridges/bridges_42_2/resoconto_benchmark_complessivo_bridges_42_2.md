# Benchmark RENUVER — bridges_42_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1417 | 22.6% | 1.0000 | 1.0000 | 0.4286 | 0.4286 | 0.6000 | 0.6000 | 10.76 | 8.18 | +23.9% |
| 6 | 5381 | 3842 | 28.6% | 0.7600 | 0.7600 | 0.4524 | 0.4524 | 0.5672 | 0.5672 | 36.51 | 25.52 | +30.1% |
| 9 | 8961 | 6240 | 30.4% | 0.7083 | 0.7500 | 0.4048 | 0.4286 | 0.5152 | 0.5455 | 67.03 | 45.59 | +32.0% |
| 12 | 14711 | 10281 | 30.1% | 0.8333 | 0.8846 | 0.4762 | 0.5476 | 0.6061 | 0.6765 | 110.23 | 78.94 | +28.4% |
| 15 | 18844 | 13128 | 30.3% | 0.8333 | 0.8846 | 0.4762 | 0.5476 | 0.6061 | 0.6765 | 167.01 | 123.39 | +26.1% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
