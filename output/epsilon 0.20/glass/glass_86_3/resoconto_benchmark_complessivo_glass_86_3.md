# Benchmark RENUVER — glass_86_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1222 | 19.1% | 0.5385 | 0.5385 | 0.1628 | 0.1628 | 0.2500 | 0.2500 | 4.39 | 3.69 | +16.0% |
| 6 | 5763 | 3700 | 35.8% | 0.5357 | 0.5357 | 0.1744 | 0.1744 | 0.2632 | 0.2632 | 10.03 | 6.93 | +30.9% |
| 9 | 11648 | 6774 | 41.8% | 0.5357 | 0.5357 | 0.1744 | 0.1744 | 0.2632 | 0.2632 | 14.59 | 9.67 | +33.7% |
| 12 | 18747 | 9562 | 49.0% | 0.5357 | 0.5357 | 0.1744 | 0.1744 | 0.2632 | 0.2632 | 19.83 | 12.70 | +36.0% |
| 15 | 27445 | 12882 | 53.1% | 0.5172 | 0.5172 | 0.1744 | 0.1744 | 0.2609 | 0.2609 | 24.75 | 14.67 | +40.7% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
