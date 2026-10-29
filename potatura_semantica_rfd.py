#!/usr/bin/env python3
# potatura_semantica_rfd.py
#
# Motore di potatura semantica delle RFD di RENUVER.
#
# Ruolo nel flusso
# ----------------
# RENUVER usa un insieme di RFDc per imputare valori mancanti. Molte regole
# descrivono lo stesso comportamento su tuple diverse e possono essere
# raggruppate. Questo modulo legge le RFD e il dataset con i ``?``, costruisce
# per ogni regola l'insieme delle coppie donatrici ammesse e sostituisce ogni
# cluster di regole equivalenti con una sola regola rappresentante. Il risultato
# è un file RFD più snello, pronto per il JAR, con lo stesso formato dell'input.
#
# Come funziona
# -------------
# 1. ``parse_rfd_file`` legge header e regole; ``Relation`` carica il dataset e
#    prepara le matrici di distanza compatibili con RENUVER.
# 2. ``compute_donor_info`` calcola, per ogni regola, la maschera delle coppie
#    ``(t_inc, t_don)`` ammesse e la maschera delle coppie in cui tutto il LHS
#    è presente.
# 3. Le regole sono raggruppate per ``(RHS, soglia RHS)``; dentro ogni gruppo
#    ``cluster_group`` usa la copertura reciproca sui donatori e il complete
#    linkage per formare cluster compatti.
# 4. ``choose_representative`` applica soltanto due criteri: eliminazione delle
#    condizioni ridondanti (LHS minimo) e scelta della regola più centrale.
# 5. ``prune`` produce l'elenco delle rappresentanti; ``build_report`` genera il
#    resoconto; il ``main`` scrive CSV e report.
#
# Criteri di scelta (solo due)
# ----------------------------
# - **Condizioni ridondanti**: a parità di comportamento, si preferisce la regola
#   con meno attributi nel LHS.
# - **Regola centrale**: tra le regole rimaste, si sceglie quella che minimizza
#   la somma delle distanze dalle altre; a parità vince la prima nel file.
#
# Non esiste un terzo criterio di supporto: le regole con pochi donatori non
# vengono escluse per questo motivo. La soglia RHS 0 richiede solo un vincolo
# operativo: la rappresentante non deve essere una regola chiave.
#
# Gestione dei valori mancanti
# ----------------------------
# Una coppia con un attributo mancante su uno dei due lati non è valutabile da
# entrambe le regole e viene esclusa dal confronto di copertura. In questo modo
# un attributo LHS in più non penalizza l'equivalenza se i suoi valori mancano.
# La regola è descritta in ``donor_mask``, ``coverage_pair`` e ``similarity``.
#
# Output
# ------
# Il CSV potato conserva l'header originale e le righe originali delle regole
# scelte. La rappresentante viene scritta nella posizione della prima regola del
# suo cluster, per preservare l'ordine interno usato da RENUVER. Il report
# Markdown viene salvato nella cartella della soglia.
#
# Uso
# ---
#     python potatura_semantica_rfd.py --dataset restaurant --threshold 6
#     python potatura_semantica_rfd.py --dataset restaurant --threshold 6 --epsilon 0.15
#     python potatura_semantica_rfd.py --rfd path/rfd.csv --dataset-file path/dataset.csv
#
# Il modulo supporta restaurant, bridges e glass. Per glass il dataset va
# passato con l'header allineato alle RFD (``--dataset-file``), come fa TestHub.

from __future__ import annotations

import argparse
import math
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

import numpy as np

try:
    from scipy.cluster.hierarchy import fcluster, linkage
    from scipy.spatial.distance import squareform
    _HAS_SCIPY = True
except ImportError:  # pragma: no cover - the workspace venv has scipy
    _HAS_SCIPY = False

try:
    from rapidfuzz.distance import Levenshtein
    from rapidfuzz import process as rf_process
    _HAS_RAPIDFUZZ = True
except ImportError:  # pragma: no cover - pure-Python fallback
    _HAS_RAPIDFUZZ = False


# --------------------------------------------------------------------------- #
# Percorsi e configurazione dei dataset
# --------------------------------------------------------------------------- #
BASE_DIR = Path(__file__).resolve().parent
RENUVER_DIR = BASE_DIR / "RENUVER"
RFD_DIR = RENUVER_DIR / "RFD"
DATASET_DIR = RENUVER_DIR / "Dataset"
DEFAULT_OUTPUT_DIR = BASE_DIR / "output"

DATASETS = {
    "restaurant": {
        "rfd_pattern": "output_false_{thr}_restaurant.csv",
        "dataset": "restaurant_104_1.csv",
        "types": "D,D,D,D,D,D",
    },
    "bridges": {
        "rfd_pattern": "output_false_{thr}_bridges.csv",
        "dataset": "bridges_14_1.csv",
        "types": "D,C,D,D,D,D,D,B,B,D,D,D,D",
    },
    "glass": {
        "rfd_pattern": "output_false_{thr}_glass.csv",
        "dataset": "glass_43_4.csv",
        "types": "D,D,D,D,D,D,D,D,D,D,D",
    },
}

NULL_TOKENS = {"?", "", "NULL", "null", "NA", "N/A", "nan", "NaN", "None"}
DEFAULT_EPSILON = 0.20


# --------------------------------------------------------------------------- #
# Lettura delle RFD
# --------------------------------------------------------------------------- #
# Rappresenta una RFDc letta dal file, con schema e riga originale.
#
# I campi sono:
# - ``index``: posizione della regola nel file, usata come identificatore;
# - ``rhs``: nome dell'attributo di destra;
# - ``thresholds``: una soglia per ogni attributo dello schema, allineata a
#   ``attributes``; ``None`` significa che l'attributo non è usato nel LHS;
# - ``raw``: riga originale, conservata per riscrivere il CSV senza perdere
#   formattazione o separatori.
#
# La cella del RHS contiene la soglia RHS, non un termine LHS.
@dataclass
class RFD:
    index: int
    rhs: str
    thresholds: tuple[float | None, ...]
    raw: str

    # Restituisce la soglia LHS associata a un attributo della regola.
    #
    # @param attributes: schema completo, nello stesso ordine del file RFD.
    # @param attribute: nome dell'attributo da cercare.
    # @return: la soglia come float, oppure ``None`` se l'attributo non è
    #     attivo nel LHS.
    # @throws ValueError: se ``attribute`` non appartiene allo schema.
    def threshold_of(self, attributes: tuple[str, ...], attribute: str) -> float | None:
        return self.thresholds[attributes.index(attribute)]

    # Elenca gli attributi LHS attivi della regola in ordine alfabetico.
    #
    # L'ordine alfabetico rende stabile la rappresentazione canonica e i
    # confronti tra regole. Il RHS è sempre escluso, anche se la sua cella
    # contiene una soglia.
    #
    # @param attributes: schema completo della relazione.
    # @return: tupla ordinata degli attributi con soglia non nulla.
    # @throws ValueError: se lo schema non è coerente con le soglie.
    def lhs_attributes(self, attributes: tuple[str, ...]) -> tuple[str, ...]:
        return tuple(
            sorted(
                a for a in attributes
                if a != self.rhs and self.threshold_of(attributes, a) is not None
            )
        )

    # Restituisce la soglia del lato destro, obbligatoria per la regola.
    #
    # @param attributes: schema completo della relazione.
    # @return: la soglia RHS come float.
    # @throws ValueError: se la cella RHS è vuota o contiene un token nullo.
    def rhs_threshold(self, attributes: tuple[str, ...]) -> float:
        value = self.threshold_of(attributes, self.rhs)
        if value is None:
            raise ValueError(f"RFD {self.index}: RHS threshold is missing")
        return float(value)

    # Costruisce la forma leggibile della regola per report e messaggi.
    #
    # Esempio: ``city <- (addr<=2, name<=4) [RHS<=0]``. Le soglie sono
    # formattate con ``:g`` per evitare zeri decimali inutili.
    #
    # @param attributes: schema completo della relazione.
    # @return: stringa compatta con LHS ordinato e soglia RHS.
    # @throws ValueError: se manca la soglia RHS o un attributo non è nello
    #     schema.
    def canonical(self, attributes: tuple[str, ...]) -> str:
        lhs = ", ".join(
            f"{a}<={self.threshold_of(attributes, a):g}"
            for a in self.lhs_attributes(attributes)
        )
        return f"{self.rhs} <- ({lhs}) [RHS<={self.rhs_threshold(attributes):g}]"


