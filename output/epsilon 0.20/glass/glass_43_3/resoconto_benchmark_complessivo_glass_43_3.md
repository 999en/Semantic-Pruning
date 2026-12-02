# Benchmark RENUVER — glass_43_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1313 | 13.1% | 0.8333 | 0.8333 | 0.2326 | 0.2326 | 0.3636 | 0.3636 | 3.82 | 3.04 | +20.6% |
| 6 | 5763 | 4413 | 23.4% | 0.8333 | 0.8333 | 0.2326 | 0.2326 | 0.3636 | 0.3636 | 7.97 | 7.02 | +11.9% |
| 9 | 11648 | 7925 | 32.0% | 0.8333 | 0.8333 | 0.2326 | 0.2326 | 0.3636 | 0.3636 | 10.83 | 9.47 | +12.6% |
| 12 | 18747 | 11198 | 40.3% | 0.7692 | 0.7692 | 0.2326 | 0.2326 | 0.3571 | 0.3571 | 14.31 | 11.88 | +17.0% |
| 15 | 27445 | 15211 | 44.6% | 0.7692 | 0.7692 | 0.2326 | 0.2326 | 0.3571 | 0.3571 | 17.00 | 14.05 | +17.4% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
