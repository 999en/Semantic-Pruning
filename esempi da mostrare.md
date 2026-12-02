# Esempi da mostrare

Selezione di 10 casi sui 475 report di benchmark disponibili.
Coprono le famiglie restaurant, bridges e glass e tutte le soglie 3, 6, 9, 12 e 15.

Le spiegazioni indicate con “Perché si ottiene questo risultato?” sono ipotesi plausibili basate su numero di regole, copertura, celle mancanti e comportamento del RENUVER.

---

## Casi positivi

### restaurant_104_4, soglia 12

**Cosa mostra:** il pruning riduce le regole del 39.5% e migliora Precision, Recall e F1; il tempo scende del 50.2%.

**Perché è stato scelto:** è il caso positivo più netto, non c’è compromesso perché tutte le metriche migliorano.

**Cosa va detto:** regole 1262 → 764; Precision 0.8485 → 0.8788; Recall 0.2692 → 0.2788; F1 0.4088 → 0.4234; tempo 318.61 s → 158.63 s; speedup +50.2%.

**Perché si ottiene questo risultato?**
Probabilmente la riduzione elimina molte varianti equivalenti e lascia rappresentanti più stabili, riducendo il numero di regole che RENUVER deve considerare. Il guadagno di F1 può dipendere da quali regole vengono rimosse e da quali donatori vengono scelti alla fine.

---

### restaurant_52_2, soglia 9

**Cosa mostra:** il pruning riduce le regole del 47.9% e il tempo dell’85.9%, senza alcuna perdita di Precision, Recall o F1.

**Perché è stato scelto:** è il caso più pulito per mostrare il miglior rapporto tra speedup e qualità.

**Cosa va detto:** regole 445 → 232; Precision 0.8333 → 0.8333; Recall 0.1923 → 0.1923; F1 0.3125 → 0.3125; tempo 80.36 s → 11.35 s; speedup +85.9%.

**Perché si ottiene questo risultato?**
Le regole rimosse erano equivalenti sul dominio valutabile, quindi il comportamento sui donatori non cambia e le metriche restano identiche. Il forte calo del tempo è plausibile perché il RENUVER deve elaborare meno regole.

---

### restaurant_155_4, soglia 15

**Cosa mostra:** su un dataset denso e con soglia alta, il pruning riduce le regole del 29.7% e il tempo del 43.0%, lasciando invariate tutte le metriche.

**Perché è stato scelto:** è un caso positivo su un dataset con molte regole, quindi mostra il comportamento su una configurazione più grande.

**Cosa va detto:** regole 1961 → 1378; Precision 0.2364 → 0.2364; Recall 0.0839 → 0.0839; F1 0.1238 → 0.1238; tempo 944.18 s → 538.30 s; speedup +43.0%.

**Perché si ottiene questo risultato?**
A soglia alta RENUVER genera molte regole simili, il pruning ne rimuove una parte senza cambiare i donatori ammessi. Poiché le metriche restano invariate, le imputazioni prodotte sono le stesse. Il tempo diminuisce perché RENUVER ha meno regole da valutare. La F1 assoluta resta bassa, ma il pruning non la peggiora.

---

### glass_86_4, soglia 15

**Cosa mostra:** anche su glass, dataset molto grande, il pruning elimina il 54.5% delle regole e dimezza circa il tempo, senza perdita di qualità.

**Perché è stato scelto:** mostra che il comportamento non è limitato a restaurant e copre una terza famiglia.

**Cosa va detto:** regole 27445 → 12476; Precision 0.6400 → 0.6400; Recall 0.1860 → 0.1860; F1 0.2883 → 0.2883; tempo 21.84 s → 10.96 s; speedup +49.8%.

**Perché si ottiene questo risultato?**
Il dataset ha un numero molto elevato di regole, molte sono varianti equivalenti e vengono fuse in una rappresentante. Le metriche restano uguali perché il comportamento sui donatori è preservato. Il tempo scende sempre perché RENUVER elabora meno regole. Glass ha poche celle mancanti rispetto a restaurant, quindi le metriche sono più sensibili a pochi cambiamenti.

---

### bridges_42_2, soglia 12

**Cosa mostra:** su bridges il pruning non solo mantiene la qualità, ma la migliora: F1 da 0.6061 a 0.6765, con speedup +28.4%.

**Perché è stato scelto:** è il caso migliore per mostrare un guadagno di qualità, non solo un mantenimento.

**Cosa va detto:** regole 14711 → 10281; Precision 0.8333 → 0.8846; Recall 0.4762 → 0.5476; F1 0.6061 → 0.6765; tempo 110.23 s → 78.94 s; speedup +28.4%.

