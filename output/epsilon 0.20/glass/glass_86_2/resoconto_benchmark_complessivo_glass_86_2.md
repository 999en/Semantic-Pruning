# Benchmark RENUVER — glass_86_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1202 | 20.5% | 0.5652 | 0.5217 | 0.1512 | 0.1395 | 0.2385 | 0.2202 | 3.89 | 3.32 | +14.7% |
| 6 | 5763 | 3562 | 38.2% | 0.5652 | 0.5217 | 0.1512 | 0.1395 | 0.2385 | 0.2202 | 8.92 | 6.55 | +26.6% |
| 9 | 11648 | 6396 | 45.1% | 0.5652 | 0.5652 | 0.1512 | 0.1512 | 0.2385 | 0.2385 | 13.97 | 8.74 | +37.4% |
| 12 | 18747 | 9231 | 50.8% | 0.5652 | 0.5652 | 0.1512 | 0.1512 | 0.2385 | 0.2385 | 18.77 | 10.99 | +41.5% |
| 15 | 27445 | 12237 | 55.4% | 0.5652 | 0.5652 | 0.1512 | 0.1512 | 0.2385 | 0.2385 | 23.39 | 13.59 | +41.9% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
