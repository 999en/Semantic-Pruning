# Benchmark RENUVER — restaurant_518_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 22 | 12.0% | 0.7857 | 0.7857 | 0.0425 | 0.0425 | 0.0806 | 0.0806 | 11.75 | 10.91 | +7.1% |
| 6 | 124 | 73 | 41.1% | 0.8000 | 0.8000 | 0.1004 | 0.1004 | 0.1784 | 0.1784 | 59.05 | 24.17 | +59.1% |
| 9 | 445 | 286 | 35.7% | 0.7778 | 0.7805 | 0.1216 | 0.1236 | 0.2104 | 0.2133 | 156.69 | 66.38 | +57.6% |
| 12 | 1262 | 865 | 31.5% | 0.7248 | 0.7047 | 0.2085 | 0.2027 | 0.3238 | 0.3148 | 1031.85 | 746.85 | +27.6% |
| 15 | 1961 | 1322 | 32.6% | 0.3874 | 0.3854 | 0.1429 | 0.1429 | 0.2087 | 0.2085 | 1587.61 | 1035.72 | +34.8% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
