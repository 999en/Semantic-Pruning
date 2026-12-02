# Benchmark RENUVER — bridges_56_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1473 | 19.5% | 0.9500 | 1.0000 | 0.3393 | 0.3214 | 0.5000 | 0.4865 | 10.10 | 8.34 | +17.5% |
| 6 | 5381 | 3784 | 29.7% | 0.9667 | 0.9667 | 0.5179 | 0.5179 | 0.6744 | 0.6744 | 39.12 | 28.16 | +28.0% |
| 9 | 8961 | 6054 | 32.4% | 0.9167 | 0.9167 | 0.5893 | 0.5893 | 0.7174 | 0.7174 | 82.84 | 58.20 | +29.7% |
| 12 | 14711 | 9612 | 34.7% | 0.9730 | 0.9730 | 0.6429 | 0.6429 | 0.7742 | 0.7742 | 136.13 | 98.56 | +27.6% |
| 15 | 18844 | 12385 | 34.3% | 0.9730 | 0.9722 | 0.6429 | 0.6250 | 0.7742 | 0.7609 | 191.88 | 135.27 | +29.5% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
