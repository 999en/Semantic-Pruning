# Benchmark RENUVER — glass_22_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1277 | 15.5% | 0.5000 | 0.5000 | 0.1364 | 0.1364 | 0.2143 | 0.2143 | 3.40 | 2.95 | +13.1% |
| 6 | 5763 | 3878 | 32.7% | 0.5000 | 0.5000 | 0.1364 | 0.1364 | 0.2143 | 0.2143 | 7.69 | 6.32 | +17.9% |
| 9 | 11648 | 7093 | 39.1% | 0.5000 | 0.5000 | 0.1364 | 0.1364 | 0.2143 | 0.2143 | 10.96 | 8.93 | +18.5% |
| 12 | 18747 | 10508 | 43.9% | 0.4286 | 0.4286 | 0.1364 | 0.1364 | 0.2069 | 0.2069 | 14.35 | 11.00 | +23.4% |
| 15 | 27445 | 14326 | 47.8% | 0.4286 | 0.4286 | 0.1364 | 0.1364 | 0.2069 | 0.2069 | 16.97 | 16.19 | +4.6% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
