# Benchmark RENUVER — glass_107_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1288 | 14.8% | 0.6486 | 0.6216 | 0.2243 | 0.2150 | 0.3333 | 0.3194 | 3.67 | 3.48 | +5.2% |
| 6 | 5763 | 3932 | 31.8% | 0.6486 | 0.6216 | 0.2243 | 0.2150 | 0.3333 | 0.3194 | 8.89 | 7.30 | +18.0% |
| 9 | 11648 | 6954 | 40.3% | 0.6486 | 0.6486 | 0.2243 | 0.2243 | 0.3333 | 0.3333 | 14.71 | 10.13 | +31.2% |
| 12 | 18747 | 10000 | 46.7% | 0.6486 | 0.6486 | 0.2243 | 0.2243 | 0.3333 | 0.3333 | 19.08 | 13.57 | +28.9% |
| 15 | 27445 | 13453 | 51.0% | 0.6486 | 0.6486 | 0.2243 | 0.2243 | 0.3333 | 0.3333 | 24.52 | 16.20 | +33.9% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
