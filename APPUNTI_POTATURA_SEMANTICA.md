# Appunti sulla potatura semantica delle RFD

Il presente documento raccoglie gli appunti generali sul funzionamento del programma di potatura semantica delle RFD (`potatura_semantica_rfd.py`), descrivendo i passaggi principali dalla lettura dei file in ingresso fino alla scrittura dell'insieme ridotto di regole. Come riferimento pratico viene considerato il dataset `RENUVER/Dataset/restaurant_104_1.csv` (864 righe) insieme al corrispondente file delle dipendenze `RENUVER/RFD/output_false_6_restaurant.csv` (124 regole con soglia 6), affiancati da un piccolo esempio su cinque tuple per chiarire i passaggi intermedi.

```text
name;city;type;phone
A;Roma;italian;111
B;Roma;italian;?
C;Milano;french;222
D;Roma;?;333
E;Roma;italian;?
```

Nell'esempio ridotto l'attributo di destinazione (RHS) è `phone`, quindi le tuple incomplete sono `B` ed `E`, mentre le tuple donatrici sono `A`, `C` e `D`.

## 1. Obiettivo della potatura

Il programma non esegue direttamente l'imputazione dei valori mancanti, ma riduce l'insieme iniziale delle RFD prima che venga eseguito RENUVER, eliminando le regole che sul dataset in esame si comportano nello stesso modo.

Due regole sono considerate semanticamente equivalenti quando, sulle coppie di tuple che entrambe riescono a valutare, ammettono lo stesso insieme di donatori. Le regole equivalenti vengono riunite in un cluster e per ogni cluster viene conservata una sola regola rappresentante, scelta mediante due criteri. Il primo criterio è l'eliminazione delle condizioni ridondanti, che privilegia le regole con il lato sinistro (LHS) più corto. Il secondo criterio è l'eliminazione degli estremi, che seleziona la regola più centrale rispetto alle altre regole del cluster.

## 2. Struttura delle RFD in memoria

La funzione `parse_rfd_file` legge il file CSV delle regole e restituisce lo schema degli attributi `attributes` e la lista `rfds` degli oggetti `RFD`. Ogni oggetto `RFD` rappresenta una singola regola e memorizza la posizione originale `index` nel file (usata come identificatore), l'attributo di destinazione `rhs`, la tupla `thresholds` allineata all'intero schema degli attributi e la riga testuale originale `raw` utilizzata in fase di scrittura finale.

Nella tupla `thresholds`, il valore `None` indica che quell'attributo non compare nella premessa LHS della regola, mentre la posizione corrispondente all'attributo `rhs` contiene la soglia destra della regola stessa. Nel caso di un file con header `RHS;name;city;type;phone`, una riga `phone;?;0;?;0` viene rappresentata con `rhs = "phone"` e `thresholds = (None, 0.0, None, 0.0)`, corrispondente alla regola `city <= 0 -> phone <= 0`. Analogamente, `phone;?;0;0;0` corrisponde a `city <= 0 AND type <= 0 -> phone <= 0`.

## 3. Struttura del dataset in memoria

Il caricamento dei dati viene gestito da `Relation.load`, che costruisce un oggetto `Relation` contenente lo schema atteso `attributes`, l'elenco delle righe `rows` (in cui ogni token nullo viene convertito in `None`), i tipi `types` delle colonne (`D`, `C` oppure `B`), il percorso del file sorgente `source`, la modalità di corrispondenza delle colonne `mapping` e un dizionario vuoto `_matrices` destinato a fare da cache.

La modalità `mapping` assume valore `"name"` quando l'intestazione del dataset coincide con i nomi dello schema RFD, oppure `"position"` quando i nomi delle colonne differiscono pur mantenendo lo stesso numero e ordine di attributi, come avviene ad esempio nel dataset `glass`. Le matrici delle distanze non vengono precalcolate in fase di caricamento.

## 4. Matrici delle distanze

Per ogni attributo che compare nel lato sinistro di almeno una regola viene costruita una matrice quadrata `n × n`, dove `n` corrisponde al numero di righe del dataset. L'elemento `(i, j)` contiene la distanza tra il valore assunto dall'attributo nella riga `i` e quello nella riga `j`. Per gli attributi testuali la distanza viene calcolata tramite Levenshtein, per cui sull'attributo `city` dell'esempio ridotto la distanza tra `Roma` e `Roma` vale `0` mentre tra `Roma` e `Milano` vale `5`.

