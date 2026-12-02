# Benchmark RENUVER — restaurant_1555_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 18 | 28.0% | 0.5833 | 0.5833 | 0.0225 | 0.0225 | 0.0433 | 0.0433 | 8.66 | 7.87 | +9.1% |
| 6 | 124 | 64 | 48.4% | 0.6344 | 0.6196 | 0.0379 | 0.0367 | 0.0716 | 0.0692 | 38.79 | 15.54 | +59.9% |
| 9 | 445 | 244 | 45.2% | 0.6231 | 0.6538 | 0.0521 | 0.0547 | 0.0961 | 0.1009 | 116.35 | 49.67 | +57.3% |
| 12 | 1262 | 753 | 40.3% | 0.6523 | 0.6694 | 0.1556 | 0.1576 | 0.2513 | 0.2551 | 1153.70 | 730.86 | +36.7% |
| 15 | 1961 | 1172 | 40.2% | 0.4795 | 0.4755 | 0.1582 | 0.1563 | 0.2379 | 0.2352 | 2355.28 | 1431.85 | +39.2% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
