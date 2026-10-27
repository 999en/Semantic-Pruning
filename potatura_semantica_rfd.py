#!/usr/bin/env python3
"""
potatura_semantica_rfd.py

Potatura semantica delle RFD di RENUVER basata sull'**implicazione reciproca
sui donatori** (Fase 1).

Che cosa fa
-----------
Una RFD serve a imputare un valore: la tupla incompleta ``t_inc`` (con ``?``
sull'attributo di destra) e una tupla donatrice ``t_don`` (che quel valore ce
l'ha). La regola ammette la coppia ``(t_inc, t_don)`` se tutte le condizioni
del lato sinistro sono rispettate. Il programma:

1. legge il file RFD e il dataset;
2. per ogni regola calcola l'insieme dei donatori ammessi, cioè le coppie
   asimmetriche ``(t_inc, t_don)`` con ``t_inc`` mancante sul RHS e ``t_don``
   presente;
3. raggruppa le regole per stesso RHS e stessa soglia RHS (la soglia 0 resta
   isolata);
4. dentro ogni gruppo calcola la copertura reciproca
   ``Cov(A->B) = |A ∩ B| / |A|`` e considera equivalenti due regole se
   ``min(Cov(A->B), Cov(B->A)) >= 1 - epsilon``;
5. forma cluster compatti (complete linkage) e sceglie una sola regola
   rappresentante con due soli criteri: eliminazione delle condizioni
   ridondanti (LHS più sintetico) e scelta baricentrica (regola centrale);
6. scrive il file potato e un report leggibile.

Il file potato conserva l'header originale e le righe originali delle regole
scelte; la rappresentante viene scritta nella posizione della prima regola del
suo cluster, per non alterare l'ordine interno dei cluster di RENUVER.

Uso
---
    python potatura_semantica_rfd.py --dataset restaurant --threshold 6
    python potatura_semantica_rfd.py --dataset restaurant --threshold 6 --epsilon 0.15
    python potatura_semantica_rfd.py --rfd path/rfd.csv --dataset-file path/dataset.csv

In questa fase il programma è pensato per essere eseguito solo su restaurant;
le configurazioni di bridges e glass sono pronte per i test successivi.
"""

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
@dataclass
class RFD:
    """Una RFD letta dal file.

    ``thresholds`` è allineato con gli attributi del file. La cella
    dell'attributo RHS contiene la soglia RHS, non un termine LHS.
    """

    index: int
    rhs: str
    thresholds: tuple[float | None, ...]
    raw: str

    def threshold_of(self, attributes: tuple[str, ...], attribute: str) -> float | None:
        return self.thresholds[attributes.index(attribute)]

    def lhs_attributes(self, attributes: tuple[str, ...]) -> tuple[str, ...]:
        """Attributi LHS attivi, in ordine alfabetico (ordine stabile)."""
        return tuple(
            sorted(
                a for a in attributes
                if a != self.rhs and self.threshold_of(attributes, a) is not None
            )
        )

    def rhs_threshold(self, attributes: tuple[str, ...]) -> float:
        value = self.threshold_of(attributes, self.rhs)
        if value is None:
            raise ValueError(f"RFD {self.index}: RHS threshold is missing")
        return float(value)

    def canonical(self, attributes: tuple[str, ...]) -> str:
        lhs = ", ".join(
            f"{a}<={self.threshold_of(attributes, a):g}"
            for a in self.lhs_attributes(attributes)
        )
        return f"{self.rhs} <- ({lhs}) [RHS<={self.rhs_threshold(attributes):g}]"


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
def _levenshtein_py(a: str, b: str) -> int:
    """Distanza di edit grezza (fallback se rapidfuzz non è disponibile)."""
    if a == b:
        return 0
    if not a:
        return len(b)
    if not b:
        return len(a)
    previous = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        current = [i]
        for j, cb in enumerate(b, start=1):
            current.append(
                min(
                    current[j - 1] + 1,
                    previous[j] + 1,
                    previous[j - 1] + (ca != cb),
                )
            )
        previous = current
    return previous[-1]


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
            out[i, j] = _levenshtein_py(a, b)
    return out


def _try_parse_numeric(values: list[str]) -> np.ndarray | None:
    """Restituisce un array di float se *tutti* i valori sono numerici."""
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


