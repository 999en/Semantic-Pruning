# Benchmark RENUVER — restaurant_518_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 21 | 16.0% | 0.8261 | 0.8261 | 0.0367 | 0.0367 | 0.0702 | 0.0702 | 9.57 | 8.67 | +9.4% |
| 6 | 124 | 91 | 26.6% | 0.8125 | 0.8197 | 0.1004 | 0.0965 | 0.1787 | 0.1727 | 45.68 | 21.59 | +52.7% |
| 9 | 445 | 326 | 26.7% | 0.8706 | 0.8780 | 0.1429 | 0.1390 | 0.2454 | 0.2400 | 126.23 | 66.34 | +47.4% |
| 12 | 1262 | 908 | 28.1% | 0.7786 | 0.7626 | 0.2104 | 0.2046 | 0.3313 | 0.3227 | 938.50 | 683.36 | +27.2% |
| 15 | 1961 | 1394 | 28.9% | 0.4213 | 0.4068 | 0.1448 | 0.1390 | 0.2155 | 0.2072 | 1571.95 | 1106.36 | +29.6% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
