# Benchmark RENUVER — glass_86_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1152 | 23.8% | 0.6400 | 0.6250 | 0.1860 | 0.1744 | 0.2883 | 0.2727 | 3.88 | 2.99 | +23.0% |
| 6 | 5763 | 3581 | 37.9% | 0.6400 | 0.6400 | 0.1860 | 0.1860 | 0.2883 | 0.2883 | 8.55 | 5.27 | +38.4% |
| 9 | 11648 | 6403 | 45.0% | 0.6400 | 0.6400 | 0.1860 | 0.1860 | 0.2883 | 0.2883 | 13.42 | 6.91 | +48.5% |
| 12 | 18747 | 9171 | 51.1% | 0.6400 | 0.6400 | 0.1860 | 0.1860 | 0.2883 | 0.2883 | 17.50 | 9.52 | +45.6% |
| 15 | 27445 | 12476 | 54.5% | 0.6400 | 0.6400 | 0.1860 | 0.1860 | 0.2883 | 0.2883 | 21.84 | 10.96 | +49.8% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