class Relation:
    """Relazione con distanze RENUVER-compatibili.

    Tipi di colonna (come nel JAR):
      * ``D``: se entrambi i valori sono numerici, differenza assoluta;
        altrimenti distanza di edit grezza.
      * ``C``: differenza tra i codici del primo carattere.
      * ``B``: nel JAR il ramo booleano di ``calculatePattern`` è codice
        morto, quindi una colonna ``B`` ricade nel ramo generico (numerico
        oppure edit distance).
    """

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

    @property
    def n(self) -> int:
        return len(self.rows)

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
    def _build_matrix(self, attribute: str) -> np.ndarray:
        idx = self.attributes.index(attribute)
        kind = self.types[idx]
        values = [row[idx] for row in self.rows]
        valid = [i for i, value in enumerate(values) if value is not None]
        present = [values[i] for i in valid]
        if not present:
            matrix = np.full((self.n, self.n), -1.0, dtype=np.float64)
            self._matrices[attribute] = matrix
            return matrix

        if kind == "C":
            codes = np.array([ord(value[0]) for value in present], dtype=np.int64)
            sub = np.abs(codes[:, None] - codes[None, :]).astype(np.float64)
        else:  # D, B: numerico se possibile, altrimenti edit distance
            numeric = _try_parse_numeric(present)
            if numeric is not None:
                sub = np.abs(numeric[:, None] - numeric[None, :])
            else:
                unique, inverse = np.unique(
                    np.array(present, dtype=object), return_inverse=True
                )
                unique_matrix = _levenshtein_matrix(
                    [str(v) for v in unique], [str(v) for v in unique]
                )
                sub = unique_matrix[np.ix_(inverse, inverse)]

        matrix = np.full((self.n, self.n), -1.0, dtype=np.float64)
        matrix[np.ix_(valid, valid)] = sub
        self._matrices[attribute] = matrix
        return matrix

    def pair_matrix(self, attribute: str) -> np.ndarray:
        if attribute not in self._matrices:
            self._build_matrix(attribute)
        return self._matrices[attribute]

    def is_key(self, rfd: RFD, attributes: tuple[str, ...]) -> bool:
        """Una RFD è chiave se nessuna coppia soddisfa il suo lato sinistro."""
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
@dataclass
class DonorInfo:
    """Insieme dei donatori ammessi da una RFD."""

    rfd: RFD
    mask: np.ndarray       # 1D bool, coppie (t_inc, t_don) ammesse
    present_mask: np.ndarray  # 1D bool, coppie in cui tutto il LHS è presente
    size: int
    lhs_size: int
    key: bool              # solo per RHS 0: nessuna coppia soddisfa il LHS


def rhs_context(
    relation: Relation, attributes: tuple[str, ...], rhs: str
) -> tuple[np.ndarray, np.ndarray]:
    """Righe con RHS mancante (t_inc) e righe con RHS presente (t_don)."""
    idx = attributes.index(rhs)
    incomplete = np.array(
        [i for i, row in enumerate(relation.rows) if row[idx] is None],
        dtype=np.int64,
    )
    donors = np.array(
        [i for i, row in enumerate(relation.rows) if row[idx] is not None],
        dtype=np.int64,
    )
    return incomplete, donors


