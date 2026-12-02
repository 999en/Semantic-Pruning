# Benchmark RENUVER — bridges_70_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1506 | 17.7% | 0.9600 | 0.9565 | 0.3429 | 0.3143 | 0.5053 | 0.4731 | 13.15 | 10.88 | +17.3% |
| 6 | 5381 | 4175 | 22.4% | 0.9032 | 0.9000 | 0.4000 | 0.3857 | 0.5545 | 0.5400 | 46.05 | 46.08 | -0.1% |
| 9 | 8961 | 6630 | 26.0% | 0.8649 | 0.8919 | 0.4571 | 0.4714 | 0.5981 | 0.6168 | 91.91 | 70.00 | +23.8% |
| 12 | 14711 | 10628 | 27.8% | 0.8611 | 0.8947 | 0.4429 | 0.4857 | 0.5849 | 0.6296 | 155.48 | 112.86 | +27.4% |
| 15 | 18844 | 13369 | 29.1% | 0.8919 | 0.8718 | 0.4714 | 0.4857 | 0.6168 | 0.6239 | 201.06 | 149.19 | +25.8% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