Quando almeno una delle due righe presenta un valore mancante (`None`), la matrice memorizza il valore sentinella `-1`. Sull'attributo `type` dell'esempio ridotto, la tupla `D` ha valore mancante e produce quindi `-1` in tutta la riga e la colonna corrispondenti. Il valore `-1` non rappresenta una distanza elevata, ma segnala l'impossibilità di valutare la coppia su quell'attributo.

La costruzione delle matrici avviene su richiesta tramite `pair_matrix`, che controlla se la matrice per un dato attributo è già presente nella cache `_matrices` e, solo in caso negativo, richiama `_build_matrix`. Ogni matrice viene quindi calcolata al più una volta per attributo e riutilizzata da tutte le regole che la richiedono, evitando calcoli per gli attributi che non compaiono in alcuna premessa LHS.

## 5. Separazione tra tuple incomplete e donatrici

Prima di valutare le regole, `rhs_context` partiziona gli indici delle righe del dataset rispetto a un determinato attributo RHS. Le righe in cui il valore RHS è mancante formano l'insieme `incomplete` (`t_inc`), mentre le righe in cui il valore RHS è presente formano l'insieme `donors` (`t_don`).

Nell'esempio ridotto sul target `phone`, `incomplete` contiene le righe `[B, E]` e `donors` contiene `[A, C, D]`, generando sei possibili coppie `(t_inc, t_don)` date da `(B,A)`, `(B,C)`, `(B,D)`, `(E,A)`, `(E,C)` ed `(E,D)`. Una tupla può essere una donatrice valida per il RHS anche se presenta valori mancanti su altri attributi, come accade per la tupla `D` che ha `type` mancante pur possedendo `phone`.

## 6. Costruzione delle maschere booleane

La funzione `donor_mask` calcola per ciascuna RFD due maschere booleane bidimensionali di dimensione `|incomplete| × |donors|`, successivamente appiattite in vettori monodimensionali. La prima maschera, `mask`, vale `True` sulle coppie ammesse dalla regola (tutte le distanze sugli attributi LHS risultano valide e non superiori alle rispettive soglie). La seconda maschera, `present`, vale `True` sulle coppie in cui tutti gli attributi LHS della regola sono valorizzati su entrambe le tuple, ovvero hanno distanza maggiore o uguale a zero, indipendentemente dal rispetto delle soglie.

Sull'esempio ridotto, la regola `R1` (`phone <- city <= 0`) presenta `present = [T, T, T, T, T, T]` e `mask = [T, F, T, T, F, T]`, ammettendo quattro coppie (`B-A`, `B-D`, `E-A`, `E-D`). La regola `R2` (`phone <- city <= 0, type <= 0`) presenta invece `present = [T, T, F, T, T, F]` e `mask = [T, F, F, T, F, F]`, ammettendo solo `B-A` ed `E-A`. Sulle coppie che coinvolgono la tupla `D`, `R2` ha `present = False` perché l'attributo `type` manca e la regola non è in grado di valutarle. Mentre `mask = True` implica sempre `present = True`, il viceversa non vale quando una coppia è valutabile ma supera la soglia prevista.

## 7. Confronto tra regole sul dominio comune

Il calcolo della copertura reciproca tra due regole avviene in `coverage_pair` e `similarity`. Senza gestione dei valori mancanti, `R1` ammetterebbe 4 coppie e `R2` ne ammetterebbe 2, con un'intersezione pari a 2 e una copertura direzionale `Cov(R1 -> R2) = 2/4 = 0.50`, che con `epsilon = 0.20` (soglia di equivalenza `0.80`) terrebbe le due regole separate.

Per evitare che la mancanza di un attributo venga interpretata come una differenza semantica, `similarity` costruisce il dominio comune di valutazione intersecando le maschere di presenza delle due regole attraverso `common = present_R1 & present_R2`. Il confronto viene poi eseguito restringendo le rispettive `mask` a questo sottoinsieme comune (`A_common = mask_R1 & common` e `B_common = mask_R2 & common`), e calcolando le due coperture direzionali `|A_common ∩ B_common| / |A_common|` e `|A_common ∩ B_common| / |B_common|`. La similarità simmetrica corrisponde al minimo tra i due rapporti.