# Legge un file RFDc e restituisce schema e regole pronte per il pruning.
#
# Il formato atteso è un CSV con separatore ``;``: la prima cella
# dell'header è ``RHS``, le altre sono i nomi degli attributi. Ogni riga
# successiva contiene il nome del RHS seguito da una soglia per colonna; i
# token nulli (``?``, stringa vuota, ``NULL``, ecc.) diventano ``None``.
#
# @param path: percorso del file RFDc da leggere.
# @return: una coppia ``(attributes, rfds)``: lo schema ordinato e la lista
#     di ``RFD`` con indice progressivo e riga originale.
# @throws FileNotFoundError: se il file non esiste.
# @throws ValueError: se il file è vuoto, l'header non inizia con ``RHS``,
#     una riga ha un numero di celle errato, il RHS non è nello schema o
#     manca la soglia RHS.
def parse_rfd_file(path: Path) -> tuple[tuple[str, ...], list[RFD]]:
    lines = [
        line.rstrip("\r\n")
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    if not lines:
        raise ValueError(f"empty RFD file: {path}")
    header = [cell.strip() for cell in lines[0].split(";")]
    if not header or header[0].upper() != "RHS":
        raise ValueError(f"{path}: first header cell must be 'RHS'")
    attributes = tuple(header[1:])
    if not attributes:
        raise ValueError(f"{path}: no attributes in header")

    rfds: list[RFD] = []
    for index, line in enumerate(lines[1:]):
        cells = [cell.strip() for cell in line.split(";")]
        if len(cells) == len(attributes) + 2 and cells[-1] == "":
            cells = cells[:-1]
        if len(cells) != len(attributes) + 1:
            raise ValueError(
                f"{path}:{index + 2}: expected {len(attributes) + 1} cells, "
                f"found {len(cells)}"
            )
        rhs = cells[0]
        if rhs not in attributes:
            raise ValueError(f"{path}:{index + 2}: RHS {rhs!r} not in schema")
        thresholds: list[float | None] = []
        for cell in cells[1:]:
            if cell in NULL_TOKENS:
                thresholds.append(None)
            else:
                thresholds.append(float(cell))
        if thresholds[attributes.index(rhs)] is None:
            raise ValueError(f"{path}:{index + 2}: missing RHS threshold")
        rfds.append(RFD(index=index, rhs=rhs, thresholds=tuple(thresholds), raw=line))
    return attributes, rfds


# --------------------------------------------------------------------------- #
# Distanze e relazione
# --------------------------------------------------------------------------- #
# Calcola la distanza di edit con programmazione dinamica pura.
#
# È il fallback usato quando ``rapidfuzz`` non è installato. La distanza è
# il numero minimo di inserimenti, cancellazioni e sostituzioni per
# trasformare ``a`` in ``b``.
#
# @param a: prima stringa; può essere vuota.
# @param b: seconda stringa; può essere vuota.
# @return: intero non negativo; zero se le stringhe sono uguali.
def _levenshtein_python(a: str, b: str) -> int:
    if a == b:
        return 0
    if not a:
        return len(b)
    if not b:
        return len(a)
    previous = list(range(len(b) + 1))
    for i, char_a in enumerate(a, start=1):
        current = [i]
        for j, char_b in enumerate(b, start=1):
            current.append(
                min(
                    current[j - 1] + 1,
                    previous[j] + 1,
                    previous[j - 1] + (char_a != char_b),
                )
            )
        previous = current
    return previous[-1]


# Costruisce la matrice delle distanze di edit tra due liste di valori.
#
# Usa ``rapidfuzz`` quando disponibile, altrimenti il fallback Python. La
# matrice è usata per i valori testuali di una colonna ``D``/``B``.
#
# @param left: valori della prima lista; può essere vuota.
# @param right: valori della seconda lista; può essere vuota.
# @return: array ``float64`` di forma ``(len(left), len(right))``; se una
#     lista è vuota la forma corrispondente ha dimensione zero.
def _levenshtein_matrix(left: list[str], right: list[str]) -> np.ndarray:
    if _HAS_RAPIDFUZZ:
        return np.asarray(
            rf_process.cdist(
                left, right, scorer=Levenshtein.distance, workers=-1
            ),
            dtype=np.float64,
        )
    out = np.empty((len(left), len(right)), dtype=np.float64)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i, j] = _levenshtein_python(a, b)
    return out


# Converte una lista di valori in float solo se è tutta numerica.
#
# Serve a scegliere il ramo numerico della distanza ``D``. Un solo valore
# non numerico o ``NaN`` fa fallire la conversione e attiva il ramo
# testuale.
#
# @param values: valori presenti in una colonna, senza celle mancanti.
# @return: array ``float64`` allineato a ``values``, oppure ``None`` se la
#     lista è vuota, contiene testo o contiene ``NaN``.
def _try_parse_numeric(values: list[str]) -> np.ndarray | None:
    if not values:
        return None
    out = np.empty(len(values), dtype=np.float64)
    for i, value in enumerate(values):
        try:
            parsed = float(value)
        except (TypeError, ValueError):
            return None
        if math.isnan(parsed):
            return None
        out[i] = parsed
    return out


