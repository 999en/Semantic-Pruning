# Benchmark RENUVER — bridges_28_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9 | 8961 | 7778 | 13.2% | 0.9412 | 0.8824 | 0.5714 | 0.5357 | 0.7111 | 0.6667 | 84.54 | 62.14 | +26.5% |
| 15 | 18844 | 16819 | 10.7% | 0.9444 | 0.9444 | 0.6071 | 0.6071 | 0.7391 | 0.7391 | 108.62 | 89.45 | +17.6% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