Sull'esempio considerato, il dominio comune esclude le coppie verso `D` (`common = [T, T, F, T, T, F]`), portando entrambe le maschere ristrette a due sole coppie ammesse identiche (`B-A` ed `E-A`) e ottenendo così `similarità = 1.00`. La distinzione tra `present` e `mask` garantisce che vengano escluse soltanto le coppie non valutabili per assenza del dato, mentre le coppie in cui gli attributi sono presenti e una regola rifiuta il donatore restano nel dominio comune e abbassano normalmente la copertura.

## 8. Raggruppamento e formazione dei cluster

In `prune`, le regole vengono prima partizionate in gruppi aventi lo stesso attributo RHS e la stessa soglia RHS, mantenendo quindi isolata la soglia `0`. All'interno di ogni gruppo, `cluster_group` trasforma le similarità in distanze tramite `1 - similarità` (assegnando distanza `2` quando la copertura non è definita, ossia quando un donor set o il dominio comune risultano vuoti, così da evitare fusioni spurie).

Sul gruppo viene applicato il clustering gerarchico di tipo complete linkage con soglia `epsilon`. Due cluster vengono uniti soltanto se la distanza massima tra tutte le coppie di membri non supera `epsilon`, condizione equivalente al fatto che la copertura reciproca minima sia almeno `1 - epsilon` (`0.80` con `epsilon = 0.20`). Nell'esempio ridotto, `R1` ed `R2` hanno distanza `0.00` e confluiscono nello stesso cluster.

## 9. Scelta della regola rappresentante

Per ciascun cluster formato, `choose_representative` seleziona un'unica regola rappresentante attraverso due passaggi sequenziali. Nel primo passaggio (eliminazione delle condizioni ridondanti) vengono filtrati i soli membri del cluster che possiedono il numero minimo di attributi nel LHS. Nell'esempio ridotto, `R1` ha un solo attributo LHS contro i due di `R2`, quindi `R2` viene scartata e rimane `R1`.

Quando più regole condividono la stessa cardinalità minima del LHS, il secondo passaggio (eliminazione degli estremi) calcola per ciascuna la somma delle distanze verso tutte le altre regole del cluster e seleziona quella con somma minima, cioè la regola più centrale; in caso di ulteriore parità viene scelta la prima regola secondo l'ordine di comparsa nel file originale. Nei dati reali di `restaurant_104_1` a soglia 6, ad esempio, nel cluster `phone` con soglia RHS 6 la regola `#32` (`addr<=2, class<=6, name<=6`) viene rimossa al primo passaggio perché ha tre attributi LHS, mentre tra `#29` (`addr<=2, name<=4`) e `#31` (`addr<=1, class<=4`), entrambe a due attributi e a pari punteggio, viene mantenuta `#29`.

Per i gruppi con soglia RHS pari a `0`, se il cluster contiene regole chiave (regole per cui `is_key` verifica l'assenza di coppie soddisfacenti il LHS) viene applicato un vincolo operativo che preferisce la regola non chiave più centrale, ricorrendo eventualmente a regole con LHS più lungo qualora tutte le regole a cardinalità minima risultassero chiave.

## 10. Generazione dei file di output

La funzione `prune` restituisce un elenco di oggetti `KeptRecord` ordinati per posizione del cluster, ognuno contenente l'indice iniziale del cluster `position`, la regola scelta `representative`, i membri del cluster, tutte le regole del gruppo e i dettagli della selezione.

Nella funzione `main`, il file CSV potato (`rfd_potate_<dataset>_soglia_<n>.csv`) viene salvato nella sottocartella `output/<famiglia>/<dataset>/soglia_<n>/` conservando l'intestazione originale e scrivendo la riga `raw` di ciascuna regola rappresentante nell'ordine determinato dal proprio cluster, così da mantenere inalterata la sequenza attesa da RENUVER. Viene infine generato un resoconto in formato Markdown (`resoconto_pruning_<dataset>_soglia_<n>.md`) tramite `build_report`, contenente le statistiche riassuntive e i dettagli dei cluster formati. Sul caso reale `restaurant_104_1.csv` con soglia 6 ed `epsilon = 0.20`, il processo riduce le regole da 124 a 95, rimuovendo 29 regole (23.4%).
