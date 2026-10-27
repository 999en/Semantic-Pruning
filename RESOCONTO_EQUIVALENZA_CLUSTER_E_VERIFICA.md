## 1. L'Intuizione di Base: L'Equivalenza Logica ($R_1 \Leftrightarrow R_2$)

La prima domanda a cui rispondere è: *quando possiamo dire che due RFD dicono la stessa identica cosa, cioè che sono semanticamente identiche?*

Due affermazioni sono equivalenti se **si implicano a vicenda**:

$$
R_1 \Rightarrow R_2 \quad \text{e} \quad R_2 \Rightarrow R_1
$$

### Come avvengono i confronti in RENUVER:

In RENUVER, il confronto tra righe ha una struttura ben precisa:

- La **prima tupla ($t_{\text{inc}}$)** è **la tupla incompleta** che ha un valore mancante (`?`).
- La **seconda tupla ($t_{\text{don}}$)** è una **tupla candidata donatrice** presente nel dataset da cui cerchiamo di estrarre e copiare il valore.

Una RFD ammette la coppia $(t_{\text{inc}}, t_{\text{don}})$ se la distanza tra le due tuple su ciascun attributo della premessa rispetta la rispettiva soglia.

Due RFD dicono la stessa cosa se, per qualsiasi tupla incompleta $t_{\text{inc}}$, **ammettono lo stesso identico insieme di tuple candidate donatrici $t_{\text{don}}$** all'imputazione.

---

### Esempio Con Tupla Incompleta, le Candidate e la "Condizione Ridondante"

Consideriamo un ipotetico scenario con una tupla incompleta $t_{\text{inc}}$ e due potenziali candidate presenti nel database:

| Ruolo | ID | Nome | Indirizzo | Tipo | Città |
| --- | --- | --- | --- | --- | --- |
| **Incompleta ($t_{\text{inc}}$)** | **0** | Sushi | Via Roma 10 | giapponese | **? (MANCANTE)** |
| *Candidata ($t_1$)* | **1** | Sushi Bar | Corso Como 1 | giapponese | Milano |
| *Altra ($t_2$)* | **2** | Trattoria da Mario | Via Napoli 30 | italiano | Napoli |

Confrontiamo ora due regole con `Città` a destra (RHS):

- **$R_1$**: `Se dist(Nome) <= 5 --> dist(Città) <= 0`
- **$R_2$**: `Se dist(Nome) <= 5 E dist(Tipo) <= 1 --> dist(Città) <= 0`

Sintatticamente $R_2$ ha una condizione in più (`dist(Tipo) <= 1`). Vediamo cosa succede nel valutare la candidata $t_1$ per la tupla $t_{\text{inc}}$:

1. **$R_1 \Rightarrow R_2$**:
    - Tra $t_{\text{inc}}$ e $t_1$ la distanza sul nome è 4, quindi rispetta `dist(Nome) <= 5`.
    - $R_1$ ammette $t_1$ come candidata valida per donare la città.
    - A maggior ragione, se aggiungiamo la richiesta che anche il tipo sia simile (`dist(Tipo) <= 1`), la candidata $t_1$ rimane valida. Questo verso è sempre vero: restringere i criteri di ricerca per la candidata non rende falsa una tupla già compatibile.
2. **$R_2 \Rightarrow R_1$ (Il passaggio che dipende dai dati reali)**:
    - Supponiamo che $R_1$ ammetta una qualsiasi tupla candidata $t_d$ per la nostra $t_{\text{inc}}$ (cioè $t_d$ ha un nome simile a "Sushi Bar", distanza $\le 5$).
    - Andiamo a vedere il `Tipo` di $t_d$: poiché nel nostro db tutti i locali "Sushi Bar..." sono giapponesi, la distanza sul tipo rispetto a $t_{\text{inc}}$ (che è giapponese) è 0.
    - Quindi la condizione aggiuntiva `dist(Tipo) <= 1` è **automaticamente e sempre soddisfatta** per tutte le candidate ammesse da $R_1$.

