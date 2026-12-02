# Benchmark RENUVER — restaurant_206_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 17 | 32.0% | 0.6667 | 0.6667 | 0.0485 | 0.0485 | 0.0905 | 0.0905 | 10.69 | 9.56 | +10.6% |
| 6 | 124 | 63 | 49.2% | 0.6875 | 0.7097 | 0.1068 | 0.1068 | 0.1849 | 0.1857 | 54.73 | 16.65 | +69.6% |
| 9 | 445 | 277 | 37.8% | 0.8095 | 0.8095 | 0.1650 | 0.1650 | 0.2742 | 0.2742 | 121.34 | 42.07 | +65.3% |
| 12 | 1262 | 838 | 33.6% | 0.7119 | 0.6949 | 0.2039 | 0.1990 | 0.3170 | 0.3094 | 628.70 | 422.37 | +32.8% |
| 15 | 1961 | 1304 | 33.5% | 0.3947 | 0.3418 | 0.1456 | 0.1311 | 0.2128 | 0.1895 | 1094.86 | 695.02 | +36.5% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
