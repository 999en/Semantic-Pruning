# Benchmark RENUVER — restaurant_1037_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 22 | 12.0% | 0.6200 | 0.6042 | 0.0299 | 0.0280 | 0.0570 | 0.0535 | 9.57 | 8.48 | +11.4% |
| 6 | 124 | 80 | 35.5% | 0.6400 | 0.6316 | 0.0617 | 0.0579 | 0.1126 | 0.1060 | 44.87 | 19.51 | +56.5% |
| 9 | 445 | 295 | 33.7% | 0.7049 | 0.6949 | 0.0829 | 0.0791 | 0.1484 | 0.1420 | 140.05 | 64.08 | +54.2% |
| 12 | 1262 | 872 | 30.9% | 0.6516 | 0.6399 | 0.1803 | 0.1765 | 0.2825 | 0.2766 | 1234.70 | 882.60 | +28.5% |
| 15 | 1961 | 1335 | 31.9% | 0.4377 | 0.4309 | 0.1591 | 0.1562 | 0.2334 | 0.2293 | 2297.08 | 1561.87 | +32.0% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
