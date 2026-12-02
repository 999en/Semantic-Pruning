# Benchmark RENUVER — glass_86_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1188 | 21.4% | 0.3478 | 0.3478 | 0.0930 | 0.0930 | 0.1468 | 0.1468 | 3.90 | 3.17 | +18.6% |
| 6 | 5763 | 3816 | 33.8% | 0.3478 | 0.3478 | 0.0930 | 0.0930 | 0.1468 | 0.1468 | 10.23 | 7.02 | +31.4% |
| 9 | 11648 | 7027 | 39.7% | 0.3478 | 0.3478 | 0.0930 | 0.0930 | 0.1468 | 0.1468 | 15.17 | 9.68 | +36.2% |
| 12 | 18747 | 10249 | 45.3% | 0.3478 | 0.3478 | 0.0930 | 0.0930 | 0.1468 | 0.1468 | 20.26 | 11.73 | +42.1% |
| 15 | 27445 | 13940 | 49.2% | 0.3478 | 0.3478 | 0.0930 | 0.0930 | 0.1468 | 0.1468 | 25.41 | 14.27 | +43.9% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
