# Resoconto aggregato famiglia restaurant

Dataset completati: **45/46**. Medie calcolate su 225 risultati dataset × soglia.

## Medie complessive

| Metrica | Σ | Σ' |
|---|---:|---:|
| Precision media | 0.6715 | 0.6632 |
| Recall media | 0.1209 | 0.1189 |
| F1 medio | 0.1953 | 0.1921 |
| Speedup medio | — | +37.7% |
| Pruning Ratio medio | — | 32.6% |

## Medie per soglia

| Soglia | Dataset | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 45 | 0.7071 | 0.6905 | 0.0400 | 0.0390 | 0.0751 | 0.0733 | +15.5% |
| 6 | 45 | 0.7520 | 0.7475 | 0.0915 | 0.0893 | 0.1610 | 0.1572 | +53.0% |
| 9 | 45 | 0.7806 | 0.7780 | 0.1252 | 0.1242 | 0.2131 | 0.2115 | +53.5% |
| 12 | 45 | 0.7192 | 0.7092 | 0.2014 | 0.1985 | 0.3134 | 0.3089 | +31.0% |
| 15 | 45 | 0.3989 | 0.3906 | 0.1467 | 0.1438 | 0.2137 | 0.2095 | +35.6% |

## Nota

Un dataset è considerato completato quando esistono tutti e cinque i report di benchmark delle soglie 3, 6, 9, 12 e 15. Le medie complessive pesano allo stesso modo ogni coppia dataset × soglia.
