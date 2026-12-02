# Benchmark RENUVER — bridges_70_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1438 | 21.4% | 1.0000 | 0.9677 | 0.4429 | 0.4286 | 0.6139 | 0.5941 | 12.26 | 9.48 | +22.7% |
| 6 | 5381 | 4059 | 24.6% | 0.9167 | 0.9167 | 0.4714 | 0.4714 | 0.6226 | 0.6226 | 44.02 | 34.64 | +21.3% |
| 9 | 8961 | 6679 | 25.5% | 0.8095 | 0.8372 | 0.4857 | 0.5143 | 0.6071 | 0.6372 | 92.40 | 70.30 | +23.9% |
| 12 | 14711 | 11167 | 24.1% | 0.8049 | 0.8333 | 0.4714 | 0.5000 | 0.5946 | 0.6250 | 181.03 | 142.76 | +21.1% |
| 15 | 18844 | 14490 | 23.1% | 0.8095 | 0.8605 | 0.4857 | 0.5286 | 0.6071 | 0.6549 | 279.86 | 237.76 | +15.0% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
