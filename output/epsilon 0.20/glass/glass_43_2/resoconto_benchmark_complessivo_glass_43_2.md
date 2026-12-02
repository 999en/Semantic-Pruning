# Benchmark RENUVER — glass_43_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1246 | 17.5% | 0.5333 | 0.5333 | 0.1860 | 0.1860 | 0.2759 | 0.2759 | 3.50 | 2.94 | +16.0% |
| 6 | 5763 | 3669 | 36.3% | 0.6000 | 0.5333 | 0.2093 | 0.1860 | 0.3103 | 0.2759 | 7.82 | 6.34 | +18.9% |
| 9 | 11648 | 6337 | 45.6% | 0.6000 | 0.6000 | 0.2093 | 0.2093 | 0.3103 | 0.3103 | 11.44 | 8.78 | +23.3% |
| 12 | 18747 | 8796 | 53.1% | 0.6000 | 0.6000 | 0.2093 | 0.2093 | 0.3103 | 0.3103 | 14.84 | 11.18 | +24.6% |
| 15 | 27445 | 11997 | 56.3% | 0.6000 | 0.6000 | 0.2093 | 0.2093 | 0.3103 | 0.3103 | 17.35 | 12.81 | +26.2% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
