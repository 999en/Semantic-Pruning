# Benchmark RENUVER — glass_43_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 5763 | 4289 | 25.6% | 0.8333 | 0.8333 | 0.2326 | 0.2326 | 0.3636 | 0.3636 | 10.52 | 8.45 | +19.6% |
| 15 | 27445 | 14309 | 47.9% | 0.7692 | 0.7692 | 0.2326 | 0.2326 | 0.3571 | 0.3571 | 22.51 | 17.69 | +21.4% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
