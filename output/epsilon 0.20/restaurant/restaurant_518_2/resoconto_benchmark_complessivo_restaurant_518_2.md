# Benchmark RENUVER — restaurant_518_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 18 | 28.0% | 0.6000 | 0.5238 | 0.0290 | 0.0212 | 0.0552 | 0.0408 | 11.85 | 8.70 | +26.6% |
| 6 | 124 | 81 | 34.7% | 0.7167 | 0.6981 | 0.0830 | 0.0714 | 0.1488 | 0.1296 | 56.60 | 19.70 | +65.2% |
| 9 | 445 | 320 | 28.1% | 0.8169 | 0.8154 | 0.1120 | 0.1023 | 0.1969 | 0.1818 | 141.74 | 62.11 | +56.2% |
| 12 | 1262 | 912 | 27.7% | 0.7754 | 0.7609 | 0.2066 | 0.2027 | 0.3262 | 0.3201 | 1109.60 | 814.47 | +26.6% |
| 15 | 1961 | 1400 | 28.6% | 0.4088 | 0.4011 | 0.1429 | 0.1448 | 0.2117 | 0.2128 | 2059.25 | 1572.62 | +23.6% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