# Relazione tabellare con le distanze pair-wise compatibili con RENUVER.
#
# I tipi di colonna seguono il JAR:
# - ``D``: se entrambi i valori sono numerici usa la differenza assoluta,
#   altrimenti la distanza di edit;
# - ``C``: differenza tra i codici del primo carattere;
# - ``B``: nel JAR il ramo booleano è codice morto, quindi ricade nel ramo
#   generico (numerico oppure edit distance).
#
# Le matrici sono calcolate in modo lazy e memorizzate in ``_matrices``. Una
# cella con valore mancante ha distanza ``-1`` e non è mai ammessa da una
# condizione LHS.
class Relation:
    # Inizializza una relazione già caricata in memoria.
    #
    # @param attributes: nomi delle colonne, nell'ordine dello schema RFD.
    # @param rows: righe della relazione; ``None`` rappresenta un valore
    #     mancante.
    # @param types: un tipo ``D``, ``C`` o ``B`` per ogni colonna.
    # @param source: percorso del file di origine, usato nei messaggi.
    # @param mapping: ``"name"`` se l'header del dataset coincide con lo
    #     schema RFD, ``"position"`` se i nomi sono diversi ma l'ordine sì.
    def __init__(
        self,
        attributes: tuple[str, ...],
        rows: list[tuple[str | None, ...]],
        types: tuple[str, ...],
        source: Path,
        mapping: str,
    ) -> None:
        self.attributes = attributes
        self.rows = rows
        self.types = types
        self.source = source
        self.mapping = mapping
        self._matrices: dict[str, np.ndarray] = {}

    # Numero di righe della relazione.
    @property
    def n(self) -> int:
        return len(self.rows)

    # Carica un dataset CSV e verifica che sia compatibile con le RFD.
    #
    # Il file usa ``;`` come separatore. I token nulli diventano ``None``.
    # Se l'header coincide con ``expected_attributes`` il mapping è per nome;
    # se ha lo stesso numero di colonne ma nomi diversi (per esempio glass
    # ``A..K`` contro RFD ``ID..Type``) il mapping è per posizione.
    #
    # @param path: percorso del dataset con i valori mancanti.
    # @param expected_attributes: schema atteso, ricavato dal file RFD.
    # @param types: tipi delle colonne, uno per attributo.
    # @return: una nuova ``Relation`` pronta per il calcolo delle distanze.
    # @throws FileNotFoundError: se il dataset non esiste.
    # @throws ValueError: se il file è vuoto, una riga ha un numero di celle
    #     diverso dall'header, il numero di colonne non coincide con lo
    #     schema o il numero di tipi non coincide con gli attributi.
    @classmethod
    def load(
        cls,
        path: Path,
        expected_attributes: tuple[str, ...],
        types: tuple[str, ...],
    ) -> "Relation":
        lines = [
            line.strip()
            for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        if not lines:
            raise ValueError(f"empty dataset: {path}")
        header = tuple(cell.strip() for cell in lines[0].split(";"))
        rows: list[tuple[str | None, ...]] = []
        for line in lines[1:]:
            cells = [cell.strip() for cell in line.split(";")]
            if len(cells) == len(header) + 1 and cells[-1] == "":
                cells = cells[:-1]
            if len(cells) != len(header):
                raise ValueError(
                    f"{path}: expected {len(header)} cells, found {len(cells)}"
                )
            rows.append(tuple(None if c in NULL_TOKENS else c for c in cells))

        if header == expected_attributes:
            mapping = "name"
        elif len(header) == len(expected_attributes):
            # Es. glass: il dataset usa A..K, il file RFD usa ID..Type.
            mapping = "position"
        else:
            raise ValueError(
                f"{path}: dataset has {len(header)} columns, "
                f"RFD schema has {len(expected_attributes)}"
            )
        if len(types) != len(expected_attributes):
            raise ValueError(
                f"{path}: {len(types)} column types for "
                f"{len(expected_attributes)} columns"
            )
        return cls(expected_attributes, rows, types, path, mapping)

    # ------------------------------------------------------------- distanze
    # Calcola e memorizza la matrice delle distanze di una colonna.
    #
    # Il calcolo è lazy: la matrice viene costruita alla prima richiesta e
    # poi riusata. Per i valori mancanti la matrice contiene ``-1``.
    #
    # @param attribute: nome della colonna da elaborare.
    # @return: matrice ``n x n`` di ``float64``; le posizioni con almeno un
    #     valore mancante valgono ``-1``.
    # @throws ValueError: se ``attribute`` non appartiene alla relazione.
    def _build_matrix(self, attribute: str) -> np.ndarray:
        index = self.attributes.index(attribute)
        kind = self.types[index]
        values = [row[index] for row in self.rows]
        valid = [i for i, value in enumerate(values) if value is not None]
        present = [values[i] for i in valid]
        if not present:
            matrix = np.full((self.n, self.n), -1.0, dtype=np.float64)
            self._matrices[attribute] = matrix
            return matrix

        if kind == "C":
            codes = np.array([ord(value[0]) for value in present], dtype=np.int64)
            submatrix = np.abs(codes[:, None] - codes[None, :]).astype(np.float64)
        else:  # D, B: numerico se possibile, altrimenti edit distance
            numeric = _try_parse_numeric(present)
            if numeric is not None:
                submatrix = np.abs(numeric[:, None] - numeric[None, :])
            else:
                unique, inverse = np.unique(
                    np.array(present, dtype=object), return_inverse=True
                )
                unique_matrix = _levenshtein_matrix(
                    [str(v) for v in unique], [str(v) for v in unique]
                )
                submatrix = unique_matrix[np.ix_(inverse, inverse)]

        matrix = np.full((self.n, self.n), -1.0, dtype=np.float64)
        matrix[np.ix_(valid, valid)] = submatrix
        self._matrices[attribute] = matrix
        return matrix

    # Restituisce la matrice delle distanze di una colonna, costruendola se serve.
    #
    # @param attribute: nome della colonna.
    # @return: matrice ``n x n`` già memorizzata o appena calcolata.
    # @throws ValueError: se la colonna non esiste.
    def pair_matrix(self, attribute: str) -> np.ndarray:
        if attribute not in self._matrices:
            self._build_matrix(attribute)
        return self._matrices[attribute]

    # Verifica se il LHS della RFD non ammette nessuna coppia distinta.
    #
    # È usata solo per le regole con soglia RHS 0: in quel caso una regola
    # chiave non può essere una rappresentante operativa. La diagonale è
    # esclusa perché una tupla non può essere donatrice di se stessa.
    #
    # @param rfd: regola da verificare.
    # @param attributes: schema completo della relazione.
    # @return: ``True`` se nessuna coppia ``(i, j)`` con ``i != j`` soddisfa
    #     tutte le condizioni LHS; ``False`` altrimenti.
    # @throws ValueError: se un attributo della regola non esiste o manca
    #     una soglia.
    def is_key(self, rfd: RFD, attributes: tuple[str, ...]) -> bool:
        admitted = np.ones((self.n, self.n), dtype=bool)
        for attribute in rfd.lhs_attributes(attributes):
            matrix = self.pair_matrix(attribute)
            threshold = rfd.threshold_of(attributes, attribute)
            admitted &= (matrix >= 0) & (matrix <= threshold)
        np.fill_diagonal(admitted, False)
        return not bool(admitted.any())


# --------------------------------------------------------------------------- #
# Insiemi di donatori
# --------------------------------------------------------------------------- #
# Raccoglie le maschere e le metriche di supporto di una singola RFD.
#
# I campi sono:
# - ``rfd``: regola di origine;
# - ``mask``: maschera 1D delle coppie ``(t_inc, t_don)`` ammesse;
# - ``present_mask``: maschera 1D delle coppie in cui tutto il LHS è
#   presente, indipendentemente dalle soglie;
# - ``size``: numero di coppie ammesse (somma di ``mask``);
# - ``lhs_size``: numero di attributi attivi nel LHS;
# - ``key``: per la soglia RHS 0 indica che nessuna coppia soddisfa il LHS.
@dataclass
class DonorInfo:
    rfd: RFD
    mask: np.ndarray
    present_mask: np.ndarray
    size: int
    lhs_size: int
    key: bool


# Separa le righe incomplete da quelle che possono fare da donatrici.
#
# Per il RHS scelto, ``t_inc`` sono le righe con valore mancante e
# ``t_don`` quelle con valore presente. Gli indici sono posizioni nelle
# righe della ``Relation`` e servono a costruire le maschere delle coppie.
#
# @param relation: relazione caricata in memoria.
# @param attributes: schema completo, nello stesso ordine del dataset.
# @param rhs: attributo di destra da analizzare.
# @return: due array ``int64``: indici delle righe incomplete e indici delle
#     righe donatrici. Se una delle due categorie è vuota, l'array
#     corrispondente ha lunghezza zero.
# @throws ValueError: se ``rhs`` non appartiene allo schema.
def rhs_context(
    relation: Relation, attributes: tuple[str, ...], rhs: str
) -> tuple[np.ndarray, np.ndarray]:
    index = attributes.index(rhs)
    incomplete = np.array(
        [i for i, row in enumerate(relation.rows) if row[index] is None],
        dtype=np.int64,
    )
    donors = np.array(
        [i for i, row in enumerate(relation.rows) if row[index] is not None],
        dtype=np.int64,
    )
    return incomplete, donors


# Costruisce le maschere delle coppie ammesse e delle coppie valutabili.
#
# La maschera ``mask`` applica tutte le soglie LHS. La maschera ``present``
# ignora le soglie e tiene solo le coppie in cui ogni attributo del LHS è
# presente su entrambi i lati: serve a confrontare due regole senza
# penalizzarle per valori mancanti. Una distanza ``-1`` (valore mancante)
# esclude la coppia da entrambe le maschere.
#
# @param rfd: regola da valutare.
# @param relation: relazione con le matrici di distanza.
# @param attributes: schema completo della relazione.
# @param incomplete: indici delle righe con RHS mancante.
# @param donors: indici delle righe con RHS presente.
# @return: due array 1D di ``bool`` allineati alle coppie in ordine
#     ``(t_inc, t_don)``; se uno dei due contesti è vuoto restituisce due
#     array vuoti.
# @throws ValueError: se un attributo della regola non esiste o manca una
#     soglia.
def donor_mask(
    rfd: RFD,
    relation: Relation,
    attributes: tuple[str, ...],
    incomplete: np.ndarray,
    donors: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    if len(incomplete) == 0 or len(donors) == 0:
        empty = np.zeros(0, dtype=bool)
        return empty, empty
    mask = np.ones((len(incomplete), len(donors)), dtype=bool)
    present = np.ones((len(incomplete), len(donors)), dtype=bool)
    for attribute in rfd.lhs_attributes(attributes):
        threshold = rfd.threshold_of(attributes, attribute)
        distances = relation.pair_matrix(attribute)
        submatrix = distances[np.ix_(incomplete, donors)]
        present &= submatrix >= 0
        mask &= (submatrix >= 0) & (submatrix <= threshold)
    return mask.ravel(), present.ravel()


# Calcola le maschere dei donatori per tutte le regole di un file.
#
# I contesti ``(incomplete, donors)`` sono calcolati una sola volta per ogni
# RHS e riusati per tutte le regole con lo stesso lato destro. Per le regole
# con soglia RHS 0 viene anche verificato se sono chiave.
#
# @param rfds: regole lette dal file RFD.
# @param attributes: schema completo della relazione.
# @param relation: dataset con le matrici di distanza.
# @return: un dizionario ``{indice_regola: DonorInfo}`` e un dizionario
#     ``{rhs: (incomplete, donors)}`` con i contesti condivisi.
# @throws ValueError: se una regola non è coerente con lo schema o se una
#     matrice di distanza non può essere costruita.
def compute_donor_info(
    rfds: list[RFD],
    attributes: tuple[str, ...],
    relation: Relation,
) -> tuple[dict[int, DonorInfo], dict[str, tuple[np.ndarray, np.ndarray]]]:
    contexts: dict[str, tuple[np.ndarray, np.ndarray]] = {}
    for rhs in {rfd.rhs for rfd in rfds}:
        contexts[rhs] = rhs_context(relation, attributes, rhs)

    donor_infos: dict[int, DonorInfo] = {}
    for rfd in rfds:
        incomplete, donors = contexts[rfd.rhs]
        mask, present = donor_mask(rfd, relation, attributes, incomplete, donors)
        is_key = False
        if rfd.rhs_threshold(attributes) == 0.0:
            is_key = relation.is_key(rfd, attributes)
        donor_infos[rfd.index] = DonorInfo(
            rfd=rfd,
            mask=mask,
            present_mask=present,
            size=int(mask.sum()),
            lhs_size=len(rfd.lhs_attributes(attributes)),
            key=is_key,
        )
    return donor_infos, contexts


# Calcola la copertura reciproca tra due insiemi di donatori.
#
# La formula è ``Cov(A→B) = |A ∩ B| / |A|``. Se ``common`` è fornito, il
# confronto viene ristretto alle coppie valutabili da entrambe le regole:
# una coppia con un attributo mancante non entra né nel numeratore né nel
# denominatore. Questo è il cuore della correzione per i valori mancanti.
#
# @param left: maschera booleana del primo insieme.
# @param right: maschera booleana del secondo insieme.
# @param size_left: cardinalità di ``left`` se già calcolata; altrimenti
#     viene ricavata dalla maschera.
# @param size_right: cardinalità di ``right`` se già calcolata.
# @param common: maschera opzionale delle coppie valutabili da entrambe. Se
#     presente, le cardinalità vengono ricalcolate dopo il filtro.
# @return: coppia ``(Cov(left→right), Cov(right→left))``, oppure ``None``
#     se una delle due cardinalità è zero o se le forme non coincidono.
def coverage_pair(
    left: np.ndarray,
    right: np.ndarray,
    size_left: int | None = None,
    size_right: int | None = None,
    common: np.ndarray | None = None,
) -> tuple[float, float] | None:
    if left.shape != right.shape or left.size == 0:
        return None
    if common is not None:
        if common.shape != left.shape:
            return None
        left = left & common
        right = right & common
        size_left = int(left.sum())
        size_right = int(right.sum())
    elif size_left is None:
        size_left = int(left.sum())
    if size_right is None:
        size_right = int(right.sum())
    if size_left == 0 or size_right == 0:
        return None
    intersection = int(np.logical_and(left, right).sum())
    return intersection / size_left, intersection / size_right


# Calcola la similarità grezza, senza filtro sui valori mancanti.
#
# Serve solo per il debug e per il flag ``--verbose``: mostra quale sarebbe
# la copertura se le coppie non valutabili non fossero escluse. Non usare
# questo valore per il clustering.
#
# @param left: informazioni della prima regola.
# @param right: informazioni della seconda regola.
# @return: minimo delle due coperture grezze, oppure ``-1`` se non è
#     definita.
def similarity_raw(left: DonorInfo, right: DonorInfo) -> float:
    pair = coverage_pair(left.mask, right.mask, left.size, right.size)
    if pair is None:
        return -1.0
    return min(pair)


# Misura l'equivalenza semantica tra due regole sul loro comune dominio.
#
# Il confronto è ristretto alle coppie in cui tutti gli attributi del LHS di
# entrambe le regole sono presenti. In questo modo un attributo in più non
# penalizza l'equivalenza quando i suoi valori mancano: la coppia non è
# valutabile da entrambe e non è una vera discrepanza semantica.
#
# @param left: informazioni della prima regola.
# @param right: informazioni della seconda regola.
# @return: minimo tra le due coperture reciproche, in ``[0, 1]``; ``-1`` se
#     la copertura non è definita (donor set vuoto o nessuna coppia
#     valutabile), così le regole senza donatori non vengono mai fuse.
def similarity(left: DonorInfo, right: DonorInfo) -> float:
    if left.present_mask.shape != right.present_mask.shape:
        return -1.0
    common = left.present_mask & right.present_mask
    pair = coverage_pair(left.mask, right.mask, common=common)
    if pair is None:
        return -1.0
    return min(pair)


# --------------------------------------------------------------------------- #
# Clustering
# --------------------------------------------------------------------------- #
# Esegue il complete linkage in Python quando scipy non è disponibile.
#
# A ogni passo unisce i due cluster con la distanza massima tra i membri più
# vicina, purché non superi ``epsilon``. È un fallback per gruppi piccoli:
# la versione con scipy è preferita per efficienza.
#
# @param distance: matrice quadrata delle distanze, con diagonale a zero.
# @param epsilon: soglia massima di distanza per unire due cluster.
# @return: lista di etichette, una per riga della matrice; etichette uguali
#     indicano lo stesso cluster.
def _complete_linkage_fallback(distance: np.ndarray, epsilon: float) -> list[int]:
    n = distance.shape[0]
    clusters: list[list[int]] = [[i] for i in range(n)]
    while len(clusters) > 1:
        best = None
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                worst = max(
                    distance[a, b] for a in clusters[i] for b in clusters[j]
                )
                if best is None or worst < best[0]:
                    best = (worst, i, j)
        assert best is not None
        worst, i, j = best
        if worst > epsilon:
            break
        clusters[i].extend(clusters[j])
        clusters.pop(j)
    labels = np.zeros(n, dtype=int)
    for label, members in enumerate(clusters):
        for member in members:
            labels[member] = label
    return labels.tolist()


# Raggruppa regole equivalenti dello stesso RHS e della stessa soglia.
#
# Calcola la similarità per ogni coppia, la trasforma in distanza
# ``1 - similarità`` e applica il complete linkage. Una similarità non
# definita (``-1``) viene trattata come distanza ``2``: le regole senza
# donatori restano separate. Se ``verbose`` è attivo, stampa le coppie
# recuperate grazie alla gestione dei valori mancanti.
#
# @param rules: regole dello stesso gruppo, ordinate per indice.
# @param donor_infos: maschere e metriche di ogni regola.
# @param epsilon: tolleranza massima di distanza per stare nello stesso
#     cluster; la soglia di copertura è ``1 - epsilon``.
# @param attributes: schema completo, usato solo per il messaggio verbose.
# @param verbose: se ``True`` stampa le coppie recuperate.
# @return: lista di cluster (ognuno con regole ordinate per indice) e
#     matrice di similarità usata per la scelta della rappresentante.
def cluster_group(
    rules: list[RFD],
    donor_infos: dict[int, DonorInfo],
    epsilon: float,
    attributes: tuple[str, ...] | None = None,
    verbose: bool = False,
) -> tuple[list[list[RFD]], np.ndarray]:
    n = len(rules)
    if n == 1:
        return [rules], np.zeros((1, 1), dtype=np.float64)

    similarity_matrix = np.full((n, n), -1.0, dtype=np.float64)
    for i in range(n):
        for j in range(i + 1, n):
            left, right = rules[i], rules[j]
            value = similarity(donor_infos[left.index], donor_infos[right.index])
            similarity_matrix[i, j] = value
            similarity_matrix[j, i] = value
            if verbose and value >= 1.0 - epsilon:
                raw = similarity_raw(donor_infos[left.index], donor_infos[right.index])
                if raw < 1.0 - epsilon:
                    diff = set()
                    if attributes is not None:
                        diff = set(left.lhs_attributes(attributes)) ^ set(
                            right.lhs_attributes(attributes)
                        )
                    diff_text = ", ".join(sorted(diff)) if diff else "attributi LHS"
                    print(
                        f"[recuperata] #{left.index} e #{right.index}: "
                        f"copertura {raw:.4f} -> {value:.4f}; "
                        f"attributi non comuni: {diff_text}",
                        flush=True,
                    )

    distance = np.where(similarity_matrix < 0, 2.0, 1.0 - similarity_matrix)
    np.fill_diagonal(distance, 0.0)

    if _HAS_SCIPY:
        condensed = squareform(distance, checks=False)
        linkage_matrix = linkage(condensed, method="complete")
        labels = fcluster(linkage_matrix, t=epsilon, criterion="distance")
        labels = [int(label) for label in labels]
    else:
        labels = _complete_linkage_fallback(distance, epsilon)

    clusters: dict[int, list[RFD]] = defaultdict(list)
    for rule, label in zip(rules, labels):
        clusters[label].append(rule)
    cluster_list = [
        sorted(members, key=lambda r: r.index) for members in clusters.values()
    ]
    return cluster_list, similarity_matrix


# --------------------------------------------------------------------------- #
# Scelta della rappresentante
# --------------------------------------------------------------------------- #
# Descrive la scelta della rappresentante dentro un cluster.
#
# I campi sono:
# - ``representative``: regola eletta;
# - ``eligible``: candidati rimasti dopo il Criterio 1 e il vincolo chiave;
# - ``scores``: somma delle distanze di ogni regola del cluster dalle altre;
# - ``min_lhs_size``: dimensione minima del LHS nel cluster;
# - ``key_relaxed``: ``True`` se, per evitare una regola chiave, è stato
#   necessario accettare un LHS più lungo.
@dataclass
class RepresentativeChoice:
    representative: RFD
    eligible: list[RFD]
    scores: dict[int, float]
    min_lhs_size: int
    key_relaxed: bool


# Sceglie una sola rappresentante applicando i due criteri del cluster.
#
# Procedura:
# 1. **Condizioni ridondanti**: tiene le regole con il numero minimo di
#    attributi LHS.
# 2. **Regola centrale**: tra quelle, sceglie la regola che minimizza la
#    somma delle distanze da tutte le altre; a parità, la prima nel file.
#
# Se la soglia RHS è 0 e la scelta cadrebbe su una regola chiave, preferisce
# la regola non chiave più centrale. Se tutte le regole del LHS minimo sono
# chiave, accetta un LHS più lungo e segnala ``key_relaxed=True``.
#
# @param cluster: regole equivalenti che formano il cluster.
# @param rules: tutte le regole del gruppo, nell'ordine della matrice
#     ``similarity_matrix``.
# @param donor_infos: maschere e metriche di ogni regola.
# @param similarity_matrix: matrice di similarità del gruppo.
# @return: un ``RepresentativeChoice`` con la regola scelta, i candidati, i
#     punteggi e l'eventuale rilassamento del vincolo chiave.
def choose_representative(
    cluster: list[RFD],
    rules: list[RFD],
    donor_infos: dict[int, DonorInfo],
    similarity_matrix: np.ndarray,
) -> RepresentativeChoice:
    positions = {rule.index: position for position, rule in enumerate(rules)}

    min_lhs_size = min(donor_infos[rule.index].lhs_size for rule in cluster)
    candidates = [
        rule for rule in cluster
        if donor_infos[rule.index].lhs_size == min_lhs_size
    ]

    key_relaxed = False
    if any(donor_infos[rule.index].key for rule in cluster):
        non_key = [rule for rule in candidates if not donor_infos[rule.index].key]
        if non_key:
            candidates = non_key
        else:
            all_non_key = [
                rule for rule in cluster if not donor_infos[rule.index].key
            ]
            if all_non_key:
                candidates = all_non_key
                key_relaxed = True
            # se sono tutte chiave, non c'è una scelta non chiave possibile:
            # si tiene la centrale del LHS minimo e lo si segnala nel report.

    scores: dict[int, float] = {}
    for rule in cluster:
        position = positions[rule.index]
        total = 0.0
        for other in cluster:
            if other.index == rule.index:
                continue
            value = similarity_matrix[position, positions[other.index]]
            total += 1.0 - (value if value >= 0 else 0.0)
        scores[rule.index] = total

    chosen = min(candidates, key=lambda r: (scores.get(r.index, float("inf")), r.index))
    return RepresentativeChoice(
        representative=chosen,
        eligible=candidates,
        scores=scores,
        min_lhs_size=min_lhs_size,
        key_relaxed=key_relaxed,
    )


# --------------------------------------------------------------------------- #
# Pruning
# --------------------------------------------------------------------------- #
# Registra un cluster e la rappresentante che sopravvive al pruning.
#
# I campi sono:
# - ``position``: indice della prima regola del cluster, usato per l'ordine
#   del file di output;
# - ``representative``: regola scritta nel file potato;
# - ``cluster``: tutte le regole del cluster;
# - ``rules``: tutte le regole del gruppo, necessarie per i punteggi;
# - ``choice``: dettagli della scelta della rappresentante;
# - ``group_key``: coppia ``(RHS, soglia RHS)`` del gruppo.
@dataclass
class KeptRecord:
    position: int
    representative: RFD
    cluster: list[RFD]
    rules: list[RFD]
    choice: RepresentativeChoice
    group_key: tuple[str, float]


# Esegue l'intera potatura e restituisce i cluster con le rappresentanti.
#
# Le regole sono raggruppate per ``(RHS, soglia RHS)``; dentro ogni gruppo
# vengono clusterizzate e per ogni cluster viene scelta una rappresentante.
# Il record conserva la posizione della prima regola del cluster, così il
# file potato mantiene l'ordine posizionale usato da RENUVER.
#
# @param rfds: regole lette dal file RFD.
# @param attributes: schema completo della relazione.
# @param relation: dataset con i valori mancanti.
# @param epsilon: tolleranza di copertura per l'equivalenza.
# @param verbose: se ``True`` stampa le coppie recuperate.
# @return: lista di ``KeptRecord`` ordinata per posizione, dizionario delle
#     informazioni sui donatori e gruppi usati per il report.
# @throws ValueError: se una regola o una matrice non è coerente.
def prune(
    rfds: list[RFD],
    attributes: tuple[str, ...],
    relation: Relation,
    epsilon: float,
    verbose: bool = False,
) -> tuple[list[KeptRecord], dict[int, DonorInfo], dict[tuple[str, float], list[RFD]]]:
    donor_infos, _contexts = compute_donor_info(rfds, attributes, relation)

    groups: dict[tuple[str, float], list[RFD]] = defaultdict(list)
    for rfd in rfds:
        groups[(rfd.rhs, rfd.rhs_threshold(attributes))].append(rfd)

    records: list[KeptRecord] = []
    for group_key, group_rules in sorted(groups.items()):
        group_rules = sorted(group_rules, key=lambda r: r.index)
        clusters, similarity_matrix = cluster_group(
            group_rules, donor_infos, epsilon, attributes, verbose
        )
        for cluster in clusters:
            choice = choose_representative(cluster, group_rules, donor_infos, similarity_matrix)
            records.append(
                KeptRecord(
                    position=min(rule.index for rule in cluster),
                    representative=choice.representative,
                    cluster=cluster,
                    rules=group_rules,
                    choice=choice,
                    group_key=group_key,
                )
            )
    records.sort(key=lambda record: record.position)
    return records, donor_infos, groups


# --------------------------------------------------------------------------- #
# Report
# --------------------------------------------------------------------------- #
# Formatta una regola per le tabelle Markdown del report.
#
# @param rfd: regola da formattare.
# @param attributes: schema completo della relazione.
# @return: stringa nel formato ``#indice `regola canonica```.
# @throws ValueError: se la regola non è coerente con lo schema.
def _format_rule(rfd: RFD, attributes: tuple[str, ...]) -> str:
    return f"#{rfd.index} `{rfd.canonical(attributes)}`"


# Spiega in italiano perché una regola non è la rappresentante.
#
# La priorità dei motivi è: regola chiave (solo RHS 0), condizioni
# ridondanti, punteggio peggiore, parità di punteggio, variante meno
# centrale. Il testo è usato nel report e nell'elenco dei cluster.
#
# @param rule: regola scartata.
# @param record: cluster e rappresentante di riferimento.
# @param donor_infos: metriche e maschere di tutte le regole.
# @return: frase breve e leggibile con il motivo dello scarto.
def _discard_reason(
    rule: RFD,
    record: KeptRecord,
    donor_infos: dict[int, DonorInfo],
) -> str:
    info = donor_infos[rule.index]
    representative_info = donor_infos[record.representative.index]
    if info.key and record.group_key[1] == 0.0:
        return "regola chiave (nessuna coppia soddisfa il LHS)"
    if info.lhs_size > representative_info.lhs_size:
        extra = info.lhs_size - representative_info.lhs_size
        return f"condizione ridondante ({extra} attributo/i in più del rappresentante)"
    representative_score = record.choice.scores.get(record.representative.index, 0.0)
    score = record.choice.scores.get(rule.index, 0.0)
    if score > representative_score + 1e-9:
        return f"sbilanciata (somma distanze {score:.4f} contro {representative_score:.4f})"
    if abs(score - representative_score) <= 1e-9:
        return "a parità di distanza, si tiene la prima nell'ordine del file"
    return "variante meno centrale"


# Genera il report Markdown completo di una esecuzione di potatura.
#
# Il report contiene configurazione, riepilogo, lettura del risultato,
# esempi dei due criteri, elenco dei cluster con più di una regola,
# esempio di regole non fuse e limiti dell'esecuzione. È pensato per essere
# letto da uno studente o da un docente, non solo per il debug.
#
# @param records: cluster sopravvissuti con la loro rappresentante.
# @param donor_infos: maschere e metriche di tutte le regole.
# @param groups: regole raggruppate per ``(RHS, soglia RHS)``.
# @param attributes: schema completo della relazione.
# @param initial_count: numero di RFD nel file originale.
# @param epsilon: tolleranza usata per l'equivalenza.
# @param rfd_name: nome del file RFD originale.
# @param dataset_name: nome del dataset usato.
# @param dataset_key: nome del dataset specifico, usato nel titolo.
# @param threshold: soglia di scoperta X.
# @param output_path: percorso del CSV potato, citato nel report.
# @return: il report completo come stringa Markdown.
# @throws ValueError: se una regola non è coerente con lo schema o manca
#     una soglia.
def build_report(
    records: list[KeptRecord],
    donor_infos: dict[int, DonorInfo],
    groups: dict[tuple[str, float], list[RFD]],
    attributes: tuple[str, ...],
    initial_count: int,
    epsilon: float,
    rfd_name: str,
    dataset_name: str,
    dataset_key: str,
    threshold: int,
    output_path: Path,
) -> str:
    kept_count = len(records)
    removed_count = initial_count - kept_count
    reduction = (
        100.0 * removed_count / initial_count if initial_count else 0.0
    )
    multi_rule_clusters = [record for record in records if len(record.cluster) > 1]
    singletons = [record for record in records if len(record.cluster) == 1]
    empty_donor_infos = [info for info in donor_infos.values() if info.size == 0]
    speedup_factor = (initial_count / kept_count) ** 2 if kept_count else float("inf")

    lines: list[str] = []
    lines.append(f"# Potatura semantica delle RFD — {dataset_key}, soglia di scoperta X={threshold}")
    lines.append("")
    lines.append(
        "Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra "
        "due regole è ristretto alle coppie in cui tutti gli attributi del LHS "
        "di entrambe sono presenti: un valore mancante su un attributo "
        "differenziale non penalizza l'equivalenza. La rappresentante è scelta "
        "con i due soli criteri del cluster (LHS minimo, regola centrale)."
    )
    lines.append("")
    lines.append("## Configurazione")
    lines.append("")
    lines.append(f"- File RFD: `{rfd_name}`")
    lines.append(f"- Dataset: `{dataset_name}`")
    lines.append(f"- Tolleranza sulle coperture: epsilon = {epsilon:g}")
    lines.append(
        "- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta "
        "isolata); in questa prima esecuzione le fasce vicine non sono unite."
    )
    lines.append("")
    lines.append("## Riepilogo")
    lines.append("")
    lines.append("| metrica | valore |")
    lines.append("|---|---:|")
    lines.append(f"| RFD iniziali | {initial_count} |")
    lines.append(f"| RFD dopo il pruning | {kept_count} |")
    lines.append(f"| RFD rimosse | {removed_count} |")
    lines.append(f"| Riduzione | {reduction:.1f}% |")
    lines.append(f"| Gruppi (RHS, soglia RHS) | {len(groups)} |")
    lines.append(f"| Cluster totali | {len(records)} |")
    lines.append(f"| Cluster con più di una RFD | {len(multi_rule_clusters)} |")
    lines.append(f"| Cluster da una sola RFD | {len(singletons)} |")
    lines.append(f"| RFD con donor set vuoto (non fuse) | {len(empty_donor_infos)} |")
    lines.append(
        f"| Stima del fattore quadratico (iniziali/finali)^2 | {speedup_factor:.2f}x |"
    )
    lines.append("")

    # ---------------------------------------------------------- reading
    global_min = (
        min(
            similarity(donor_infos[a.index], donor_infos[b.index])
            for record in multi_rule_clusters
            for i, a in enumerate(record.cluster)
            for b in record.cluster[i + 1:]
        )
        if multi_rule_clusters
        else float("nan")
    )
    lines.append("## Lettura del risultato")
    lines.append("")
    lines.append(
        f"La riduzione è {reduction:.1f}% ({removed_count} regole su {initial_count}). Le "
        "regole con donor set vuoto non hanno una copertura definita e restano "
        "singleton; per questo una parte delle regole non viene fusa. Non c'è "
        "nessun filtro di supporto: dentro ogni cluster la rappresentante è "
        "scelta solo con i due criteri (LHS minimo e regola centrale)."
    )
    if multi_rule_clusters:
        lines.append(
            f"Nei {len(multi_rule_clusters)} cluster fusi la copertura reciproca minima è "
            f"{global_min:.4f}, sopra la soglia {1 - epsilon:.2f}."
        )
    lines.append("")

    # ------------------------------------------------- criterion 1 example
    # Scrive una tabella di esempio con regole, donatori e distanze.
    #
    # @param displayed_rules: regole da mostrare, nell'ordine desiderato.
    # @param record: cluster di riferimento per il punteggio e lo scarto.
    def write_rule_table(displayed_rules: list[RFD], record: KeptRecord) -> None:
        representative = record.representative
        representative_info = donor_infos[representative.index]
        lines.append(
            "| # | regola | attributi LHS | donatori | somma distanze | "
            "distanza dal rappresentante | esito |"
        )
        lines.append("|---:|---|---:|---:|---:|---:|---|")
        for rule in displayed_rules:
            info = donor_infos[rule.index]
            value = similarity(representative_info, info)
            distance = 1.0 - value if value >= 0 else float("inf")
            if rule.index == representative.index:
                outcome = "**rappresentante**"
            else:
                outcome = _discard_reason(rule, record, donor_infos)
            lines.append(
                f"| {rule.index} | `{rule.canonical(attributes)}` | "
                f"{info.lhs_size} | {info.size} | "
                f"{record.choice.scores.get(rule.index, 0.0):.4f} | "
                f"{distance:.4f} | {outcome} |"
            )

    lines.append("## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti")
    lines.append("")
    criterion1_options: list[tuple[int, int, int, KeptRecord, RFD]] = []
    for record in multi_rule_clusters:
        representative = record.representative
        representative_info = donor_infos[representative.index]
        representative_lhs = set(representative.lhs_attributes(attributes))
        extras = [
            rule for rule in record.cluster
            if donor_infos[rule.index].lhs_size > representative_info.lhs_size
        ]
        if not extras:
            continue
        strict = [
            rule for rule in extras
            if representative_lhs.issubset(set(rule.lhs_attributes(attributes)))
            and similarity(representative_info, donor_infos[rule.index]) >= 1.0 - 1e-12
        ]
        if not strict:
            continue
        extra = max(strict, key=lambda r: (donor_infos[r.index].lhs_size, -r.index))
        # La dimensione del donor set serve solo a scegliere un esempio leggibile,
        # non è un criterio di pruning.
        donor_support = min(representative_info.size, donor_infos[extra.index].size)
        criterion1_options.append(
            (donor_support, donor_infos[extra.index].lhs_size - representative_info.lhs_size,
             len(record.cluster), record, extra)
        )
    if criterion1_options:
        _donor_support, _extra_rule, _cluster_size, record, extra = max(
            criterion1_options, key=lambda item: (item[0], item[1], item[2])
        )
        representative = record.representative
        representative_info = donor_infos[representative.index]
        lines.append(
            f"Gruppo: RHS={record.group_key[0]}, soglia RHS="
            f"{record.group_key[1]:g}. Cluster di {len(record.cluster)} regole; "
            f"rappresentante scelta: {_format_rule(representative, attributes)}."
        )
        lines.append("")
        displayed_rules = [representative, extra]
        for rule in record.cluster:
            if len(displayed_rules) >= 3:
                break
            if rule not in displayed_rules and donor_infos[rule.index].lhs_size == representative_info.lhs_size:
                displayed_rules.append(rule)
        displayed_rules = sorted(displayed_rules, key=lambda r: r.index)
        write_rule_table(displayed_rules, record)
        lines.append("")
        lines.append(
            f"La regola #{extra.index} ha {donor_infos[extra.index].lhs_size} attributi "
            f"LHS contro {representative_info.lhs_size} di #{representative.index}, ma ammette gli "
            f"stessi donatori (distanza {1.0 - similarity(representative_info, donor_infos[extra.index]):.4f}, "
            "quindi copertura 100%). L'attributo in più non discrimina nulla: è "
            "condizione ridondante. Il Criterio 1 tiene la regola più sintetica."
        )
        if len(displayed_rules) > 2:
            lines.append(
                "Le altre regole mostrate a parità di dimensionalità non sono "
                "condizioni ridondanti: sono varianti equivalenti e vengono decise dal "
                "Criterio 2 (o dal tie-break)."
            )
    else:
        lines.append("Nessun cluster con una regola a LHS più lungo: non c'è un esempio del Criterio 1.")
    lines.append("")

    # ------------------------------------------------- criterion 2 example
    lines.append("## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale")
    lines.append("")
    criterion2_options: list[tuple[float, int, KeptRecord, RFD]] = []
    for record in multi_rule_clusters:
        representative = record.representative
        representative_info = donor_infos[representative.index]
        same_lhs_size = [
            rule for rule in record.cluster
            if donor_infos[rule.index].lhs_size == representative_info.lhs_size
        ]
        if len(same_lhs_size) < 2:
            continue
        scores = [record.choice.scores.get(rule.index, 0.0) for rule in same_lhs_size]
        spread = max(scores) - min(scores)
        if spread <= 1e-9:
            continue
        extreme = max(same_lhs_size, key=lambda r: (record.choice.scores.get(r.index, 0.0), -r.index))
        criterion2_options.append((spread, len(same_lhs_size), record, extreme))
    if criterion2_options:
        _score_spread, _cluster_size, record, extreme = max(
            criterion2_options, key=lambda item: (item[0], item[1], -item[2].position)
        )
        representative = record.representative
        representative_info = donor_infos[representative.index]
        representative_score = record.choice.scores.get(representative.index, 0.0)
        lines.append(
            f"Gruppo: RHS={record.group_key[0]}, soglia RHS="
            f"{record.group_key[1]:g}. Cluster di {len(record.cluster)} regole; "
            f"rappresentante scelta: {_format_rule(representative, attributes)}."
        )
        lines.append("")
        displayed_rules = [representative, extreme]
        same_lhs_set = [
            rule for rule in record.cluster
            if rule not in displayed_rules
            and donor_infos[rule.index].lhs_size == representative_info.lhs_size
            and rule.lhs_attributes(attributes) == representative.lhs_attributes(attributes)
        ]
        if same_lhs_set:
            displayed_rules.append(same_lhs_set[0])
        different_lhs_rules = [
            rule for rule in record.cluster
            if rule not in displayed_rules
            and donor_infos[rule.index].lhs_size == representative_info.lhs_size
            and rule.lhs_attributes(attributes) != representative.lhs_attributes(attributes)
            and record.choice.scores.get(rule.index, 0.0) > representative_score + 1e-9
        ]
        if different_lhs_rules:
            displayed_rules.append(max(different_lhs_rules, key=lambda r: (record.choice.scores.get(r.index, 0.0), -r.index)))
        displayed_rules = sorted(displayed_rules, key=lambda r: r.index)
        write_rule_table(displayed_rules, record)
        lines.append("")
        outliers = [
            r for r in same_lhs_size
            if r.index != representative.index
            and record.choice.scores.get(r.index, 0.0) > representative_score + 1e-9
        ]
        outliers_text = ", ".join(f"#{r.index}" for r in outliers) or "nessuno"
        lines.append(
            f"Tra le regole rimaste a parità di dimensionalità "
            f"({representative_info.lhs_size} attributi), #{representative.index} ha la somma di "
            f"distanze minima ({representative_score:.4f}). Le regole con lo stesso "
            "insieme LHS del rappresentante possono avere lo stesso punteggio: "
            "sono comportamentalmente identiche e, a parità, si tiene la "
            "prima. Gli estremi con punteggio più alto sono: "
            f"{outliers_text}; il più sbilanciato è #{extreme.index} "
            f"({record.choice.scores.get(extreme.index, 0.0):.4f}). "
            "L'insieme esatto degli attributi degli estremi può essere diverso: "
            "il cluster è comportamentale, quindi il Criterio 2 misura la "
            "distanza, non l'identità sintattica."
        )
    else:
        lines.append(
            "Nessun cluster con estremi numerici tra regole a parità di "
            "dimensionalità: non c'è un esempio del Criterio 2."
        )
    lines.append("")

    # -------------------------------------------------------- cluster index
    lines.append("## Elenco dei cluster con più di una regola")
    lines.append("")
    if multi_rule_clusters:
        lines.append(
            "| gruppo | rappresentante | regole rimosse | motivi |"
        )
        lines.append("|---|---|---|---|")
        for record in sorted(multi_rule_clusters, key=lambda r: r.position):
            representative = record.representative
            removed_rules = [
                rule
                for rule in record.cluster
                if rule.index != representative.index
            ]
            reasons = Counter(
                _discard_reason(rule, record, donor_infos).split(" (")[0]
                for rule in removed_rules
            )
            removed_text = ", ".join(
                f"#{rule.index}" for rule in removed_rules
            )
            reason_text = "; ".join(
                f"{reason} × {count}" for reason, count in reasons.most_common()
            )
            lines.append(
                f"| RHS={record.group_key[0]}, soglia "
                f"{record.group_key[1]:g} | #{representative.index} `{representative.canonical(attributes)}` | "
                f"{removed_text} | {reason_text} |"
            )
    else:
        lines.append("Nessun cluster con più di una regola.")
    lines.append("")

    # --------------------------------------------------- non-merged example
    lines.append("## Esempio di regole NON fuse")
    lines.append("")
    non_merged: list[tuple[int, float, RFD, RFD, tuple[float, float]]] = []
    worst_pair: tuple[float, RFD, RFD] | None = None
    for group_rules in groups.values():
        for i, left in enumerate(group_rules):
            for right in group_rules[i + 1:]:
                value = similarity(donor_infos[left.index], donor_infos[right.index])
                if worst_pair is None or value < worst_pair[0]:
                    worst_pair = (value, left, right)
                common = (
                    donor_infos[left.index].present_mask & donor_infos[right.index].present_mask
                )
                pair = coverage_pair(
                    donor_infos[left.index].mask, donor_infos[right.index].mask, common=common
                )
                if pair is not None and value < 1.0 - epsilon:
                    donor_support = min(donor_infos[left.index].size, donor_infos[right.index].size)
                    non_merged.append((donor_support, value, left, right, pair))
    pair: tuple[float, float] | None = None
    if non_merged:
        # Prefer pairs with a non-trivial donor set, then the lowest coverage.
        _donor_support, value, left, right, pair = max(
            non_merged, key=lambda item: (item[0], -item[1])
        )
        worst = (value, left, right)
    else:
        worst = worst_pair
    if worst is not None and worst[0] < 1.0 - epsilon:
        value, left, right = worst
        if pair is None:
            common = (
                donor_infos[left.index].present_mask & donor_infos[right.index].present_mask
            )
            pair = coverage_pair(
                donor_infos[left.index].mask, donor_infos[right.index].mask, common=common
            )
        lines.append(
            f"Due regole dello stesso gruppo (RHS={left.rhs}, "
            f"soglia RHS={left.rhs_threshold(attributes):g}) restano separate:"
        )
        lines.append("")
        lines.append("| # | regola | donatori |")
        lines.append("|---:|---|---:|")
        lines.append(
            f"| {left.index} | `{left.canonical(attributes)}` | "
            f"{donor_infos[left.index].size} |"
        )
        lines.append(
            f"| {right.index} | `{right.canonical(attributes)}` | "
            f"{donor_infos[right.index].size} |"
        )
        lines.append("")
        if pair is None:
            lines.append(
                "La copertura non è definita: almeno una delle due regole ha un "
                "donor set vuoto (succede quando il RHS non ha valori mancanti "
                "nel dataset)."
            )
        else:
            cov_left, cov_right = pair
            lines.append(
                f"Copertura: Cov(A→B) = {cov_left:.2%}, Cov(B→A) = "
                f"{cov_right:.2%}; il minimo è {value:.2%}, sotto la soglia "
                f"{1 - epsilon:.0%}. Le soglie selezionano donatori troppo "
                "diversi: restano separate."
            )
            lines.append("")
    else:
        lines.append(
            "Tutte le coppie dei gruppi considerati sono risultate equivalenti "
            "entro la tolleranza: non c'è un esempio di regole non fuse."
        )
    lines.append("")

    # --------------------------------------------------------- time impact
    lines.append("## Impatto atteso sui tempi")
    lines.append("")
    lines.append(
        "Se il costo dominante di RENUVER è quadratico nel numero di regole, "
        f"passare da {initial_count} a {kept_count} regole riduce il termine quadratico di "
        f"circa **{speedup_factor:.1f} volte** "
        f"(({initial_count}/{kept_count})²). È una stima del termine dominante, non una "
        "misura: il tempo reale dipende anche dal numero di controlli per "
        "regola, dalla lunghezza delle regole e dall'implementazione. La misura "
        "vera richiede il test con il JAR di RENUVER."
    )
    lines.append("")

    # --------------------------------------------------------- limitations
    lines.append("## Limiti di questa prima esecuzione")
    lines.append("")
    lines.append(
        f"- In questa esecuzione {len(empty_donor_infos)} regole hanno donor set "
        "vuoto: nessuna coppia asimmetrica soddisfa il LHS, oppure il RHS non "
        "ha valori mancanti su questa versione dei dati. Restano singleton: "
        "la copertura non è definita. Il metodo si potrà applicare anche a "
        "loro con una versione del dataset che renda mancanti più celle, "
        "oppure misurando l'equivalenza sul lato veto (LHS)."
    )
    lines.append(
        "- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine "
        "non sono state unite in questa prima esecuzione. La soglia 0 è "
        "sempre isolata."
    )
    lines.append(
        "- La copertura dipende dalla versione del dataset e dai valori "
        "mancanti; versioni diverse possono cambiare leggermente i cluster."
    )
    lines.append(
        "- La stima dei tempi è teorica; il confronto con il JAR di RENUVER "
        "è il prossimo passo e non è stato eseguito."
    )
    lines.append("")
    lines.append("## File prodotti")
    lines.append("")
    lines.append(f"- File RFD potato: `{output_path}`")
    lines.append("")
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #
# Esegue la potatura da riga di comando e scrive CSV e report.
#
# Legge il file RFD e il dataset indicati (o ricavati dalla famiglia),
# calcola i donatori, esegue il pruning, scrive il CSV delle rappresentanti
# e il report Markdown nella cartella ``output/<famiglia>/<dataset>/soglia_<n>/``.
# Con ``--no-report`` scrive solo il CSV; con ``--non-stampare-report``
# scrive il report su file senza stamparlo a video.
#
# @param argv: argomenti della riga di comando; ``None`` usa ``sys.argv``.
# @return: ``0`` in caso di successo.
# @throws FileNotFoundError: se il file RFD o il dataset non esistono.
# @throws ValueError: se i file non rispettano il formato atteso.
# @throws OSError: se non è possibile creare la cartella di output.
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Potatura semantica basata sui donatori ammessi.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--dataset", choices=sorted(DATASETS), default="restaurant")
    parser.add_argument("--threshold", type=int, default=6)
    parser.add_argument("--rfd", type=Path, default=None)
    parser.add_argument("--dataset-file", type=Path, default=None)
    parser.add_argument("--epsilon", type=float, default=DEFAULT_EPSILON)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    parser.add_argument(
        "--no-report",
        action="store_true",
        help="scrive solo il file potato, senza il report lungo",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="stampa le coppie recuperate grazie alla gestione dei valori mancanti",
    )
    parser.add_argument(
        "--non-stampare-report",
        dest="silent_report",
        action="store_true",
        help="scrive il report su file ma non lo stampa a video",
    )
    args = parser.parse_args(argv)

    config = DATASETS[args.dataset]
    rfd_path = args.rfd or (RFD_DIR / config["rfd_pattern"].format(thr=args.threshold))
    dataset_path = args.dataset_file or (DATASET_DIR / config["dataset"])
    dataset_stem = dataset_path.stem
    if not rfd_path.exists():
        raise FileNotFoundError(rfd_path)
    if not dataset_path.exists():
        raise FileNotFoundError(dataset_path)

    attributes, rfds = parse_rfd_file(rfd_path)
    types = tuple(config["types"].split(","))
    relation = Relation.load(dataset_path, attributes, types)

    print(f"RFD: {rfd_path}")
    print(
        f"Dataset: {dataset_path} ({relation.n} righe, "
        f"mapping {relation.mapping})"
    )
    print(f"Tolleranza: {args.epsilon:g}")
    print()

    records, donor_infos, groups = prune(
        rfds, attributes, relation, args.epsilon, verbose=args.verbose
    )

    # Header originale, per non cambiare il formato del file.
    header_line = rfd_path.read_text(encoding="utf-8").splitlines()[0].strip()
    output_dir = (
        args.output_dir
        / args.dataset
        / dataset_stem
        / f"soglia_{args.threshold}"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = (
        output_dir
        / f"rfd_potate_{dataset_stem}_soglia_{args.threshold}.csv"
    )
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(header_line + "\n")
        for record in records:
            handle.write(record.representative.raw + "\n")

    if args.no_report:
        empty = sum(1 for info in donor_infos.values() if info.size == 0)
        print(
            f"RFD iniziali: {len(rfds)}; dopo: {len(records)}; "
            f"rimosse: {len(rfds) - len(records)} "
            f"({100.0 * (len(rfds) - len(records)) / len(rfds):.1f}%); "
            f"donor vuoto: {empty}"
        )
        print(f"File RFD potato scritto in: {output_path}")
        return 0

    report = build_report(
        records=records,
        donor_infos=donor_infos,
        groups=groups,
        attributes=attributes,
        initial_count=len(rfds),
        epsilon=args.epsilon,
        rfd_name=rfd_path.name,
        dataset_name=dataset_path.name,
        dataset_key=dataset_stem,
        threshold=args.threshold,
        output_path=output_path,
    )
    report_path = (
        output_dir
        / f"resoconto_pruning_{dataset_stem}_soglia_{args.threshold}.md"
    )
    report_path.write_text(report, encoding="utf-8")
    if not args.silent_report:
        print(report)
    print(f"Report scritto in: {report_path}")
    print(f"File RFD potato scritto in: {output_path}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except SystemExit:
        raise
    except KeyboardInterrupt:
        print("\nPotatura interrotta dall'utente.")
        raise SystemExit(0)
    except Exception as exc:
        print(f"Errore durante la potatura: {exc}")
        raise SystemExit(1)
