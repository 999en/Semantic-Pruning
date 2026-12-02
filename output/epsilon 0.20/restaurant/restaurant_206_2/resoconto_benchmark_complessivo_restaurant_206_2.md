# Benchmark RENUVER — restaurant_206_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 21 | 16.0% | 0.8947 | 0.8947 | 0.0825 | 0.0825 | 0.1511 | 0.1511 | 11.15 | 9.70 | +13.1% |
| 6 | 124 | 86 | 30.6% | 0.9118 | 0.9118 | 0.1505 | 0.1505 | 0.2583 | 0.2583 | 54.43 | 21.43 | +60.6% |
| 9 | 445 | 284 | 36.2% | 0.9048 | 0.9048 | 0.1845 | 0.1845 | 0.3065 | 0.3065 | 132.68 | 48.09 | +63.8% |
| 12 | 1262 | 862 | 31.7% | 0.7183 | 0.7042 | 0.2476 | 0.2427 | 0.3682 | 0.3610 | 611.84 | 424.28 | +30.7% |
| 15 | 1961 | 1320 | 32.7% | 0.3415 | 0.3537 | 0.1359 | 0.1408 | 0.1944 | 0.2014 | 1069.20 | 694.10 | +35.1% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
