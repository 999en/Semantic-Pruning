#!/usr/bin/env python3
"""
valutazione_benchmark_renuver.py

Esegue RENUVER due volte per ogni soglia del dataset scelto:

- con l'insieme RFD originale (Σ), cioè il file completo scoperto da RENUVER;
- con l'insieme RFD potato (Σ'), prodotto da potatura_semantica_rfd.py.

Poi confronta i valori imputati con il ground truth delle celle mancanti
(la cartella TupleIniziali) e calcola Precision, Recall, F1, Speedup e
Pruning Ratio. Il report viene scritto nella cartella della soglia, accanto
al file delle RFD potate.

Uso:
    .venv/bin/python valutazione_benchmark_renuver.py
    .venv/bin/python valutazione_benchmark_renuver.py --soglie 3,6
    .venv/bin/python valutazione_benchmark_renuver.py --soglia 6

Il benchmark non modifica RENUVER: ogni esecuzione avviene in una copia
temporanea di Dataset, TupleIniziali, RFD e del JAR. La copia viene rimossa
al termine, salvo errori o richiesta esplicita di conservarla.
"""

from __future__ import annotations

import argparse
import csv
import re
import shutil
import subprocess
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RENUVER_DIR = BASE_DIR / "RENUVER"
JAR_PREDEFINITO = RENUVER_DIR / "RENUVER_EDBT.jar"
CARTELLA_OUTPUT = BASE_DIR / "output"

CONFIGURAZIONI_DATASET = {
    "restaurant": {
        "file_dataset": "restaurant_104_1.csv",
        "tipi": "D,D,D,D,D,D",
        "rfd_pattern": "output_false_{thr}_restaurant.csv",
    },
    "bridges": {
        "file_dataset": "bridges_14_1.csv",
        "tipi": "D,C,D,D,D,D,D,B,B,D,D,D,D",
        "rfd_pattern": "output_false_{thr}_bridges.csv",
    },
    "glass": {
        "file_dataset": "glass_43_4.csv",
        "tipi": "D,D,D,D,D,D,D,D,D,D,D",
        "rfd_pattern": "output_false_{thr}_glass.csv",
        # Il dataset originale di RENUVER ha header A..K, mentre le RFD
        # glass usano ID..Type. Le copie in dati_glass hanno l'header
        # allineato alle RFD e sono quelle usate dal benchmark.
        "cartella_dataset": "dati_glass/Dataset",
        "cartella_tuple_iniziali": "dati_glass/TupleIniziali",
    },
}
SOGLIE_PREDEFINITE = (3, 6, 9, 12, 15)


@dataclass
class Metriche:
    """Risultati di una singola configurazione (Σ oppure Σ')."""

    regole: int
    tempo: float
    celle_mancanti: int
    imputate: int
    corrette: int
    precision: float
    recall: float
    f1: float


@dataclass
class ConfrontoSoglia:
    """Confronto completo per una soglia."""

    soglia: int
    originale: Metriche
    potata: Metriche
    speedup_riportato: float | None = None

    @property
    def riduzione(self) -> float:
        if self.originale.regole == 0:
            return 0.0
        return 100.0 * (
            self.originale.regole - self.potata.regole
        ) / self.originale.regole

    @property
    def speedup(self) -> float:
        if self.speedup_riportato is not None:
            return self.speedup_riportato
        if self.originale.tempo <= 0:
            return 0.0
        return 100.0 * (
            self.originale.tempo - self.potata.tempo
        ) / self.originale.tempo


