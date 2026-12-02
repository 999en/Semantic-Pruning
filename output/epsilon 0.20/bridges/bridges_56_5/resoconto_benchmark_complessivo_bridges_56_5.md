# Benchmark RENUVER — bridges_56_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1483 | 19.0% | 0.9412 | 0.9394 | 0.5714 | 0.5536 | 0.7111 | 0.6966 | 13.44 | 11.49 | +14.5% |
| 6 | 5381 | 3862 | 28.2% | 0.8462 | 0.8462 | 0.5893 | 0.5893 | 0.6947 | 0.6947 | 44.33 | 34.47 | +22.2% |
| 9 | 8961 | 6244 | 30.3% | 0.8293 | 0.8250 | 0.6071 | 0.5893 | 0.7010 | 0.6875 | 86.34 | 65.30 | +24.4% |
| 12 | 14711 | 10238 | 30.4% | 0.8537 | 0.8293 | 0.6250 | 0.6071 | 0.7216 | 0.7010 | 146.31 | 108.00 | +26.2% |
| 15 | 18844 | 13227 | 29.8% | 0.8537 | 0.8372 | 0.6250 | 0.6429 | 0.7216 | 0.7273 | 211.74 | 162.65 | +23.2% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
