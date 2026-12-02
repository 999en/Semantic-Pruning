# Benchmark RENUVER — restaurant_1555_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 22 | 12.0% | 0.6596 | 0.6522 | 0.0199 | 0.0193 | 0.0387 | 0.0375 | 8.22 | 7.23 | +12.1% |
| 6 | 124 | 91 | 26.6% | 0.7250 | 0.7162 | 0.0373 | 0.0341 | 0.0709 | 0.0651 | 36.56 | 16.85 | +53.9% |
| 9 | 445 | 330 | 25.8% | 0.7222 | 0.7157 | 0.0502 | 0.0469 | 0.0938 | 0.0881 | 104.71 | 57.65 | +44.9% |
| 12 | 1262 | 914 | 27.6% | 0.6657 | 0.6648 | 0.1537 | 0.1518 | 0.2497 | 0.2471 | 1103.43 | 808.78 | +26.7% |
| 15 | 1961 | 1401 | 28.6% | 0.5072 | 0.5000 | 0.1576 | 0.1543 | 0.2404 | 0.2359 | 2177.52 | 1537.55 | +29.4% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
