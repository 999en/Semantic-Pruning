# Benchmark RENUVER — glass_43_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1212 | 19.8% | 0.6875 | 0.6875 | 0.2558 | 0.2558 | 0.3729 | 0.3729 | 3.33 | 2.90 | +12.8% |
| 6 | 5763 | 3564 | 38.2% | 0.6875 | 0.6875 | 0.2558 | 0.2558 | 0.3729 | 0.3729 | 7.94 | 6.33 | +20.4% |
| 9 | 11648 | 6506 | 44.1% | 0.6875 | 0.6875 | 0.2558 | 0.2558 | 0.3729 | 0.3729 | 12.06 | 9.30 | +22.9% |
| 12 | 18747 | 9552 | 49.0% | 0.6875 | 0.6875 | 0.2558 | 0.2558 | 0.3729 | 0.3729 | 14.91 | 11.23 | +24.7% |
| 15 | 27445 | 13101 | 52.3% | 0.6875 | 0.6875 | 0.2558 | 0.2558 | 0.3729 | 0.3729 | 17.60 | 13.28 | +24.5% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
