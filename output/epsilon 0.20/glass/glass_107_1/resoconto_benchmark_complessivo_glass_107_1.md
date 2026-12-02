# Benchmark RENUVER — glass_107_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1106 | 26.8% | 0.7879 | 0.7879 | 0.2430 | 0.2430 | 0.3714 | 0.3714 | 3.75 | 2.71 | +27.7% |
| 6 | 5763 | 3426 | 40.6% | 0.7879 | 0.7879 | 0.2430 | 0.2430 | 0.3714 | 0.3714 | 8.98 | 5.64 | +37.2% |
| 9 | 11648 | 6359 | 45.4% | 0.7879 | 0.7879 | 0.2430 | 0.2430 | 0.3714 | 0.3714 | 13.85 | 8.30 | +40.1% |
| 12 | 18747 | 9485 | 49.4% | 0.7879 | 0.7879 | 0.2430 | 0.2430 | 0.3714 | 0.3714 | 18.77 | 10.84 | +42.2% |
| 15 | 27445 | 12961 | 52.8% | 0.7879 | 0.7879 | 0.2430 | 0.2430 | 0.3714 | 0.3714 | 23.28 | 13.76 | +40.9% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