**Risultato**: Per qualsiasi tupla incompleta $t_{\text{inc}}$, $R_1$ ed $R_2$ ammettono **le stesse identiche tuple candidate** all'imputazione.
Le due regole si implicano a vicenda ($R_1 \Leftrightarrow R_2$).
La condizione sul `Tipo` in $R_2$ è una **condizione ridondante**: non esclude alcuna candidata reale e costringe solo l'algoritmo a calcolare una distanza in più.

---

### Caso di non equivalenza delle regole

Cosa accadrebbe se nel dataset ci fosse una tupla con nome simile ma “Tipo” diverso?

| Ruolo | ID | Nome | Indirizzo | Tipo | Città |
| --- | --- | --- | --- | --- | --- |
| **Incompleta ($t_{\text{inc}}$)** | **0** | Sushi Bar | Via Roma 10 | giapponese | **?** |
| *Candidata ($t_{\text{alt}}$)* | **3** | Sushi Bar Zen | Viale Monza 20 | **cinese** | Milano |

Valutiamo se $t_{\text{alt}}$ può essere candidata per $t_{\text{inc}}$:

- `dist(Nome)` = 4 ($\le 5$, compatibile sul nome).
- `dist(Tipo)` tra "giapponese" e "cinese" = **9** (diversa).

Cosa fanno le due regole?

- **$R_1$ accetta $t_{\text{alt}}$ come candidata**: guarda solo il nome ($4 \le 5$) e dice che possiamo copiare la città da $t_{\text{alt}}$.
- **$R_2$ RIFIUTA $t_{\text{alt}}$ come candidata**: richiede che anche il tipo sia simile ($9 \not\le 1$), quindi scarta $t_{\text{alt}}$!

In questo caso:

- $R_1$ ed $R_2$ **non ammettono le stesse candidate** ($R_2 \not\Rightarrow R_1$).
- **Conclusione**: La condizione sull'attributo `Tipo` non era ridondante, ma evitava di copiare valori da ristoranti con tipologia incompatibile. Le due regole **NON sono equivalenti, non finiscono nello stesso cluster e nessuna delle due viene cancellata**.

---

## 2. Il Clustering e i criteri per scartare i duplicati

Tutte le regole che sui dati dimostrano di implicarsi a vicenda ammettendo le stesse candidate vengono raggruppate all'interno di uno stesso **Cluster Semantico**.

Una volta raggruppate 4 o 5 regole che dicono la stessa cosa, **con quale criterio decidiamo quale tenere e quali cancellare?**
Non si sceglie a caso, ma si applica una gerarchia di **tre principi logici oggettivi**:

```
                       Cluster di Regole Equivalenti
                                     │
           [1. Eliminazione delle Condizioni Ridondanti]
                                     │
       [2.Eliminazione degli Estremi, si seleziona la regola centrale]
                                     │
                                     ▼
                      UNICA REGOLA RAPPRESENTANTE
```

### I Criteri nel Dettaglio:

1. **Eliminazione delle Condizioni Ridondanti**:
    - Se due regole producono lo stesso risultato, ma $R_1$ usa 1 solo attributo (`Nome <= 5`) e $R_2$ ne usa 2 (`Nome <= 5, Tipo <= 1`), **si elimina $R_2$ e si tiene $R_1$**.
    - *Motivo*: la condizione aggiuntiva non ha alcun potere discriminante nei dati reali. Mantenerla comporterebbe solo altro tempo per calcoli inutili, in questo modo miglioriamo la complessità.