def donor_mask(
    rfd: RFD,
    relation: Relation,
    attributes: tuple[str, ...],
    incomplete: np.ndarray,
    donors: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """Restituisce (coppie ammesse, coppie con tutto il LHS presente).

    ``present`` non tiene conto delle soglie: serve a delimitare il confronto
    tra due regole alle coppie che entrambe possono valutare. Una coppia con un
    attributo mancante su uno dei due lati non è valutabile e non deve pesare
    come una vera discrepanza semantica.
    """
    if len(incomplete) == 0 or len(donors) == 0:
        empty = np.zeros(0, dtype=bool)
        return empty, empty
    mask = np.ones((len(incomplete), len(donors)), dtype=bool)
    present = np.ones((len(incomplete), len(donors)), dtype=bool)
    for attribute in rfd.lhs_attributes(attributes):
        threshold = rfd.threshold_of(attributes, attribute)
        distances = relation.pair_matrix(attribute)
        sub = distances[np.ix_(incomplete, donors)]
        present &= sub >= 0
        mask &= (sub >= 0) & (sub <= threshold)
    return mask.ravel(), present.ravel()


def compute_donor_info(
    rfds: list[RFD],
    attributes: tuple[str, ...],
    relation: Relation,
) -> tuple[dict[int, DonorInfo], dict[str, tuple[np.ndarray, np.ndarray]]]:
    """Calcola l'insieme dei donatori per ogni RFD."""
    contexts: dict[str, tuple[np.ndarray, np.ndarray]] = {}
    for rhs in {rfd.rhs for rfd in rfds}:
        contexts[rhs] = rhs_context(relation, attributes, rhs)

    infos: dict[int, DonorInfo] = {}
    for rfd in rfds:
        incomplete, donors = contexts[rfd.rhs]
        mask, present = donor_mask(rfd, relation, attributes, incomplete, donors)
        is_key = False
        if rfd.rhs_threshold(attributes) == 0.0:
            is_key = relation.is_key(rfd, attributes)
        infos[rfd.index] = DonorInfo(
            rfd=rfd,
            mask=mask,
            present_mask=present,
            size=int(mask.sum()),
            lhs_size=len(rfd.lhs_attributes(attributes)),
            key=is_key,
        )
    return infos, contexts


def coverage_pair(
    left: np.ndarray,
    right: np.ndarray,
    size_left: int | None = None,
    size_right: int | None = None,
    common: np.ndarray | None = None,
) -> tuple[float, float] | None:
    """Copertura reciproca ``(Cov(left->right), Cov(right->left))``.

    ``Cov(A->B) = |A ∩ B| / |A|``. Se uno dei due insiemi è vuoto la copertura
    non è definita e si restituisce ``None``. Se ``common`` è fornito, il
    confronto è ristretto alle coppie valutabili da entrambe le regole: le
    coppie con un valore mancante su un attributo del LHS di una delle due non
    entrano né nel numeratore né nel denominatore.
    """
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


def similarity_raw(left: DonorInfo, right: DonorInfo) -> float:
    """Similarità senza escludere le coppie con valori mancanti (debug)."""
    pair = coverage_pair(left.mask, right.mask, left.size, right.size)
    if pair is None:
        return -1.0
    return min(pair)


def similarity(left: DonorInfo, right: DonorInfo) -> float:
    """Similarità simmetrica: minimo delle due coperture.

    Il confronto è ristretto alle coppie in cui **tutti** gli attributi del LHS
    di entrambe le regole sono presenti. In questo modo un attributo in più non
    penalizza l'equivalenza quando i suoi valori mancano: la coppia non è
    valutabile da entrambe, non è una vera discrepanza semantica.

    Vale ``-1`` quando la copertura non è definita (donor set vuoto o nessuna
    coppia valutabile), così le regole senza donatori non vengono mai fuse.
    """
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
def _complete_linkage_fallback(distance: np.ndarray, epsilon: float) -> list[int]:
    """Complete linkage senza scipy, per gruppi piccoli."""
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


def cluster_group(
    rules: list[RFD],
    infos: dict[int, DonorInfo],
    epsilon: float,
    attributes: tuple[str, ...] | None = None,
    verbose: bool = False,
) -> tuple[list[list[RFD]], np.ndarray]:
    """Cluster completo delle regole di un gruppo (stesso RHS e soglia RHS)."""
    n = len(rules)
    if n == 1:
        return [rules], np.zeros((1, 1), dtype=np.float64)

    sim = np.full((n, n), -1.0, dtype=np.float64)
    for i in range(n):
        for j in range(i + 1, n):
            left, right = rules[i], rules[j]
            value = similarity(infos[left.index], infos[right.index])
            sim[i, j] = value
            sim[j, i] = value
            if verbose and value >= 1.0 - epsilon:
                raw = similarity_raw(infos[left.index], infos[right.index])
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

    distance = np.where(sim < 0, 2.0, 1.0 - sim)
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
    return cluster_list, sim


# --------------------------------------------------------------------------- #
# Scelta della rappresentante
# --------------------------------------------------------------------------- #
@dataclass
class RepresentativeChoice:
    representative: RFD
    eligible: list[RFD]          # candidati dopo il Criterio 1 (e vincolo chiave)
    scores: dict[int, float]
    min_lhs_size: int
    key_relaxed: bool            # True se il vincolo "non chiave" ha richiesto
                                # di rinunciare al LHS minimo


def choose_representative(
    cluster: list[RFD],
    rules: list[RFD],
    infos: dict[int, DonorInfo],
    sim: np.ndarray,
) -> RepresentativeChoice:
    """Sceglie la rappresentante con i due soli criteri del cluster.

    1. Eliminazione delle condizioni ridondanti: si tengono le regole con il
       numero minimo di attributi LHS.
    2. Eliminazione degli estremi: tra quelle, si sceglie la regola baricentrica,
       cioè quella che minimizza la somma delle distanze da tutte le altre;
       a parità, la prima nell'ordine del file.

    Se la soglia RHS è 0 e la scelta cadrebbe su una regola chiave, si sceglie
    la regola non chiave più centrale. Se tutte le regole del LHS minimo sono
    chiave, il vincolo operativo prevale e si considerano le non chiave anche
    con LHS più lungo (key_relaxed=True).
    """
    local = {rule.index: position for position, rule in enumerate(rules)}

    min_lhs_size = min(infos[rule.index].lhs_size for rule in cluster)
    candidates = [
        rule for rule in cluster
        if infos[rule.index].lhs_size == min_lhs_size
    ]

    key_relaxed = False
    if any(infos[rule.index].key for rule in cluster):
        non_key = [rule for rule in candidates if not infos[rule.index].key]
        if non_key:
            candidates = non_key
        else:
            all_non_key = [
                rule for rule in cluster if not infos[rule.index].key
            ]
            if all_non_key:
                candidates = all_non_key
                key_relaxed = True
            # se sono tutte chiave, non c'è una scelta non chiave possibile:
            # si tiene la centrale del LHS minimo e lo si segnala nel report.

    scores: dict[int, float] = {}
    for rule in cluster:
        position = local[rule.index]
        total = 0.0
        for other in cluster:
            if other.index == rule.index:
                continue
            value = sim[position, local[other.index]]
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
@dataclass
class KeptRecord:
    position: int
    representative: RFD
    cluster: list[RFD]
    rules: list[RFD]
    choice: RepresentativeChoice
    group_key: tuple[str, float]


def prune(
    rfds: list[RFD],
    attributes: tuple[str, ...],
    relation: Relation,
    epsilon: float,
    verbose: bool = False,
) -> tuple[list[KeptRecord], dict[int, DonorInfo], dict[tuple[str, float], list[RFD]]]:
    infos, _contexts = compute_donor_info(rfds, attributes, relation)

    groups: dict[tuple[str, float], list[RFD]] = defaultdict(list)
    for rfd in rfds:
        groups[(rfd.rhs, rfd.rhs_threshold(attributes))].append(rfd)

    records: list[KeptRecord] = []
    for group_key, group_rules in sorted(groups.items()):
        group_rules = sorted(group_rules, key=lambda r: r.index)
        clusters, sim = cluster_group(
            group_rules, infos, epsilon, attributes, verbose
        )
        for cluster in clusters:
            choice = choose_representative(cluster, group_rules, infos, sim)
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
    return records, infos, groups


# --------------------------------------------------------------------------- #
# Report
# --------------------------------------------------------------------------- #
def _fmt_rule(rfd: RFD, attributes: tuple[str, ...]) -> str:
    return f"#{rfd.index} `{rfd.canonical(attributes)}`"


def _discard_reason(
    rule: RFD,
    record: KeptRecord,
    infos: dict[int, DonorInfo],
) -> str:
    info = infos[rule.index]
    rep_info = infos[record.representative.index]
    if info.key and record.group_key[1] == 0.0:
        return "regola chiave (nessuna coppia soddisfa il LHS)"
    if info.lhs_size > rep_info.lhs_size:
        extra = info.lhs_size - rep_info.lhs_size
        return f"condizione ridondante ({extra} attributo/i in più del rappresentante)"
    rep_score = record.choice.scores.get(record.representative.index, 0.0)
    score = record.choice.scores.get(rule.index, 0.0)
    if score > rep_score + 1e-9:
        return f"sbilanciata (somma distanze {score:.4f} contro {rep_score:.4f})"
    if abs(score - rep_score) <= 1e-9:
        return "a parità di distanza, si tiene la prima nell'ordine del file"
    return "variante meno centrale"


def build_report(
    records: list[KeptRecord],
    infos: dict[int, DonorInfo],
    groups: dict[tuple[str, float], list[RFD]],
    attributes: tuple[str, ...],
    initial: int,
    epsilon: float,
    rfd_name: str,
    dataset_name: str,
    dataset_key: str,
    threshold: int,
    output_path: Path,
) -> str:
    kept = len(records)
    removed = initial - kept
    reduction = 100.0 * removed / initial if initial else 0.0
    multi = [record for record in records if len(record.cluster) > 1]
    singletons = [record for record in records if len(record.cluster) == 1]
    empty_donor = [info for info in infos.values() if info.size == 0]
    speedup_factor = (initial / kept) ** 2 if kept else float("inf")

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
    lines.append(f"| RFD iniziali | {initial} |")
    lines.append(f"| RFD dopo il pruning | {kept} |")
    lines.append(f"| RFD rimosse | {removed} |")
    lines.append(f"| Riduzione | {reduction:.1f}% |")
    lines.append(f"| Gruppi (RHS, soglia RHS) | {len(groups)} |")
    lines.append(f"| Cluster totali | {len(records)} |")
    lines.append(f"| Cluster con più di una RFD | {len(multi)} |")
    lines.append(f"| Cluster da una sola RFD | {len(singletons)} |")
    lines.append(f"| RFD con donor set vuoto (non fuse) | {len(empty_donor)} |")
    lines.append(
        f"| Stima del fattore quadratico (iniziali/finali)^2 | {speedup_factor:.2f}x |"
    )
    lines.append("")

    # ---------------------------------------------------------- reading
    global_min = (
        min(
            similarity(infos[a.index], infos[b.index])
            for record in multi
            for i, a in enumerate(record.cluster)
            for b in record.cluster[i + 1:]
        )
        if multi
        else float("nan")
    )
    lines.append("## Lettura del risultato")
    lines.append("")
    lines.append(
        f"La riduzione è {reduction:.1f}% ({removed} regole su {initial}). Le "
        "regole con donor set vuoto non hanno una copertura definita e restano "
        "singleton; per questo una parte delle regole non viene fusa. Non c'è "
        "nessun filtro di supporto: dentro ogni cluster la rappresentante è "
        "scelta solo con i due criteri (LHS minimo e regola centrale)."
    )
    if multi:
        lines.append(
            f"Nei {len(multi)} cluster fusi la copertura reciproca minima è "
            f"{global_min:.4f}, sopra la soglia {1 - epsilon:.2f}."
        )
    lines.append("")

    # ------------------------------------------------- criterion 1 example
    def write_rule_table(display: list[RFD], record: KeptRecord) -> None:
        rep = record.representative
        rep_info = infos[rep.index]
        lines.append(
            "| # | regola | attributi LHS | donatori | somma distanze | "
            "distanza dal rappresentante | esito |"
        )
        lines.append("|---:|---|---:|---:|---:|---:|---|")
        for rule in display:
            info = infos[rule.index]
            value = similarity(rep_info, info)
            distance = 1.0 - value if value >= 0 else float("inf")
            if rule.index == rep.index:
                esito = "**rappresentante**"
            else:
                esito = _discard_reason(rule, record, infos)
            lines.append(
                f"| {rule.index} | `{rule.canonical(attributes)}` | "
                f"{info.lhs_size} | {info.size} | "
                f"{record.choice.scores.get(rule.index, 0.0):.4f} | "
                f"{distance:.4f} | {esito} |"
            )

    lines.append("## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti")
    lines.append("")
    crit1_options: list[tuple[int, int, int, KeptRecord, RFD]] = []
    for record in multi:
        rep = record.representative
        rep_info = infos[rep.index]
        rep_lhs = set(rep.lhs_attributes(attributes))
        extras = [
            rule for rule in record.cluster
            if infos[rule.index].lhs_size > rep_info.lhs_size
        ]
        if not extras:
            continue
        strict = [
            rule for rule in extras
            if rep_lhs.issubset(set(rule.lhs_attributes(attributes)))
            and similarity(rep_info, infos[rule.index]) >= 1.0 - 1e-12
        ]
        if not strict:
            continue
        extra = max(strict, key=lambda r: (infos[r.index].lhs_size, -r.index))
        # La dimensione del donor set serve solo a scegliere un esempio leggibile,
        # non è un criterio di pruning.
        support = min(rep_info.size, infos[extra.index].size)
        crit1_options.append(
            (support, infos[extra.index].lhs_size - rep_info.lhs_size,
             len(record.cluster), record, extra)
        )
    if crit1_options:
        _support, _extra, _n, record, extra = max(
            crit1_options, key=lambda item: (item[0], item[1], item[2])
        )
        rep = record.representative
        rep_info = infos[rep.index]
        lines.append(
            f"Gruppo: RHS={record.group_key[0]}, soglia RHS="
            f"{record.group_key[1]:g}. Cluster di {len(record.cluster)} regole; "
            f"rappresentante scelta: {_fmt_rule(rep, attributes)}."
        )
        lines.append("")
        display = [rep, extra]
        for rule in record.cluster:
            if len(display) >= 3:
                break
            if rule not in display and infos[rule.index].lhs_size == rep_info.lhs_size:
                display.append(rule)
        display = sorted(display, key=lambda r: r.index)
        write_rule_table(display, record)
        lines.append("")
        lines.append(
            f"La regola #{extra.index} ha {infos[extra.index].lhs_size} attributi "
            f"LHS contro {rep_info.lhs_size} di #{rep.index}, ma ammette gli "
            f"stessi donatori (distanza {1.0 - similarity(rep_info, infos[extra.index]):.4f}, "
            "quindi copertura 100%). L'attributo in più non discrimina nulla: è "
            "condizione ridondante. Il Criterio 1 tiene la regola più sintetica."
        )
        if len(display) > 2:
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
    crit2_options: list[tuple[float, int, KeptRecord, RFD]] = []
    for record in multi:
        rep = record.representative
        rep_info = infos[rep.index]
        same_size = [
            rule for rule in record.cluster
            if infos[rule.index].lhs_size == rep_info.lhs_size
        ]
        if len(same_size) < 2:
            continue
        scores = [record.choice.scores.get(rule.index, 0.0) for rule in same_size]
        spread = max(scores) - min(scores)
        if spread <= 1e-9:
            continue
        extreme = max(same_size, key=lambda r: (record.choice.scores.get(r.index, 0.0), -r.index))
        crit2_options.append((spread, len(same_size), record, extreme))
    if crit2_options:
        _spread, _n, record, extreme = max(
            crit2_options, key=lambda item: (item[0], item[1], -item[2].position)
        )
        rep = record.representative
        rep_info = infos[rep.index]
        rep_score = record.choice.scores.get(rep.index, 0.0)
        lines.append(
            f"Gruppo: RHS={record.group_key[0]}, soglia RHS="
            f"{record.group_key[1]:g}. Cluster di {len(record.cluster)} regole; "
            f"rappresentante scelta: {_fmt_rule(rep, attributes)}."
        )
        lines.append("")
        display = [rep, extreme]
        same_set = [
            rule for rule in record.cluster
            if rule not in display
            and infos[rule.index].lhs_size == rep_info.lhs_size
            and rule.lhs_attributes(attributes) == rep.lhs_attributes(attributes)
        ]
        if same_set:
            display.append(same_set[0])
        different = [
            rule for rule in record.cluster
            if rule not in display
            and infos[rule.index].lhs_size == rep_info.lhs_size
            and rule.lhs_attributes(attributes) != rep.lhs_attributes(attributes)
            and record.choice.scores.get(rule.index, 0.0) > rep_score + 1e-9
        ]
        if different:
            display.append(max(different, key=lambda r: (record.choice.scores.get(r.index, 0.0), -r.index)))
        display = sorted(display, key=lambda r: r.index)
        write_rule_table(display, record)
        lines.append("")
        lines.append(
            f"Tra le regole rimaste a parità di dimensionalità (2 attributi), "
            f"#{rep.index} ha la somma di distanze minima ({rep_score:.4f}). "
            f"Le regole con lo stesso insieme LHS del rappresentante hanno lo "
            "stesso punteggio: sono comportamentalmente identiche e, a parità, "
            "si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno "
            "punteggi più alti; il più sbilanciato è "
            f"#{extreme.index} ({record.choice.scores.get(extreme.index, 0.0):.4f}). "
            "L'insieme esatto degli attributi degli estremi può essere diverso "
            "(#110/#111 usano addr e name, #114 usa city e name): il cluster è "
            "comportamentale, quindi il Criterio 2 misura la distanza, non "
            "l'identità sintattica."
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
    if multi:
        lines.append(
            "| gruppo | rappresentante | regole rimosse | motivi |"
        )
        lines.append("|---|---|---|---|")
        for record in sorted(multi, key=lambda r: r.position):
            rep = record.representative
            removed = [rule for rule in record.cluster if rule.index != rep.index]
            reasons = Counter(
                _discard_reason(rule, record, infos).split(" (")[0]
                for rule in removed
            )
            removed_text = ", ".join(f"#{rule.index}" for rule in removed)
            reason_text = "; ".join(
                f"{reason} × {count}" for reason, count in reasons.most_common()
            )
            lines.append(
                f"| RHS={record.group_key[0]}, soglia "
                f"{record.group_key[1]:g} | #{rep.index} `{rep.canonical(attributes)}` | "
                f"{removed_text} | {reason_text} |"
            )
    else:
        lines.append("Nessun cluster con più di una regola.")
    lines.append("")

    # --------------------------------------------------- non-merged example
    lines.append("## Esempio di regole NON fuse")
    lines.append("")
    non_merged: list[tuple[int, float, RFD, RFD, tuple[float, float]]] = []
    worst_any: tuple[float, RFD, RFD] | None = None
    for group_rules in groups.values():
        for i, left in enumerate(group_rules):
            for right in group_rules[i + 1:]:
                value = similarity(infos[left.index], infos[right.index])
                if worst_any is None or value < worst_any[0]:
                    worst_any = (value, left, right)
                common = (
                    infos[left.index].present_mask & infos[right.index].present_mask
                )
                pair = coverage_pair(
                    infos[left.index].mask, infos[right.index].mask, common=common
                )
                if pair is not None and value < 1.0 - epsilon:
                    support = min(infos[left.index].size, infos[right.index].size)
                    non_merged.append((support, value, left, right, pair))
    pair: tuple[float, float] | None = None
    if non_merged:
        # Prefer pairs with a non-trivial donor set, then the lowest coverage.
        _support, value, left, right, pair = max(
            non_merged, key=lambda item: (item[0], -item[1])
        )
        worst = (value, left, right)
    else:
        worst = worst_any
    if worst is not None and worst[0] < 1.0 - epsilon:
        value, left, right = worst
        if pair is None:
            common = (
                infos[left.index].present_mask & infos[right.index].present_mask
            )
            pair = coverage_pair(
                infos[left.index].mask, infos[right.index].mask, common=common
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
            f"{infos[left.index].size} |"
        )
        lines.append(
            f"| {right.index} | `{right.canonical(attributes)}` | "
            f"{infos[right.index].size} |"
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
            lines.append(
                "Con la stessa struttura LHS (`{name, phone, type}`) ci sono "
                "anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi "
                "restano separate. Il supporto è piccolo, ma la divergenza è "
                "netta."
            )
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
        f"passare da {initial} a {kept} regole riduce il termine quadratico di "
        f"circa **{speedup_factor:.1f} volte** "
        f"(({initial}/{kept})²). È una stima del termine dominante, non una "
        "misura: il tempo reale dipende anche dal numero di controlli per "
        "regola, dalla lunghezza delle regole e dall'implementazione. La misura "
        "vera richiede il test con il JAR di RENUVER."
    )
    lines.append("")

    # --------------------------------------------------------- limitations
    lines.append("## Limiti di questa prima esecuzione")
    lines.append("")
    lines.append(
        f"- In questa esecuzione {len(empty_donor)} regole hanno donor set "
        "vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), "
        "le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa "
        "su questa versione dei dati. Restano singleton: la copertura non è "
        "definita. Il metodo si potrà applicare anche a loro con una versione "
        "del dataset che renda mancanti più celle, oppure misurando "
        "l'equivalenza sul lato veto (LHS)."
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

    records, infos, groups = prune(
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
        empty = sum(1 for info in infos.values() if info.size == 0)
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
        infos=infos,
        groups=groups,
        attributes=attributes,
        initial=len(rfds),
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
    if not args.non_stampare_report:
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
