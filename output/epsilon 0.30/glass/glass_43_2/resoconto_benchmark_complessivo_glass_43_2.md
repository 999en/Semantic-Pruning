# Benchmark RENUVER — glass_43_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 5763 | 3435 | 40.4% | 0.6000 | 0.5333 | 0.2093 | 0.1860 | 0.3103 | 0.2759 | 9.46 | 6.60 | +30.2% |
| 15 | 27445 | 10956 | 60.1% | 0.6000 | 0.5333 | 0.2093 | 0.1860 | 0.3103 | 0.2759 | 21.75 | 15.38 | +29.3% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
