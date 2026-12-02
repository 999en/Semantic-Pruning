# Semantic Pruning

Progetto di **potatura semantica delle RFD** e valutazione con **RENUVER**.

Lo scopo è ridurre il numero di regole RFD mantenendo la qualità delle imputazioni. Il confronto è sempre tra l'insieme originale (`Σ`) e l'insieme potato (`Σ'`), con tolleranza `epsilon` configurabile.

## Come funziona

1. Si parte da un insieme di RFD già scoperto.
2. La potatura raggruppa le regole equivalenti in base ai donatori ammessi.
3. Per ogni gruppo viene scelta una regola rappresentante.
4. RENUVER viene eseguito due volte, su `Σ` e su `Σ'`.
5. Il benchmark confronta F1, precision, recall e celle corrette.

## Struttura

```text
RENUVER/               dataset, ground truth, RFD e JAR
dati_glass/            copia glass allineata alle RFD
output/                risultati delle prove
potatura_semantica_rfd.py
valutazione_benchmark_renuver.py
TestHub.py
```

## Perché esiste dati_glass

Il dataset glass originale di RENUVER usa come intestazioni `A, B, C, ..., K`.  
Le RFD glass usano invece nomi leggibili `ID, RI, Na, Mg, Al, Si, K, Ca, Ba, Fe, Type`.

Senza un allineamento, la potatura e il benchmark non riescono a associare correttamente le colonne del dataset alle RFD e al ground truth.

`dati_glass` contiene quindi una copia dello stesso dataset glass con queste caratteristiche.

- intestazioni rinominate da `A..K` a `ID..Type`;
- ground truth con gli attributi rinomati nello stesso modo;
- stessi valori e stesso ordine delle righe.

Non è un dataset diverso, è la versione allineata alle RFD necessaria per eseguire glass senza ambiguità.

## Prerequisiti

- Python del virtualenv `.venv`;
- Java nel `PATH`;
- `numpy` nel virtualenv;
- per glass, `dati_glass/Dataset` e `dati_glass/TupleIniziali`.

Controllo rapido.

```bash
.venv/bin/python -c "import numpy; print(numpy.__version__)"
java -version
```

## Eseguire la potatura

Esempio restaurant, variante 155_1, soglia 6, epsilon 0.20

```bash
.venv/bin/python potatura_semantica_rfd.py \
  --dataset restaurant \
  --threshold 6 \
  --rfd RENUVER/RFD/output_false_6_restaurant.csv \
  --dataset-file RENUVER/Dataset/restaurant_155_1.csv \
  --epsilon 0.20 \
  --output-dir "output/epsilon 0.20" \
  --non-stampare-report
```

Per glass

```bash
.venv/bin/python potatura_semantica_rfd.py \
  --dataset glass \
  --threshold 9 \
  --rfd RENUVER/RFD/output_false_9_glass.csv \
  --dataset-file dati_glass/Dataset/glass_43_2.csv \
  --epsilon 0.20 \
  --output-dir "output/epsilon 0.20" \
  --non-stampare-report
```

Il comando produce i file seguenti.

```text
output/epsilon 0.20/<famiglia>/<dataset>/soglia_<X>/
  rfd_potate_<dataset>_soglia_<X>.csv
  resoconto_pruning_<dataset>_soglia_<X>.md
```

Se `--dataset-file` non viene indicato, viene usato il dataset predefinito della famiglia. Per una variante specifica va sempre passato.

## Eseguire il benchmark

Dopo la potatura, esempio restaurant

```bash
.venv/bin/python valutazione_benchmark_renuver.py \
  --dataset restaurant \
  --soglia 6 \
  --dataset-file RENUVER/Dataset/restaurant_155_1.csv \
  --tuple-file RENUVER/TupleIniziali/restaurant_155_1.csv \
  --cartella-output "output/epsilon 0.20"
```

Per glass

```bash
.venv/bin/python valutazione_benchmark_renuver.py \
  --dataset glass \
  --soglia 9 \
  --dataset-file dati_glass/Dataset/glass_43_2.csv \
  --tuple-file dati_glass/TupleIniziali/glass_43_2.csv \
  --cartella-output "output/epsilon 0.20"
```

Il benchmark confronta `Σ` e `Σ'` e scrive

```text
resoconto_benchmark_<dataset>_soglia_<X>.md
resoconto_benchmark_complessivo_<dataset>.md
```

Per conservare i laboratori RENUVER usare l'opzione seguente.

```bash
--mantieni-laboratorio
```

## Usare TestHub

TestHub è il gestore interattivo di potatura e benchmark.

```bash
.venv/bin/python TestHub.py
```

TestHub esegue queste operazioni.

1. mostra le famiglie restaurant, bridges e glass;
2. mostra i dataset e lo stato delle soglie;
3. esegue la potatura;
4. esegue subito dopo il benchmark RENUVER;
5. aggiorna i report in `output/`.

I comandi principali sono i seguenti.

```text
1/2/3    scegli la famiglia
M        esegue tutti i dataset mancanti
P        esegue il dataset predefinito
1-5      sceglie una soglia
M        esegue le soglie mancanti
T        riesegue tutte le soglie
I        torna indietro
q        esce
```

Dopo la selezione, TestHub mostra i parametri. Usa i seguenti tasti.

```text
INVIO    conferma ed esegue
m        modifica epsilon e cartella output
i        torna indietro
```

TestHub usa epsilon `0.20` per default. La cartella output predefinita è `output/`; controlla sempre il percorso mostrato prima di confermare.

TestHub esegue potatura e benchmark, ma non conserva i `Populated` e i `Results` in una cartella dedicata.

La copia di lavoro di RENUVER viene eliminata al termine. L'opzione `--mantieni-laboratorio` permette di conservarla, ma non è attiva per default per motivi di spazio su disco.

## Regole pratiche

- Per una variante specifica, passare sempre `--dataset-file` e `--tuple-file`.
- Per glass usare i percorsi `dati_glass/`.
- Non modificare i risultati esistenti in `output/` mentre si esegue una nuova prova.
- TestHub è comodo per produrre report; per analisi dettagliate usare i singoli script.