2. **Eliminazione degli Estremi, Selezione della regola centrale**:
    - Se le regole hanno gli stessi attributi ma soglie numeriche leggermente oscillanti (es. una rigidissima sul nome e larghissima sul telefono, l'altra viceversa), si eliminano gli estremi e **si tiene la regola centrale/baricentrica,** (caso dispari banale, caso pari si seleziona la prima ) ****.
    - *Motivo*: la regola centrale offre il miglior rapporto in termini discarto e precisione sia per le tuple candidate sia per il controllo di coerenza semantica.

**Esito del Pruning**:
Ogni cluster di regole duplicate collassa in **una sola regola rappresentante**. L'insieme iniziale $\Sigma$ diventa così un insieme **ripulito e privo di ridondanze**, pronto per essere utilizzato dall’algoritmo.

---

## 3. Fase di Generazione del Valore in RENUVER

Quando RENUVER deve imputare la tupla incompleta:

$$
\text{Tupla incompleta } t_{\text{inc}}: \langle \text{Nome: "Sushi Zen"}, \text{Indirizzo: "Via Roma 10"}, \text{Telefono: "02-123456"}, \text{Città: ?} \rangle
$$

L'algoritmo opera in questo modo:

1. **Selezione delle regole a destra**: Estrae da $\Sigma'$ le regole che hanno `Città` come lato destro (**RHS**).
2. **Poche regole specifiche**: Grazie al nostro pruning, non trova 50 regole sovrapposte, ma trova solo i rappresentanti dei diversi cluster (es. una regola per il nome, una per l'indirizzo, una per il telefono):
    - $R_{\text{nome}}: (\text{Nome} \le 5) \to \text{Città} \le 0$
    - $R_{\text{tel}}: (\text{Telefono} \le 3) \to \text{Città} \le 5$
3. **Ordine per soglia destra**: RENUVER ordina le regole partendo dalla soglia destra **più piccola/rigida** (soglia 0 = valore esatto), poi soglia 1, soglia 2, ecc.
4. **Scelta della candidata per distanza minima**:
    - Con la regola $R_{\text{nome}}$ (soglia destra 0), cerca nel dataset chi somiglia a $t_{\text{inc}}$.
    - Trova la candidata $t_1$ ("Sushi Zen Bar", distanza = 4, entro la soglia di 5) che ha `Città = "Milano"`.
5. **Valore provvisorio**: Viene ipotizzato `"Milano"`. Ma prima di scriverlo definitivamente, deve superare la **Verifica**.

---

## 4. Fase di Verifica:

Una volta ipotizzato `"Milano"`, la tupla $t_{\text{inc}}$ diventa provvisoriamente completa:

$$
\langle \text{Nome: "Sushi Zen"}, \text{Indirizzo: "Via Roma 10"}, \text{Telefono: "02-123456"}, \text{Città: "Milano"} \rangle
$$

Adesso i ruoli si invertono: **`Città` passa a SINISTRA (LHS)**. RENUVER deve verificare che "Milano" non crei contraddizioni confrontando la nuova tupla con **tutte le altre tuple $t_k$ del dataset**, usando le regole di $\Sigma'$ che hanno la città a sinistra.

### Come sono organizzati i cluster di verifica?

Qui il pruning agisce ancora. In $\Sigma'$ non ci sono cluster separati per la verifica: **il set di regole è uno solo**.
Quando RENUVER controlla la città a sinistra, va a interrogare le regole sopravvissute degli **altri cluster** (il cluster di `Telefono`, il cluster di `Tipo`, ecc.):

```
                              VALORE CANDIDATO: "Milano"
                                          │
                   ┌──────────────────────┴──────────────────────┐
                   ▼                                             ▼
       Cluster di Telefono (V_tel)                   Cluster di Tipo (V_tipo)
  (città ≤ 5, ind ≤ 8) → tel ≤ 3                 (città ≤ 5, nome ≤ 5) → tipo ≤ 2
                   │                                             │
            Controllo prefisso 02                         Controllo coerenza tipo
                   │                                             │
                   ▼                                             ▼
               ESITO: True                                    ESITO: False
                   │                                             │
                   └──────────────────────┬──────────────────────┘
                                          ▼
                                     BASTA UN FALSE
                                          │
                                          ▼
                            IMPUTAZIONE "Milano" SCARTATA
```

- **Tutti i cluster e tutte le regole di verifica devono dare True.**
- Se anche una sola regola di un solo cluster rileva un'incoerenza tra la tupla appena imputata e una qualsiasi altra tupla del dataset (es. un ristorante con quel nome a Milano risulta registrato come pizzeria e non giapponese), **si scarta l’imputaziond**.
- L'imputazione `"Milano"` da quella candidata viene **scartata immediatamente**.
- RENUVER passa alla candidata successiva e ripete il ciclo.

# Piccolo riassunto di cosa è stato fatto

1. **L'Identità Semantica è comportamentale**: Due RFD sono uguali se, per qualsiasi tupla incompleta $t_{\text{inc}}$, ammettono lo stesso insieme di tuple candidate $t_{\text{don}}$ ($R_1 \Leftrightarrow R_2$). La sintassi (attributi in più o in meno) non conta se il comportamento sui dati coincide.
2. **I Principi di Pulizia**: Dentro ogni cluster eliminiamo i duplicati applicando:
    - *Eliminazione delle Condizioni Ridondanti* (via gli attributi superflui).
    - *Eliminazione degli Estremi* (selezione della regola centrale).
3. **Efficacia Bilaterale**: Il pruning genera un $\Sigma'$ pulito che **alleggerisce la generazione** (meno candidate inutili da destra) e **rende rapido e affidabile la consistenza semantica** (controlli non ridondanti da sinistra).

## Suggerimenti e To-Do per l'Implementazione dell'Agent

Questa sezione raccoglie le indicazioni operative, la gestione di un caso limite fondamentale nell'algoritmo di clustering (gestione dei valori mancanti negli attributi LHS) e le metriche formali da tracciare nei test sperimentali di benchmark.

---

### 1. Gestione dei Valori Mancanti nel Calcolo dell'Equivalenza (Missing Values su LHS)

#### Il Problema:
Quando confrontiamo due regole candidate per verificare se ammettono lo stesso insieme di tuple candidate (cioè se $R_1 \Leftrightarrow R_2$), rischiamo un **falso negativo** dovuto alla presenza di valori mancanti (`?` o `NULL`) nel dataset.

Supponiamo che $R_1$ utilizzi un solo attributo a sinistra (`Nome`), mentre $R_2$ ne utilizzi due (`Nome` e `Tipo`):
- Per una tupla candidata $t_1$ che ha il `Nome` presente e compatibile ma ha `Tipo = ?` (mancante):
  - $R_1$ calcola la distanza su `Nome`, verifica che rispetta la soglia e **ammette $t_1$** tra le candidate.
  - $R_2$, dovendo valutare anche `Tipo`, trova un valore mancante (`?`). In RENUVER la distanza su attributi nulli restituisce il sentinella `-1` (condizione non soddisfatta), quindi $R_2$ **non ammette $t_1$**.

Se l'algoritmo confronta gli insiemi di candidati in modo ingenuo, vedrà che $t_1 \in \text{Candidati}(R_1)$ ma $t_1 \notin \text{Candidati}(R_2)$. Se ci sono diverse tuple con `Tipo` mancante, la sovrapposizione scende sotto la soglia di tolleranza e l'algoritmo conclude erroneamente che le due regole non sono equivalenti, mettendole in cluster diversi!

In realtà, $R_2$ non ammette $t_1$ **non per una discrepanza semantica** (non è un ristorante di cucina incompatibile), ma **solo ed esclusivamente perché l'attributo `Tipo` è mancante**.

#### Esempio Dimostrativo:

Consideriamo una tupla incompleta $t_{\text{inc}}$ e le tuple candidate presenti nel dataset:

| Ruolo | ID | Nome | Indirizzo | Tipo | Città |
| :---: | :---: | :--- | :--- | :---: | :--- |
| **Incompleta ($t_{\text{inc}}$)** | **0** | Sushi | Via Roma 10 | giapponese | **? (MANCANTE)** |
| *Candidata ($t_1$)* | **1** | Sushi Bar | Corso Como 1 | **? (NULL)** | Milano |
| *Altra ($t_2$)* | **2** | Trattoria da Mario | Via Napoli 30 | italiano | Napoli |

Confrontiamo le due regole con `Città` a destra (RHS):
- **$R_1$**: `Se dist(Nome) <= 5 --> dist(Città) <= 0`
- **$R_2$**: `Se dist(Nome) <= 5 E dist(Tipo) <= 1 --> dist(Città) <= 0`

Analisi sulla tupla $t_1$:
1. Per **$R_1$**: `dist(Nome)` tra la tupla 0 e la tupla 1 è 4 ($\le 5$). $R_1$ ammette $t_1$ come candidata donatrice valida.
2. Per **$R_2$**: la condizione su `Nome` è soddisfatta ($4 \le 5$), ma su $t_1$ l'attributo `Tipo` è nullo (`?`). $R_2$ non può validare la condizione sul tipo, quindi scarta $t_1$.

Senza un'apposita gestione, $R_2$ finirebbe in un cluster separato invece di essere accorpata con $R_1$.

#### Come Deve Comportarsi l'Algoritmo (Requisito Operativo per l'Agent):
> **Regola Operativa**: Se la discrepanza tra l'insieme di candidati ammessi da $R_1$ e quello ammesso da $R_2$ differisce **esclusivamente per quelle tuple che $R_2$ non ha potuto ammettere a causa di un valore mancante presente sull'attributo differenziale del suo LHS** (nell'esempio `Tipo`), allora le due regole **DEVONO comunque essere considerate semanticamente equivalenti e raggruppate nello stesso cluster**.

In termini di implementazione:
- Quando si misura la copertura reciproca tra $R_1$ e $R_2$, la sovrapposizione deve essere calcolata sulle tuple in cui gli attributi di entrambe le regole sono presenti (non mancanti), **oppure** le tuple scartate unicamente a causa di un valore nullo sull'attributo addizionale di $R_2$ non devono penalizzare l'equivalenza.
- In questo modo $R_2$ entra correttamente nel cluster di $R_1$, e applicando il principio dell'**Eliminazione delle Condizioni Ridondanti**, $R_2$ verrà eliminata lasciando $R_1$ come unica rappresentante.

---

### 2. Metriche Formali per i Test di Benchmark (To-Do Sperimentale)

Quando l'agent eseguirà i test comparativi tra RENUVER con $\Sigma$ (originale) e RENUVER con $\Sigma'$ (potato dal nostro clustering), i report dovranno includere una tabella riassuntiva basata sulle **metriche ufficiali del paper di RENUVER**:

1. **Precision**:
   $$\text{Precision} = \frac{\text{Numero di celle imputate correttamente}}{\text{Numero totale di celle imputate}}$$
   Misura l'accuratezza delle imputazioni rispetto al ground truth (`TupleIniziali`). Vogliamo verificare che il pruning non degradi la qualità delle celle riempite.

2. **Recall**:
   $$\text{Recall} = \frac{\text{Numero di celle imputate correttamente}}{\text{Numero totale di celle mancanti iniettate}}$$
   Misura la percentuale di valori mancanti totali che l'algoritmo è riuscito a ricostruire. Ci si aspetta un fisiologico e controllato trade-off rispetto alla versione non potata.

3. **F1-Score**:
   $$\text{F1} = 2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$$
   La media armonica tra Precision e Recall, che sintetizza il compromesso complessivo di accuratezza dell'algoritmo.

4. **Speed / Runtime (Velocità di Esecuzione)**:
   Il tempo impiegato da RENUVER (in secondi):
   $$\text{Speedup (\%)} = \frac{t_{\text{originale}} - t_{\text{potato}}}{t_{\text{originale}}} \times 100$$
   Misura il guadagno prestazionale: l'obiettivo primario del nostro pruning è velocizzare drasticamente l'algoritmo sfruttando la complessità quadratica rispetto a $|\Sigma'|$.

5. **Pruning Ratio (Percentuale di Riduzione delle Regole)**:
   $$\text{Riduzione (\%)} = \frac{|\Sigma| - |\Sigma'|}{|\Sigma|} \times 100$$
   Indica la percentuale di regole ridondanti scartate a monte dal nostro clustering semantico.
