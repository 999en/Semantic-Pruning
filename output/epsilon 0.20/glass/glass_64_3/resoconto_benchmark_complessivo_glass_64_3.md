# Benchmark RENUVER — glass_64_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1219 | 19.3% | 0.4737 | 0.4737 | 0.1406 | 0.1406 | 0.2169 | 0.2169 | 3.83 | 3.43 | +10.4% |
| 6 | 5763 | 3919 | 32.0% | 0.5789 | 0.5789 | 0.1719 | 0.1719 | 0.2651 | 0.2651 | 8.12 | 6.55 | +19.3% |
| 9 | 11648 | 7236 | 37.9% | 0.5789 | 0.5789 | 0.1719 | 0.1719 | 0.2651 | 0.2651 | 12.13 | 8.79 | +27.5% |
| 12 | 18747 | 10706 | 42.9% | 0.5500 | 0.5500 | 0.1719 | 0.1719 | 0.2619 | 0.2619 | 16.07 | 11.64 | +27.5% |
| 15 | 27445 | 14489 | 47.2% | 0.5500 | 0.5500 | 0.1719 | 0.1719 | 0.2619 | 0.2619 | 19.70 | 14.31 | +27.4% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
