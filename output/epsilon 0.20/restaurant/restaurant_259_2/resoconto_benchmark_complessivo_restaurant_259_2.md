# Benchmark RENUVER — restaurant_259_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 21 | 16.0% | 0.7273 | 0.7273 | 0.0309 | 0.0309 | 0.0593 | 0.0593 | 8.88 | 6.66 | +25.0% |
| 6 | 124 | 72 | 41.9% | 0.6944 | 0.6857 | 0.0965 | 0.0927 | 0.1695 | 0.1633 | 43.81 | 10.32 | +76.5% |
| 9 | 445 | 270 | 39.3% | 0.7660 | 0.7660 | 0.1390 | 0.1390 | 0.2353 | 0.2353 | 103.70 | 35.76 | +65.5% |
| 12 | 1262 | 799 | 36.7% | 0.7910 | 0.7910 | 0.2046 | 0.2046 | 0.3252 | 0.3252 | 606.03 | 426.46 | +29.6% |
| 15 | 1961 | 1238 | 36.9% | 0.2738 | 0.2558 | 0.0888 | 0.0849 | 0.1341 | 0.1275 | 944.69 | 632.61 | +33.0% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
