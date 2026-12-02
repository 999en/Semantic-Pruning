# Benchmark RENUVER — bridges_56_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1448 | 20.9% | 1.0000 | 1.0000 | 0.4821 | 0.4643 | 0.6506 | 0.6341 | 12.52 | 10.09 | +19.4% |
| 6 | 5381 | 4058 | 24.6% | 0.9677 | 0.9667 | 0.5357 | 0.5179 | 0.6897 | 0.6744 | 38.84 | 30.11 | +22.5% |
| 9 | 8961 | 6622 | 26.1% | 0.8485 | 0.8529 | 0.5000 | 0.5179 | 0.6292 | 0.6444 | 73.59 | 60.45 | +17.9% |
| 12 | 14711 | 11094 | 24.6% | 0.8857 | 0.8857 | 0.5536 | 0.5536 | 0.6813 | 0.6813 | 132.91 | 115.88 | +12.8% |
| 15 | 18844 | 14198 | 24.7% | 0.9167 | 0.9167 | 0.5893 | 0.5893 | 0.7174 | 0.7174 | 202.88 | 167.79 | +17.3% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
