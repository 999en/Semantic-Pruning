# Benchmark RENUVER — glass_107_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1018 | 32.6% | 0.7037 | 0.6667 | 0.1776 | 0.1682 | 0.2836 | 0.2687 | 3.82 | 2.91 | +23.9% |
| 6 | 5763 | 3079 | 46.6% | 0.6429 | 0.6071 | 0.1682 | 0.1589 | 0.2667 | 0.2519 | 9.21 | 6.81 | +26.1% |
| 9 | 11648 | 5408 | 53.6% | 0.6429 | 0.6429 | 0.1682 | 0.1682 | 0.2667 | 0.2667 | 13.95 | 9.82 | +29.6% |
| 12 | 18747 | 7870 | 58.0% | 0.6429 | 0.6429 | 0.1682 | 0.1682 | 0.2667 | 0.2667 | 18.66 | 11.95 | +35.9% |
| 15 | 27445 | 10446 | 61.9% | 0.6786 | 0.6429 | 0.1776 | 0.1682 | 0.2815 | 0.2667 | 23.94 | 14.43 | +39.7% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