**Perché si ottiene questo risultato?**
Il pruning non garantisce che le imputazioni finali restino identiche.  In questo caso la nuova configurazione ha prodotto più imputazioni corrette, ma il guadagno può dipendere dalla specifica distribuzione dei valori mancanti e dalla scelta delle rappresentanti.

---

## Casi con compromesso

### restaurant_104_5, soglia 6

**Cosa mostra:** il pruning riduce le regole del 46.0% e il tempo del 73.6%, ma perde circa 0.015 di F1.

**Perché è stato scelto:** è il caso più adatto per mostrare un compromesso piccolo e quantificabile.

**Cosa va detto:** regole 124 → 67; Precision 0.9231 → 0.9167; Recall 0.1154 → 0.1058; F1 0.2051 → 0.1897; tempo 46.35 s → 12.25 s; speedup +73.6%.

**Perché si ottiene questo risultato?**
La potatura rimuove regole che, pur essendo equivalenti sui donatori ammessi, possono contribuire a scelte leggermente diverse da parte di RENUVER. Qui una cella corretta in meno basta a far scendere le metriche. Il guadagno di tempo è netto, ma il compromesso sulla qualità non è nullo.

---

## Casi negativi o limiti

### restaurant_155_2, soglia 6

**Cosa mostra:** speedup elevato, ma perdita netta di qualità: F1 da 0.2099 a 0.1676 e Recall da 0.1226 a 0.0968.

**Perché è stato scelto:** serve a mostrare che un tempo più basso non basta infatti il pruning può peggiorare il risultato.

**Cosa va detto:** regole 124 → 51; Precision 0.7308 → 0.6250; Recall 0.1226 → 0.0968; F1 0.2099 → 0.1676; tempo 43.58 s → 14.52 s; speedup +66.7%.

**Perché si ottiene questo risultato?**
La riduzione è molto aggressiva: restano 51 regole su 124. Alcune regole rimosse probabilmente contribuivano a imputazioni corrette, con meno alternative RENUVER sceglie donatori diversi e sbaglia più celle. Il tempo migliora, ma la perdita di Precision e Recall è significativa.

---

### bridges_28_4, soglia 9

**Cosa mostra:** il pruning elimina il 13.4% delle regole, guadagna solo l’11.7% di tempo e peggiora molto la qualità (F1 da 0.7391 a 0.6522).

**Perché è stato scelto:** è il caso negativo più forte. Un guadagno di tempo modesto non giustifica una perdita di qualità così alta.

**Cosa va detto:** regole 8961 → 7756; Precision 0.9444 → 0.8333; Recall 0.6071 → 0.5357; F1 0.7391 → 0.6522; tempo 49.14 s → 43.40 s; speedup +11.7%.

**Perché si ottiene questo risultato?**
Il dataset ha solo 28 celle mancanti: basta sbagliarne due in più per far crollare F1 e Recall. La potatura ha rimosso poche regole, ma sono sufficienti a cambiare le scelte di RENUVER. Il guadagno di tempo è ridotto proprio perché le regole rimosse sono poche, il costo in qualità è invece amplificato dal numero ridotto di celle valutate.

---

### bridges_14_2, soglia 3

**Cosa mostra:** il pruning riduce le regole del 4.5%, lascia invariate tutte le metriche e non produce speedup, infatti abbiamo -1.5%.

**Perché è stato scelto:** è il caso neutro/negativo sul tempo: dimostra che non tutte le potature producono un vantaggio misurabile.

**Cosa va detto:** regole 1830 → 1748; Precision 1.0000 → 1.0000; Recall 0.5000 → 0.5000; F1 0.6667 → 0.6667; tempo 8.13 s → 8.25 s; speedup -1.5%.

**Perché si ottiene questo risultato?**
La riduzione è piccola, solo 82 regole su 1830, e il tempo totale è breve. In queste condizioni il costo fisso del processo RENUVER e la variabilità della misura possono pesare più della riduzione delle regole. Le metriche restano identiche perché il comportamento sui donatori non cambia. 
---

### glass_22_4, soglia 15

**Cosa mostra:** il pruning elimina il 47.8% delle regole, ma il tempo scende solo del 4.6%, senza cambiare le metriche.

**Perché è stato scelto:** è il caso limite in cui la riduzione delle regole non si traduce in una riduzione proporzionale del tempo.

**Cosa va detto:** regole 27445 → 14326; Precision 0.4286 → 0.4286; Recall 0.1364 → 0.1364; F1 0.2069 → 0.2069; tempo 16.97 s → 16.19 s; speedup +4.6%.

**Perché si ottiene questo risultato?**
Il tempo di RENUVER non dipende solo dal numero di regole, ci sono fasi di inizializzazione, lettura e gestione del dataset che restano costanti. Inoltre il tempo complessivo è breve, quindi piccole variazioni incidono molto.
