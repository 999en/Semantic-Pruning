# Benchmark RENUVER — bridges_28_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1632 | 10.8% | 1.0000 | 0.9167 | 0.4643 | 0.3929 | 0.6341 | 0.5500 | 9.40 | 8.33 | +11.4% |
| 6 | 5381 | 4547 | 15.5% | 0.9375 | 0.9333 | 0.5357 | 0.5000 | 0.6818 | 0.6512 | 25.21 | 22.97 | +8.9% |
| 9 | 8961 | 7424 | 17.2% | 0.9000 | 0.8947 | 0.6429 | 0.6071 | 0.7500 | 0.7234 | 45.66 | 39.24 | +14.1% |
| 12 | 14711 | 12449 | 15.4% | 0.9048 | 0.9048 | 0.6786 | 0.6786 | 0.7755 | 0.7755 | 77.99 | 70.39 | +9.7% |
| 15 | 18844 | 15957 | 15.3% | 0.9048 | 0.9048 | 0.6786 | 0.6786 | 0.7755 | 0.7755 | 119.92 | 106.28 | +11.4% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
