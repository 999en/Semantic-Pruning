# Benchmark RENUVER — restaurant_259_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 22 | 12.0% | 0.7333 | 0.7333 | 0.0425 | 0.0425 | 0.0803 | 0.0803 | 10.94 | 9.82 | +10.3% |
| 6 | 124 | 87 | 29.8% | 0.8333 | 0.8250 | 0.1351 | 0.1274 | 0.2326 | 0.2207 | 55.33 | 30.13 | +45.5% |
| 9 | 445 | 295 | 33.7% | 0.8545 | 0.8491 | 0.1815 | 0.1737 | 0.2994 | 0.2885 | 129.93 | 65.87 | +49.3% |
| 12 | 1262 | 919 | 27.2% | 0.7857 | 0.7805 | 0.2548 | 0.2471 | 0.3848 | 0.3754 | 676.90 | 495.30 | +26.8% |
| 15 | 1961 | 1385 | 29.4% | 0.4352 | 0.4220 | 0.1815 | 0.1776 | 0.2561 | 0.2500 | 1348.78 | 922.99 | +31.6% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