def conta_regole(path: Path) -> int:
    """Conta le RFD di un file, escludendo l'header."""
    righe = [line for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    return max(0, len(righe) - 1)


def leggi_ground_truth(path: Path) -> dict[tuple[str, str], str]:
    """Legge TupleIniziali: ogni riga è ``indice;attributo;valore_originale``."""
    ground: dict[tuple[str, str], str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        parti = line.split(";", 2)
        if len(parti) != 3:
            continue
        indice, attributo, valore = parti
        ground[(indice.strip(), attributo.strip())] = valore.strip()
    return ground


def calcola_metriche(regole: int, tempo: float, ground: dict[tuple[str, str], str],
                     populated: Path) -> Metriche:
    """Confronta il file Populated con il ground truth delle celle mancanti.

    Una cella è considerata imputata se il valore in ``Populated`` non è
    vuoto e non è ``?``. È corretta se coincide esattamente con il valore
    originale. Il denominatore della Recall è il numero di celle mancanti
    iniettate, non il numero di celle che il JAR ha effettivamente provato
    a imputare.
    """
    with populated.open(newline="", encoding="utf-8") as handle:
        reader = csv.reader(handle, delimiter=";")
        next(reader, None)
        righe = [row for row in reader if len(row) >= 4]

    imputate = 0
    corrette = 0
    for row in righe:
        chiave = (row[0].strip(), row[1].strip())
        atteso = ground.get(chiave, row[2].strip())
        valore = row[-1].strip()
        if valore and valore != "?":
            imputate += 1
            if valore == atteso:
                corrette += 1

    mancanti = len(ground)
    precision = corrette / imputate if imputate else 0.0
    recall = corrette / mancanti if mancanti else 0.0
    f1 = (
        2.0 * precision * recall / (precision + recall)
        if precision + recall
        else 0.0
    )
    return Metriche(
        regole=regole,
        tempo=tempo,
        celle_mancanti=mancanti,
        imputate=imputate,
        corrette=corrette,
        precision=precision,
        recall=recall,
        f1=f1,
    )


def esegui_jar(
    *,
    jar: Path,
    dataset_path: Path,
    tuple_path: Path,
    rfd_path: Path,
    soglia: int,
    tipi: str,
    cartella_lavoro: Path | None,
    mantieni_laboratorio: bool,
) -> tuple[Path, float, Path]:
    """Esegue il JAR in una copia temporanea e restituisce (Populated, tempo, laboratorio)."""
    laboratorio = Path(
        tempfile.mkdtemp(
            prefix=f"renuver_{dataset_path.stem}_{soglia}_",
            dir=str(cartella_lavoro) if cartella_lavoro else None,
        )
    )
    for nome in ("Dataset", "TupleIniziali", "RFD", "Populated", "Results", "Logs"):
        (laboratorio / nome).mkdir(parents=True, exist_ok=True)

    shutil.copy2(jar, laboratorio / "RENUVER_EDBT.jar")
    shutil.copy2(dataset_path, laboratorio / "Dataset" / dataset_path.name)
    shutil.copy2(tuple_path, laboratorio / "TupleIniziali" / tuple_path.name)
    shutil.copy2(rfd_path, laboratorio / "RFD" / rfd_path.name)

    comando = [
        "java",
        "-jar",
        "RENUVER_EDBT.jar",
        tipi,
        dataset_path.name,
        ";",
        rfd_path.name,
        str(soglia),
        "0",
    ]
    inizio = time.perf_counter()
    processo = subprocess.run(
        comando,
        cwd=laboratorio,
        capture_output=True,
        text=True,
        timeout=7200,
    )
    tempo = time.perf_counter() - inizio
    if processo.returncode != 0:
        print(processo.stdout[-2000:])
        print(processo.stderr[-2000:])
        print(f"Laboratorio conservato per il debug: {laboratorio}")
        raise RuntimeError(
            f"RENUVER è terminato con codice {processo.returncode} "
            f"per la soglia {soglia}."
        )

    file_populated = sorted((laboratorio / "Populated").glob("*.csv"))
    if not file_populated:
        print(f"Laboratorio conservato per il debug: {laboratorio}")
        raise RuntimeError(
            f"Nessun file Populated prodotto per la soglia {soglia}."
        )
    if len(file_populated) > 1:
        raise RuntimeError(
            f"Più file Populated prodotti per la soglia {soglia}: "
            f"{[p.name for p in file_populated]}"
        )

    return file_populated[0], tempo, laboratorio


def scrivi_report_soglia(
    confronto: ConfrontoSoglia,
    percorso: Path,
    dataset: str,
    dataset_file: str,
    tuple_file: str,
    tipi: str,
    rfd_originale: Path,
    rfd_potata: Path,
) -> None:
    """Scrive il report markdown di una soglia."""
    o = confronto.originale
    p = confronto.potata
    delta_tempo = 100.0 * (p.tempo - o.tempo) / o.tempo if o.tempo else 0.0
    delta_regole = p.regole - o.regole

    righe: list[str] = []
    righe.append(
        f"# Benchmark RENUVER — {dataset}, soglia X={confronto.soglia}"
    )
    righe.append("")
    righe.append(
        "Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') "
        "sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono "
        f"quelle elencate in `TupleIniziali/{tuple_file}`; il valore "
        "imputato è confrontato in modo esatto con il valore originale. "
        "Una cella con `?` nel file `Populated` non è considerata imputata."
    )
    righe.append("")
    righe.append("## Impostazione")
    righe.append("")
    righe.append(f"- Dataset: `{dataset_file}`")
    righe.append(f"- Soglia di scoperta: {confronto.soglia}")
    righe.append(f"- Tipi degli attributi: `{tipi}`")
    righe.append(f"- RFD originali: `{rfd_originale.name}`")
    righe.append(f"- RFD potate: `{rfd_potata.name}`")
    righe.append("- Esecuzione: una per Σ e una per Σ', in una copia temporanea")
    righe.append("")
    righe.append("## Confronto")
    righe.append("")
    righe.append("| Metrica | Σ (originale) | Σ' (potato) | Δ |")
    righe.append("|---|---:|---:|---:|")
    righe.append(
        f"| N. regole | {o.regole} | {p.regole} | "
        f"{delta_regole:+d} ({confronto.riduzione:.1f}%) |"
    )
    righe.append(
        f"| Precision | {o.precision:.4f} | {p.precision:.4f} | "
        f"{p.precision - o.precision:+.4f} |"
    )
    righe.append(
        f"| Recall | {o.recall:.4f} | {p.recall:.4f} | "
        f"{p.recall - o.recall:+.4f} |"
    )
    righe.append(
        f"| F1-Score | {o.f1:.4f} | {p.f1:.4f} | "
        f"{p.f1 - o.f1:+.4f} |"
    )
    righe.append(
        f"| Tempo (s) | {o.tempo:.2f} | {p.tempo:.2f} | "
        f"{delta_tempo:+.1f}% |"
    )
    righe.append(f"| Speedup | — | {confronto.speedup:+.1f}% | — |")
    righe.append(f"| Pruning Ratio | — | {confronto.riduzione:.1f}% | — |")
    righe.append("")
    righe.append("## Dettaglio delle celle")
    righe.append("")
    righe.append("| Dettaglio | Σ | Σ' |")
    righe.append("|---|---:|---:|")
    righe.append(f"| Celle mancanti | {o.celle_mancanti} | {p.celle_mancanti} |")
    righe.append(f"| Celle imputate | {o.imputate} | {p.imputate} |")
    righe.append(f"| Celle corrette | {o.corrette} | {p.corrette} |")
    righe.append("")
    righe.append("## Lettura del risultato")
    righe.append("")
    righe.append(
        f"A soglia {confronto.soglia} il pruning elimina {delta_regole * -1} "
        f"regole su {o.regole} ({confronto.riduzione:.1f}%). "
        f"La Precision passa da {o.precision:.4f} a {p.precision:.4f}, "
        f"la Recall da {o.recall:.4f} a {p.recall:.4f}, "
        f"l'F1 da {o.f1:.4f} a {p.f1:.4f}. "
        f"Il tempo passa da {o.tempo:.2f} s a {p.tempo:.2f} s "
        f"(Speedup {confronto.speedup:+.1f}%)."
    )
    righe.append("")
    if p.imputate == o.imputate and p.corrette == o.corrette:
        righe.append(
            "Le due esecuzioni hanno imputato lo stesso numero di celle e "
            "hanno ottenuto lo stesso numero di valori corretti."
        )
    else:
        righe.append(
            "Le due esecuzioni differiscono nel numero di celle imputate "
            "e/o nel numero di valori corretti: la differenza è riportata "
            "nella tabella qui sopra."
        )
    righe.append("")
    righe.append("## Nota sul tempo")
    righe.append("")
    righe.append(
        "Il tempo è il tempo di parete dell'intero processo Java, misurato "
        "in una copia temporanea del laboratorio. Ogni esecuzione parte da "
        "un processo Java nuovo; non è una misura di microbenchmark."
    )
    righe.append("")
    percorso.write_text("\n".join(righe), encoding="utf-8")


def _valori_riga(righe: list[str], etichetta: str) -> list[str] | None:
    """Estrae le colonne di una riga di tabella del report."""
    prefisso = f"| {etichetta} |"
    for riga in righe:
        if riga.startswith(prefisso):
            return [parte.strip() for parte in riga.strip().strip("|").split("|")]
    return None


def carica_confronti_da_report(cartella_dataset: Path, dataset: str) -> list[ConfrontoSoglia]:
    """Ricostruisce i confronti leggendo i report di soglia già presenti.

    Serve a non perdere le soglie precedenti quando il benchmark viene
    rilanciato su una sola soglia: il riepilogo complessivo viene ricostruito
    da tutti i report disponibili.
    """
    confronti: list[ConfrontoSoglia] = []
    for soglia in SOGLIE_PREDEFINITE:
        percorso = (
            cartella_dataset
            / f"soglia_{soglia}"
            / f"resoconto_benchmark_{dataset}_soglia_{soglia}.md"
        )
        if not percorso.exists():
            continue
        righe = percorso.read_text(encoding="utf-8").splitlines()
        regole = _valori_riga(righe, "N. regole")
        precision = _valori_riga(righe, "Precision")
        recall = _valori_riga(righe, "Recall")
        f1 = _valori_riga(righe, "F1-Score")
        tempo = _valori_riga(righe, "Tempo (s)")
        speedup = _valori_riga(righe, "Speedup")
        mancanti = _valori_riga(righe, "Celle mancanti")
        imputate = _valori_riga(righe, "Celle imputate")
        corrette = _valori_riga(righe, "Celle corrette")
        if not all((regole, precision, recall, f1, tempo, mancanti, imputate, corrette)):
            continue
        speedup_riportato = None
        if speedup and len(speedup) > 2:
            try:
                speedup_riportato = float(
                    speedup[2].strip().rstrip("%").replace("+", "")
                )
            except ValueError:
                speedup_riportato = None
        try:
            originale = Metriche(
                regole=int(regole[1]),
                tempo=float(tempo[1]),
                celle_mancanti=int(mancanti[1]),
                imputate=int(imputate[1]),
                corrette=int(corrette[1]),
                precision=float(precision[1]),
                recall=float(recall[1]),
                f1=float(f1[1]),
            )
            potata = Metriche(
                regole=int(regole[2]),
                tempo=float(tempo[2]),
                celle_mancanti=int(mancanti[2]),
                imputate=int(imputate[2]),
                corrette=int(corrette[2]),
                precision=float(precision[2]),
                recall=float(recall[2]),
                f1=float(f1[2]),
            )
        except (ValueError, IndexError):
            continue
        confronti.append(
            ConfrontoSoglia(
                soglia, originale, potata,
                speedup_riportato=speedup_riportato,
            )
        )
    confronti.sort(key=lambda c: c.soglia)
    return confronti


def scrivi_report_complessivo(
    confronti: list[ConfrontoSoglia], percorso: Path, dataset: str
) -> None:
    """Scrive un riepilogo di tutte le soglie."""
    righe: list[str] = []
    righe.append(f"# Benchmark RENUVER — {dataset}, tutte le soglie")
    righe.append("")
    righe.append(
        "Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). "
        "I report completi sono nelle cartelle `soglia_<n>/`."
    )
    righe.append("")
    righe.append(
        "| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | "
        "Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | "
        "Tempo Σ (s) | Tempo Σ' (s) | Speedup |"
    )
    righe.append(
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
    )
    for c in confronti:
        o, p = c.originale, c.potata
        righe.append(
            f"| {c.soglia} | {o.regole} | {p.regole} | {c.riduzione:.1f}% | "
            f"{o.precision:.4f} | {p.precision:.4f} | "
            f"{o.recall:.4f} | {p.recall:.4f} | "
            f"{o.f1:.4f} | {p.f1:.4f} | "
            f"{o.tempo:.2f} | {p.tempo:.2f} | {c.speedup:+.1f}% |"
        )
    righe.append("")
    righe.append("## Lettura complessiva")
    righe.append("")
    righe.append(
        "Il pruning riduce il numero di RFD a tutte le soglie considerate. "
        "Le metriche di imputazione e i tempi delle singole soglie sono "
        "riportati nella tabella; le differenze non vanno lette come una "
        "relazione causale unica, perché ogni soglia ha un insieme di regole "
        "diverso e il JAR usa un processo Java nuovo per ogni esecuzione."
    )
    righe.append("")
    percorso.write_text("\n".join(righe), encoding="utf-8")


def scrivi_aggregato_famiglia(famiglia: str, cartella_output: Path) -> Path:
    """Scrive il resoconto aggregato di una famiglia.

    Considera i dataset della famiglia che hanno tutti e cinque i report di
    soglia. Le medie sono calcolate su tutte le coppie dataset × soglia
    completate; il totale dei dataset è quello dei file in RENUVER/Dataset.
    """
    cartella_famiglia = cartella_output / famiglia
    cartella_famiglia.mkdir(parents=True, exist_ok=True)
    totale_dataset = len(
        list((RENUVER_DIR / "Dataset").glob(f"{famiglia}_*.csv"))
    )
    completati: list[tuple[str, list[ConfrontoSoglia]]] = []
    if cartella_famiglia.exists():
        for directory in sorted(cartella_famiglia.iterdir()):
            if not directory.is_dir():
                continue
            confronti = carica_confronti_da_report(directory, directory.name)
            if len(confronti) == len(SOGLIE_PREDEFINITE):
                completati.append((directory.name, confronti))

    tutti = [c for _nome, confronti in completati for c in confronti]
    righe: list[str] = []
    righe.append(f"# Resoconto aggregato famiglia {famiglia}")
    righe.append("")
    righe.append(
        f"Dataset completati: **{len(completati)}/{totale_dataset}**. "
        f"Medie calcolate su {len(tutti)} risultati dataset × soglia."
    )
    righe.append("")
    righe.append("## Medie complessive")
    righe.append("")
    if tutti:
        def media(valori: list[float]) -> float:
            return sum(valori) / len(valori)

        righe.append("| Metrica | Σ | Σ' |")
        righe.append("|---|---:|---:|")
        righe.append(
            f"| Precision media | "
            f"{media([c.originale.precision for c in tutti]):.4f} | "
            f"{media([c.potata.precision for c in tutti]):.4f} |"
        )
        righe.append(
            f"| Recall media | "
            f"{media([c.originale.recall for c in tutti]):.4f} | "
            f"{media([c.potata.recall for c in tutti]):.4f} |"
        )
        righe.append(
            f"| F1 medio | "
            f"{media([c.originale.f1 for c in tutti]):.4f} | "
            f"{media([c.potata.f1 for c in tutti]):.4f} |"
        )
        righe.append(
            f"| Speedup medio | — | "
            f"{media([c.speedup for c in tutti]):+.1f}% |"
        )
        righe.append(
            f"| Pruning Ratio medio | — | "
            f"{media([c.riduzione for c in tutti]):.1f}% |"
        )
        righe.append("")
        righe.append("## Medie per soglia")
        righe.append("")
        righe.append(
            "| Soglia | Dataset | Precision Σ | Precision Σ' | "
            "Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Speedup |"
        )
        righe.append("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
        for soglia in SOGLIE_PREDEFINITE:
            cs = [c for c in tutti if c.soglia == soglia]
            if not cs:
                continue
            righe.append(
                f"| {soglia} | {len(cs)} | "
                f"{media([c.originale.precision for c in cs]):.4f} | "
                f"{media([c.potata.precision for c in cs]):.4f} | "
                f"{media([c.originale.recall for c in cs]):.4f} | "
                f"{media([c.potata.recall for c in cs]):.4f} | "
                f"{media([c.originale.f1 for c in cs]):.4f} | "
                f"{media([c.potata.f1 for c in cs]):.4f} | "
                f"{media([c.speedup for c in cs]):+.1f}% |"
            )
    else:
        righe.append(
            "Nessun dataset completato: non ci sono ancora risultati da "
            "aggregare per questa famiglia."
        )
    righe.append("")
    righe.append("## Nota")
    righe.append("")
    righe.append(
        "Un dataset è considerato completato quando esistono tutti e cinque "
        "i report di benchmark delle soglie 3, 6, 9, 12 e 15. Le medie "
        "complessive pesano allo stesso modo ogni coppia dataset × soglia."
    )
    righe.append("")
    percorso = (
        cartella_famiglia
        / f"resoconto_aggregato_famiglia_{famiglia}.md"
    )
    percorso.write_text("\n".join(righe), encoding="utf-8")
    return percorso


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Benchmark RENUVER: insieme RFD originale contro insieme potato.",
    )
    parser.add_argument(
        "--dataset",
        choices=sorted(CONFIGURAZIONI_DATASET),
        default="restaurant",
        help="dataset da valutare",
    )
    parser.add_argument(
        "--soglie",
        default=",".join(str(s) for s in SOGLIE_PREDEFINITE),
        help="soglie separate da virgola (default: 3,6,9,12,15)",
    )
    parser.add_argument(
        "--soglia",
        type=int,
        default=None,
        help="esegue una sola soglia (alternativa a --soglie)",
    )
    parser.add_argument("--jar", type=Path, default=JAR_PREDEFINITO)
    parser.add_argument("--dataset-file", type=Path, default=None)
    parser.add_argument("--tuple-file", type=Path, default=None)
    parser.add_argument("--tipi", default=None)
    parser.add_argument("--cartella-rfd", type=Path, default=RENUVER_DIR / "RFD")
    parser.add_argument("--pattern-rfd", default=None)
    parser.add_argument("--cartella-output", type=Path, default=CARTELLA_OUTPUT)
    parser.add_argument(
        "--cartella-lavoro",
        type=Path,
        default=None,
        help="cartella dove creare i laboratori temporanei",
    )
    parser.add_argument(
        "--mantieni-laboratorio",
        action="store_true",
        help="non cancella le copie temporanee (utile per il debug)",
    )
    parser.add_argument(
        "--solo-riepilogo",
        action="store_true",
        help="ricostruisce il report complessivo dai report di soglia già presenti",
    )
    args = parser.parse_args(argv)

    cartella_output_arg = args.cartella_output
    if not cartella_output_arg.is_absolute():
        cartella_output_arg = BASE_DIR / cartella_output_arg
    if args.solo_riepilogo:
        config_solo = CONFIGURAZIONI_DATASET[args.dataset]
        cartella_solo = (
            BASE_DIR / config_solo["cartella_dataset"]
            if config_solo.get("cartella_dataset")
            else RENUVER_DIR / "Dataset"
        )
        dataset_solo = args.dataset_file or (
            cartella_solo / config_solo["file_dataset"]
        )
        if not dataset_solo.is_absolute():
            dataset_solo = BASE_DIR / dataset_solo
        dataset_stem = dataset_solo.stem
        cartella_dataset_solo = (
            cartella_output_arg / args.dataset / dataset_stem
        )
        confronti_esistenti = carica_confronti_da_report(
            cartella_dataset_solo, dataset_stem
        )
        if not confronti_esistenti:
            parser.error(
                f"nessun report di soglia trovato in "
                f"{cartella_dataset_solo}"
            )
        percorso_complessivo = (
            cartella_dataset_solo
            / f"resoconto_benchmark_complessivo_{dataset_stem}.md"
        )
        scrivi_report_complessivo(
            confronti_esistenti, percorso_complessivo, dataset_stem
        )
        percorso_aggregato = scrivi_aggregato_famiglia(
            args.dataset, cartella_output_arg
        )
        print(f"Report complessivo ricostruito: {percorso_complessivo}")
        print(f"Report aggregato famiglia: {percorso_aggregato}")
        return 0

    if not args.jar.exists():
        parser.error(f"JAR non trovato: {args.jar}")
    if shutil.which("java") is None:
        parser.error("java non è nel PATH")

    if args.soglia is not None:
        soglie = [args.soglia]
    else:
        try:
            soglie = [int(x.strip()) for x in args.soglie.split(",") if x.strip()]
        except ValueError as exc:
            parser.error(f"soglie non valide: {exc}")
    if not soglie:
        parser.error("nessuna soglia indicata")

    config = CONFIGURAZIONI_DATASET[args.dataset]
    dataset_file = config["file_dataset"]
    cartella_dataset = (
        BASE_DIR / config["cartella_dataset"]
        if config.get("cartella_dataset")
        else RENUVER_DIR / "Dataset"
    )
    cartella_tuple = (
        BASE_DIR / config["cartella_tuple_iniziali"]
        if config.get("cartella_tuple_iniziali")
        else RENUVER_DIR / "TupleIniziali"
    )
    dataset_path = args.dataset_file or (cartella_dataset / dataset_file)
    tuple_path = args.tuple_file or (cartella_tuple / dataset_file)
    if not dataset_path.is_absolute():
        dataset_path = BASE_DIR / dataset_path
    if not tuple_path.is_absolute():
        tuple_path = BASE_DIR / tuple_path
    dataset_stem = dataset_path.stem
    tipi = args.tipi or config["tipi"]
    pattern = args.pattern_rfd or config["rfd_pattern"]
    cartella_rfd = args.cartella_rfd
    if not cartella_rfd.is_absolute():
        cartella_rfd = BASE_DIR / cartella_rfd
    cartella_output = args.cartella_output
    if not cartella_output.is_absolute():
        cartella_output = BASE_DIR / cartella_output

    if not dataset_path.exists():
        parser.error(f"dataset non trovato: {dataset_path}")
    if not tuple_path.exists():
        parser.error(f"ground truth non trovato: {tuple_path}")

    ground = leggi_ground_truth(tuple_path)
    if not ground:
        parser.error(f"ground truth vuoto: {tuple_path}")

    confronti: list[ConfrontoSoglia] = []
    for soglia in soglie:
        rfd_originale = cartella_rfd / pattern.format(thr=soglia)
        cartella_dataset_output = (
            cartella_output / args.dataset / dataset_stem
        )
        cartella_soglia = cartella_dataset_output / f"soglia_{soglia}"
        rfd_potata = cartella_soglia / (
            f"rfd_potate_{dataset_stem}_soglia_{soglia}.csv"
        )
        if not rfd_originale.exists():
            raise FileNotFoundError(rfd_originale)
        if not rfd_potata.exists():
            raise FileNotFoundError(
                f"{rfd_potata} non trovato: esegui prima "
                f"potatura_semantica_rfd.py --threshold {soglia}"
            )
        cartella_soglia.mkdir(parents=True, exist_ok=True)

        print(f"\n=== Soglia {soglia} — Σ originale ===", flush=True)
        pop_orig, tempo_orig, lab_orig = esegui_jar(
            jar=args.jar,
            dataset_path=dataset_path,
            tuple_path=tuple_path,
            rfd_path=rfd_originale,
            soglia=soglia,
            tipi=tipi,
            cartella_lavoro=args.cartella_lavoro,
            mantieni_laboratorio=args.mantieni_laboratorio,
        )
        met_orig = calcola_metriche(
            conta_regole(rfd_originale), tempo_orig, ground, pop_orig
        )
        if not args.mantieni_laboratorio:
            shutil.rmtree(lab_orig, ignore_errors=True)

        print(f"=== Soglia {soglia} — Σ' potato ===", flush=True)
        pop_pot, tempo_pot, lab_pot = esegui_jar(
            jar=args.jar,
            dataset_path=dataset_path,
            tuple_path=tuple_path,
            rfd_path=rfd_potata,
            soglia=soglia,
            tipi=tipi,
            cartella_lavoro=args.cartella_lavoro,
            mantieni_laboratorio=args.mantieni_laboratorio,
        )
        met_pot = calcola_metriche(
            conta_regole(rfd_potata), tempo_pot, ground, pop_pot
        )
        if not args.mantieni_laboratorio:
            shutil.rmtree(lab_pot, ignore_errors=True)

        confronto = ConfrontoSoglia(soglia, met_orig, met_pot)
        confronti.append(confronto)
        report_path = (
            cartella_soglia
            / f"resoconto_benchmark_{dataset_stem}_soglia_{soglia}.md"
        )
        scrivi_report_soglia(
            confronto,
            report_path,
            dataset_stem,
            dataset_path.name,
            tuple_path.name,
            tipi,
            rfd_originale,
            rfd_potata,
        )
        print(
            f"Soglia {soglia}: regole {met_orig.regole}->{met_pot.regole}; "
            f"precision {met_orig.precision:.4f}->{met_pot.precision:.4f}; "
            f"recall {met_orig.recall:.4f}->{met_pot.recall:.4f}; "
            f"F1 {met_orig.f1:.4f}->{met_pot.f1:.4f}; "
            f"tempo {met_orig.tempo:.2f}s->{met_pot.tempo:.2f}s "
            f"(speedup {confronto.speedup:+.1f}%).",
            flush=True,
        )
        print(f"Report: {report_path}", flush=True)

    if confronti:
        cartella_dataset_output = (
            cartella_output / args.dataset / dataset_stem
        )
        tutti = carica_confronti_da_report(
            cartella_dataset_output, dataset_stem
        )
        if not tutti:
            tutti = confronti
        percorso_complessivo = (
            cartella_dataset_output
            / f"resoconto_benchmark_complessivo_{dataset_stem}.md"
        )
        scrivi_report_complessivo(tutti, percorso_complessivo, dataset_stem)
        percorso_aggregato = scrivi_aggregato_famiglia(
            args.dataset, cartella_output
        )
        print(f"\nReport complessivo: {percorso_complessivo}")
        print(f"Report aggregato famiglia: {percorso_aggregato}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except SystemExit:
        raise
    except KeyboardInterrupt:
        print("\nBenchmark interrotto dall'utente.")
        raise SystemExit(0)
    except Exception as exc:
        print(f"Errore durante il benchmark: {exc}")
        raise SystemExit(1)
