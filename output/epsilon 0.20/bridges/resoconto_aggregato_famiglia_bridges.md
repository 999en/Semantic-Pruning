# Resoconto aggregato famiglia bridges

Dataset completati: **25/25**. Medie calcolate su 125 risultati dataset × soglia.

## Medie complessive

| Metrica | Σ | Σ' |
|---|---:|---:|
| Precision media | 0.9155 | 0.9196 |
| Recall media | 0.5200 | 0.5211 |
| F1 medio | 0.6570 | 0.6584 |
| Speedup medio | — | +17.7% |
| Pruning Ratio medio | — | 19.6% |

## Medie per soglia

| Soglia | Dataset | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 0.9899 | 0.9883 | 0.4304 | 0.4184 | 0.5965 | 0.5845 | +13.1% |
| 6 | 25 | 0.9218 | 0.9211 | 0.5106 | 0.5042 | 0.6532 | 0.6476 | +17.6% |
| 9 | 25 | 0.8782 | 0.8813 | 0.5441 | 0.5441 | 0.6679 | 0.6691 | +19.4% |
| 12 | 25 | 0.8945 | 0.9042 | 0.5583 | 0.5682 | 0.6842 | 0.6947 | +19.2% |
| 15 | 25 | 0.8933 | 0.9032 | 0.5568 | 0.5705 | 0.6829 | 0.6963 | +19.2% |

## Nota

Un dataset è considerato completato quando esistono tutti e cinque i report di benchmark delle soglie 3, 6, 9, 12 e 15. Le medie complessive pesano allo stesso modo ogni coppia dataset × soglia.
