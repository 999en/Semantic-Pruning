# Benchmark RENUVER — bridges_70_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1597 | 12.7% | 1.0000 | 1.0000 | 0.3714 | 0.3571 | 0.5417 | 0.5263 | 11.04 | 10.11 | +8.4% |
| 6 | 5381 | 4323 | 19.7% | 0.8286 | 0.8571 | 0.4143 | 0.4286 | 0.5524 | 0.5714 | 43.36 | 36.06 | +16.8% |
| 9 | 8961 | 7132 | 20.4% | 0.7500 | 0.7632 | 0.3857 | 0.4143 | 0.5094 | 0.5370 | 86.24 | 72.02 | +16.5% |
| 12 | 14711 | 11775 | 20.0% | 0.8919 | 0.8919 | 0.4714 | 0.4714 | 0.6168 | 0.6168 | 155.47 | 135.81 | +12.6% |
| 15 | 18844 | 15010 | 20.3% | 0.8919 | 0.8947 | 0.4714 | 0.4857 | 0.6168 | 0.6296 | 252.73 | 229.46 | +9.2% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
