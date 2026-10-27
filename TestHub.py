#!/usr/bin/env python3
"""
TestHub.py

Gestore interattivo dei test di potatura semantica e benchmark RENUVER.

Scansiona tutti i dataset presenti in RENUVER/Dataset, li raggruppa per
famiglia (restaurant, bridges, glass) e mostra lo stato dei test. Permette di
eseguire un singolo dataset, un batch di dataset mancanti oppure il dataset
predefinito della famiglia, scegliendo una soglia o tutte le soglie.

Uso:
    .venv/bin/python TestHub.py

Output:
    output/<famiglia>/<dataset_stem>/soglia_<n>/...
    output/<famiglia>/<dataset_stem>/resoconto_benchmark_complessivo_<dataset_stem>.md
    output/<famiglia>/resoconto_aggregato_famiglia_<famiglia>.md
"""

from __future__ import annotations

import importlib.util
import os
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

from valutazione_benchmark_renuver import (
    BASE_DIR,
    CARTELLA_OUTPUT,
    CONFIGURAZIONI_DATASET,
    RENUVER_DIR,
    SOGLIE_PREDEFINITE,
    scrivi_aggregato_famiglia,
)

FAMIGLIE = ("restaurant", "bridges", "glass")
PREDEFINITI = {
    "restaurant": "restaurant_104_1",
    "bridges": "bridges_14_1",
    "glass": "glass_43_4",
}
EPSILON_PREDEFINITO = 0.20

USA_COLORE = sys.stdout.isatty() and not os.environ.get("NO_COLOR")
VERDE = "\033[92m"
GIALLO = "\033[93m"
ROSSO = "\033[91m"
GRIGIO = "\033[90m"
GRASSETTO = "\033[1m"
RESET = "\033[0m"


def colora(testo: str, codice: str) -> str:
    return f"{codice}{testo}{RESET}" if USA_COLORE else testo


def verde(testo: str) -> str:
    return colora(testo, VERDE)


def giallo(testo: str) -> str:
    return colora(testo, GIALLO)


def rosso(testo: str) -> str:
    return colora(testo, ROSSO)


def grigio(testo: str) -> str:
    return colora(testo, GRIGIO)


def grassetto(testo: str) -> str:
    return colora(testo, GRASSETTO)


def percorso_relativo(percorso: Path) -> str:
    try:
        return str(percorso.resolve().relative_to(BASE_DIR))
    except ValueError:
        return str(percorso)


def percorso_input(percorso: Path) -> Path:
    percorso = percorso.expanduser()
    return percorso if percorso.is_absolute() else BASE_DIR / percorso


def conta_regole(percorso: Path) -> int:
    if not percorso.exists():
        return 0
    righe = [
        line
        for line in percorso.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    return max(0, len(righe) - 1)


def chiave_naturale(percorso: Path):
    return [
        int(parte) if parte.isdigit() else parte.lower()
        for parte in re.split(r"(\d+)", percorso.stem)
    ]


def cartelle_famiglia(famiglia: str) -> tuple[Path, Path, Path, str, str]:
    """Restituisce cartella dataset, tuple, RFD, pattern e tipi della famiglia."""
    config = CONFIGURAZIONI_DATASET[famiglia]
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
    return (
        cartella_dataset,
        cartella_tuple,
        RENUVER_DIR / "RFD",
        config["rfd_pattern"],
        config["tipi"],
    )


def stato_soglia(
    famiglia: str, dataset_stem: str, soglia: int, cartella_output: Path
) -> str:
    cartella = (
        cartella_output / famiglia / dataset_stem / f"soglia_{soglia}"
    )
    rfd_potate = (
        cartella / f"rfd_potate_{dataset_stem}_soglia_{soglia}.csv"
    )
    benchmark = (
        cartella / f"resoconto_benchmark_{dataset_stem}_soglia_{soglia}.md"
    )
    if rfd_potate.exists() and benchmark.exists():
        return "completata"
    if rfd_potate.exists():
        return "solo_pruning"
    return "da_eseguire"


@dataclass
class DatasetInfo:
    famiglia: str
    stem: str
    file_name: str
    dataset_path: Path
    tuple_path: Path
    valido: bool = True
    motivo_non_valido: str = ""
    stati: dict[int, str] = field(default_factory=dict)

    @property
    def completate(self) -> int:
        return sum(1 for stato in self.stati.values() if stato == "completata")

    @property
    def completo(self) -> bool:
        return self.completate == len(SOGLIE_PREDEFINITE)


def scansiona_dataset(
    famiglia: str, cartella_output: Path
) -> list[DatasetInfo]:
    """Legge i file della famiglia e calcola lo stato delle cinque soglie."""
    cartella_dataset, cartella_tuple, _rfd, _pattern, _tipi = cartelle_famiglia(
        famiglia
    )
    espressione = re.compile(rf"^{re.escape(famiglia)}_\d+_\d+$")
    file_dataset = sorted(
        (RENUVER_DIR / "Dataset").glob(f"{famiglia}_*.csv"),
        key=chiave_naturale,
    )
    risultati: list[DatasetInfo] = []
    for percorso in file_dataset:
        stem = percorso.stem
        motivi: list[str] = []
        if not espressione.match(stem):
            motivi.append("nome non conforme (doppio punto o formato inatteso)")
        if not (cartella_tuple / percorso.name).exists():
            motivi.append("ground truth assente")
        valido = not motivi
        motivo_non_valido = "; ".join(motivi)
        stati = {
            soglia: stato_soglia(famiglia, stem, soglia, cartella_output)
            for soglia in SOGLIE_PREDEFINITE
        }
        risultati.append(
            DatasetInfo(
                famiglia=famiglia,
                stem=stem,
                file_name=percorso.name,
                dataset_path=cartella_dataset / percorso.name,
                tuple_path=cartella_tuple / percorso.name,
                valido=valido,
                motivo_non_valido=motivo_non_valido,
                stati=stati,
            )
        )
    return risultati


def stato_famiglia(famiglia: str, cartella_output: Path) -> dict:
    datasets = scansiona_dataset(famiglia, cartella_output)
    completati = [d for d in datasets if d.completo]
    parziali = [d for d in datasets if 0 < d.completate < len(SOGLIE_PREDEFINITE)]
    da_fare = [d for d in datasets if d.completate == 0]
    return {
        "datasets": datasets,
        "totale": len(datasets),
        "completati": completati,
        "parziali": parziali,
        "da_fare": da_fare,
    }


def nome_breve(famiglia: str, stem: str) -> str:
    prefisso = f"{famiglia}_"
    return stem[len(prefisso):] if stem.startswith(prefisso) else stem


def aggiorna_report_migrato(percorso: Path, famiglia: str, stem: str) -> None:
    """Aggiorna i riferimenti interni dei report spostati."""
    if percorso.suffix.lower() != ".md":
        return
    testo = percorso.read_text(encoding="utf-8")
    testo = testo.replace(f"— {famiglia},", f"— {stem},")
    testo = testo.replace(
        f"{famiglia}/soglia_", f"{famiglia}/{stem}/soglia_"
    )
    testo = testo.replace(
        f"rfd_potate_{famiglia}_soglia_",
        f"rfd_potate_{stem}_soglia_",
    )
    testo = testo.replace(
        f"resoconto_pruning_{famiglia}_soglia_",
        f"resoconto_pruning_{stem}_soglia_",
    )
    testo = testo.replace(
        f"resoconto_benchmark_{famiglia}_soglia_",
        f"resoconto_benchmark_{stem}_soglia_",
    )
    percorso.write_text(testo, encoding="utf-8")


def migra_output_vecchi(cartella_output: Path) -> None:
    """Sposta la vecchia struttura output/<famiglia>/soglia_<n> nella nuova.

    La vecchia struttura era senza il livello del dataset specifico. Il
    dataset predefinito della famiglia viene usato come destinazione.
    L'operazione è idempotente: se la nuova cartella esiste già, non
    sovrascrive i file presenti.
    """
    for famiglia in FAMIGLIE:
        cartella_famiglia = cartella_output / famiglia
        if not cartella_famiglia.exists():
            continue
        vecchie_soglie = sorted(cartella_famiglia.glob("soglia_*"))
        vecchio_complessivo = (
            cartella_famiglia
            / f"resoconto_benchmark_complessivo_{famiglia}.md"
        )
        if not vecchie_soglie and not vecchio_complessivo.exists():
            continue
        stem = PREDEFINITI[famiglia]
        nuova_base = cartella_famiglia / stem
        nuova_base.mkdir(parents=True, exist_ok=True)
        spostati: list[str] = []

        for vecchia in vecchie_soglie:
            if not vecchia.is_dir():
                continue
            numero = vecchia.name.removeprefix("soglia_")
            if not numero.isdigit():
                continue
            soglia = int(numero)
            nuova = nuova_base / vecchia.name
            nuova.mkdir(parents=True, exist_ok=True)
            mappatura = {
                f"rfd_potate_{famiglia}_soglia_{soglia}.csv":
                    f"rfd_potate_{stem}_soglia_{soglia}.csv",
                f"resoconto_pruning_{famiglia}_soglia_{soglia}.md":
                    f"resoconto_pruning_{stem}_soglia_{soglia}.md",
                f"resoconto_benchmark_{famiglia}_soglia_{soglia}.md":
                    f"resoconto_benchmark_{stem}_soglia_{soglia}.md",
            }
            for vecchio_file in vecchia.iterdir():
                if not vecchio_file.is_file():
                    continue
                nuovo_nome = mappatura.get(vecchio_file.name, vecchio_file.name)
                destinazione = nuova / nuovo_nome
                if destinazione.exists():
                    print(
                        giallo(
                            f"Migrazione: {destinazione} esiste già, "
                            f"lascio il file vecchio in {vecchio_file}."
                        )
                    )
                    continue
                shutil.move(str(vecchio_file), str(destinazione))
                aggiorna_report_migrato(destinazione, famiglia, stem)
                spostati.append(nuovo_nome)
            try:
                vecchia.rmdir()
            except OSError:
                pass

        if vecchio_complessivo.exists():
            destinazione = (
                nuova_base
                / f"resoconto_benchmark_complessivo_{stem}.md"
            )
            if not destinazione.exists():
                shutil.move(str(vecchio_complessivo), str(destinazione))
                aggiorna_report_migrato(destinazione, famiglia, stem)
                spostati.append(destinazione.name)
            else:
                print(
                    giallo(
                        f"Migrazione: {destinazione} esiste già, "
                        "lascio il vecchio resoconto complessivo."
                    )
                )
        if spostati:
            print(
                verde(
                    f"Migrazione {famiglia}: spostati {len(spostati)} file "
                    f"in {percorso_relativo(nuova_base)}."
                )
            )


def aggiorna_aggregati(cartella_output: Path) -> None:
    for famiglia in FAMIGLIE:
        try:
            percorso = scrivi_aggregato_famiglia(famiglia, cartella_output)
            print(grigio(f"Aggregato famiglia: {percorso_relativo(percorso)}"))
        except Exception as exc:  # pragma: no cover - sicurezza
            print(giallo(f"Non ho potuto aggiornare l'aggregato {famiglia}: {exc}"))


def mostra_menu_principale(cartella_output: Path) -> None:
    print()
    print(grassetto("TestHub — potatura semantica e benchmark RENUVER"))
    print(f"Cartella output: {percorso_relativo(cartella_output)}")
    print()
    for numero, famiglia in enumerate(FAMIGLIE, start=1):
        stato = stato_famiglia(famiglia, cartella_output)
        totale = stato["totale"]
        completati = len(stato["completati"])
        if completati == totale and totale:
            etichetta = verde("[COMPLETATO]")
            testo = (
                f"{etichetta} - {completati}/{totale} dataset completati"
            )
        elif completati == 0:
            etichetta = giallo("[DA FARE]")
            testo = (
                f"{etichetta} - 0/{totale} dataset completati"
            )
        else:
            etichetta = giallo("[PARZIALE]")
            nomi = ", ".join(
                nome_breve(famiglia, d.stem) for d in stato["completati"][:3]
            )
            if len(stato["completati"]) > 3:
                nomi += ", ..."
            testo = (
                f"{etichetta} - {completati}/{totale} dataset completati "
                f"({nomi})"
            )
        print(f"{numero}) {famiglia:<10} {testo}")
    print("q) Esci")
    print()


@dataclass
class Selezione:
    famiglia: str
    datasets: list[DatasetInfo]
    batch: bool = False


def mostra_famiglia(famiglia: str, cartella_output: Path) -> Selezione | str | None:
    stato = stato_famiglia(famiglia, cartella_output)
    datasets = stato["datasets"]
    print()
    print(
        f"Dataset per '{famiglia}' — completati "
        f"{len(stato['completati'])}/{stato['totale']}"
    )
    for numero, dataset in enumerate(datasets, start=1):
        if not dataset.valido:
            icona = rosso("[!]")
            stato_testo = dataset.motivo_non_valido or "non valido"
        elif dataset.completo:
            icona = verde("[x]")
            stato_testo = f"{dataset.completate}/{len(SOGLIE_PREDEFINITE)}"
        elif dataset.completate:
            icona = giallo("[~]")
            stato_testo = f"{dataset.completate}/{len(SOGLIE_PREDEFINITE)}"
        else:
            icona = "[ ]"
            stato_testo = f"{dataset.completate}/{len(SOGLIE_PREDEFINITE)}"
        nome_visualizzato = (
            dataset.file_name if not dataset.valido else dataset.stem
        )
        print(
            f"  {numero:>2}) {nome_visualizzato:<28} {icona} {stato_testo}"
        )
    print()
    mancanti = [d for d in datasets if not d.completo and d.valido]
    print(f"  M) Esegui tutti i dataset MANCANTI ({len(mancanti)})")
    print(
        f"  P) Esegui il dataset PREDEFINITO "
        f"({PREDEFINITI[famiglia]})"
    )
    print("  I) Torna indietro")
    print("  q) Esci")
    scelta = input("Scelta (numero, nome file, M, P, I, q): ").strip()
    if not scelta:
        return None
    minuscolo = scelta.lower()
    if minuscolo in {"i", "indietro"}:
        return None
    if minuscolo in {"q", "esci"}:
        return "esci"
    if minuscolo == "m":
        if not mancanti:
            print(giallo("Nessun dataset mancante in questa famiglia."))
            return None
        return Selezione(famiglia, mancanti, batch=True)
    if minuscolo == "p":
        for dataset in datasets:
            if dataset.stem == PREDEFINITI[famiglia]:
                return Selezione(famiglia, [dataset], batch=False)
        print(
            rosso(
                f"Dataset predefinito non trovato: {PREDEFINITI[famiglia]}"
            )
        )
        return None
    if scelta.isdigit():
        indice = int(scelta)
        if 1 <= indice <= len(datasets):
            dataset = datasets[indice - 1]
            if not dataset.valido:
                print(
                    rosso(
                        f"{dataset.stem} non è un dataset valido: "
                        "controlla il nome e il ground truth."
                    )
                )
                return None
            return Selezione(famiglia, [dataset], batch=False)
    nome = scelta
    if nome.endswith(".csv"):
        nome = nome[:-4]
    for dataset in datasets:
        if nome in {dataset.stem, dataset.file_name, dataset.stem + ".csv"}:
            if not dataset.valido:
                print(
                    rosso(
                        f"{dataset.stem} non è un dataset valido: "
                        "controlla il nome e il ground truth."
                    )
                )
                return None
            return Selezione(famiglia, [dataset], batch=False)
    print(rosso("Scelta non valida."))
    return None


def scegli_soglie(
    selezione: Selezione, cartella_output: Path
) -> list[int] | None:
    if not selezione.batch:
        dataset = selezione.datasets[0]
        print()
        print(f"Soglie per '{dataset.stem}':")
        for soglia in SOGLIE_PREDEFINITE:
            stato = dataset.stati[soglia]
            if stato == "completata":
                icona = verde("[x]")
                testo = "Completata"
            elif stato == "solo_pruning":
                icona = giallo("[~]")
                testo = "Pruning fatto, benchmark mancante"
            else:
                icona = "[ ]"
                testo = "Da eseguire"
            print(f"  {icona} Soglia {soglia:<2} -> {testo}")
        print()
        print("  1-5) Seleziona una singola soglia")
        print("  M)   Esegui tutte le soglie MANCANTI")
        print("  T)   Esegui TUTTE le soglie (riesecuzione da zero)")
        print("  I)   Torna indietro")
        scelta = input("Scelta: ").strip().lower()
        if scelta in {"i", "indietro"}:
            return None
        if scelta == "m":
            mancanti = [
                s for s, stato in dataset.stati.items()
                if stato != "completata"
            ]
            if not mancanti:
                print(giallo("Nessuna soglia mancante per questo dataset."))
                return None
            return mancanti
        if scelta == "t":
            return list(SOGLIE_PREDEFINITE)
        if scelta.isdigit() and 1 <= int(scelta) <= len(SOGLIE_PREDEFINITE):
            return [SOGLIE_PREDEFINITE[int(scelta) - 1]]
        print(rosso("Scelta non valida."))
        return None

    print()
    print(
        f"Soglie per il batch di {len(selezione.datasets)} dataset "
        f"di '{selezione.famiglia}':"
    )
    print("  1-5) Esegui una singola soglia su tutti i dataset del batch")
    print("  T)   Esegui TUTTE le soglie (3, 6, 9, 12, 15)")
    print("  I)   Torna indietro")
    scelta = input("Scelta: ").strip().lower()
    if scelta in {"i", "indietro"}:
        return None
    if scelta == "t":
        return list(SOGLIE_PREDEFINITE)
    if scelta.isdigit() and 1 <= int(scelta) <= len(SOGLIE_PREDEFINITE):
        return [SOGLIE_PREDEFINITE[int(scelta) - 1]]
    print(rosso("Scelta non valida."))
    return None


@dataclass
class Esecuzione:
    famiglia: str
    datasets: list[DatasetInfo]
    soglie: list[int]
    batch: bool
    cartella_dataset: Path
    cartella_tuple: Path
    cartella_rfd: Path
    pattern_rfd: str
    tipi: str
    epsilon: float
    cartella_output: Path


def prepara_esecuzione(
    selezione: Selezione, soglie: list[int], cartella_output: Path
) -> Esecuzione:
    cartella_dataset, cartella_tuple, cartella_rfd, pattern, tipi = (
        cartelle_famiglia(selezione.famiglia)
    )
    return Esecuzione(
        famiglia=selezione.famiglia,
        datasets=selezione.datasets,
        soglie=soglie,
        batch=selezione.batch,
        cartella_dataset=cartella_dataset,
        cartella_tuple=cartella_tuple,
        cartella_rfd=cartella_rfd,
        pattern_rfd=pattern,
        tipi=tipi,
        epsilon=EPSILON_PREDEFINITO,
        cartella_output=cartella_output,
    )


def mostra_parametri(esecuzione: Esecuzione) -> None:
    print()
    print("Parametri di esecuzione:")
    if len(esecuzione.datasets) == 1:
        dataset = esecuzione.datasets[0]
        print(f"- Dataset:          {dataset.stem}")
        print(
            f"- Dataset file:     "
            f"{percorso_relativo(esecuzione.cartella_dataset / dataset.file_name)}"
        )
        print(
            f"- Ground truth:     "
            f"{percorso_relativo(esecuzione.cartella_tuple / dataset.file_name)}"
        )
    else:
        print(
            f"- Dataset:          {len(esecuzione.datasets)} file della "
            f"famiglia {esecuzione.famiglia}"
        )
        print(
            f"- Cartella dataset: {percorso_relativo(esecuzione.cartella_dataset)}"
        )
        print(
            f"- Ground truth:     {percorso_relativo(esecuzione.cartella_tuple)}"
        )
    if len(esecuzione.soglie) == 1:
        esempio = (
            esecuzione.cartella_rfd
            / esecuzione.pattern_rfd.format(thr=esecuzione.soglie[0])
        )
        print(f"- RFD originale:    {percorso_relativo(esempio)}")
    else:
        print(
            f"- RFD originale:    pattern "
            f"`{esecuzione.pattern_rfd}` in "
            f"{percorso_relativo(esecuzione.cartella_rfd)}"
        )
    print(f"- Tipi attributi:   {esecuzione.tipi}")
    print(f"- Epsilon pruning:  {esecuzione.epsilon:.2f}")
    print(
        f"- Cartella output:  "
        f"{percorso_relativo(esecuzione.cartella_output / esecuzione.famiglia)}"
        f"/<dataset>/soglia_<n>/"
    )
    if len(esecuzione.soglie) == 1:
        print(f"- Soglia:           {esecuzione.soglie[0]}")
    else:
        print(
            f"- Soglie:           "
            f"{', '.join(str(s) for s in esecuzione.soglie)}"
        )

    mancanti: list[str] = []
    for dataset in esecuzione.datasets:
        dataset_path = esecuzione.cartella_dataset / dataset.file_name
        tuple_path = esecuzione.cartella_tuple / dataset.file_name
        if not dataset_path.exists():
            mancanti.append(f"dataset {dataset_path.name}")
        if not tuple_path.exists():
            mancanti.append(f"ground truth {tuple_path.name}")
        for soglia in esecuzione.soglie:
            rfd = esecuzione.cartella_rfd / esecuzione.pattern_rfd.format(thr=soglia)
            if not rfd.exists():
                mancanti.append(f"RFD {rfd.name}")
    if mancanti:
        print()
        print(giallo("Attenzione, file mancanti:"))
        for voce in mancanti[:12]:
            print(giallo(f"  - {voce}"))
        if len(mancanti) > 12:
            print(giallo(f"  ... e altri {len(mancanti) - 12}"))
        print(giallo("Correggi i percorsi con 'm' oppure controlla i file."))


def chiedi_percorso(nome: str, corrente: Path) -> Path:
    risposta = input(f"{nome} [{percorso_relativo(corrente)}]: ").strip()
    if not risposta:
        return corrente
    return percorso_input(Path(risposta))


def modifica_parametri(esecuzione: Esecuzione) -> Esecuzione:
    print()
    print("Modifica dei parametri (premi Invio per mantenere il valore).")
    esecuzione.cartella_dataset = chiedi_percorso(
        "Cartella dataset", esecuzione.cartella_dataset
    )
    esecuzione.cartella_tuple = chiedi_percorso(
        "Cartella ground truth", esecuzione.cartella_tuple
    )
    esecuzione.cartella_rfd = chiedi_percorso(
        "Cartella RFD", esecuzione.cartella_rfd
    )
    pattern = input(f"Pattern RFD [{esecuzione.pattern_rfd}]: ").strip()
    if pattern:
        esecuzione.pattern_rfd = pattern
    while True:
        epsilon = input(
            f"Epsilon pruning [{esecuzione.epsilon:.2f}]: "
        ).strip()
        if not epsilon:
            break
        try:
            valore = float(epsilon)
        except ValueError:
            print(rosso("Epsilon non valido: inserisci un numero tra 0 e 1."))
            continue
        if not 0.0 <= valore <= 1.0:
            print(rosso("Epsilon non valido: deve essere tra 0 e 1."))
            continue
        esecuzione.epsilon = valore
        break
    esecuzione.cartella_output = chiedi_percorso(
        "Cartella output", esecuzione.cartella_output
    )
    print(grigio("Parametri aggiornati."))
    return esecuzione


def conferma_parametri(esecuzione: Esecuzione) -> bool:
    while True:
        mostra_parametri(esecuzione)
        print()
        risposta = input(
            "Premere INVIO per confermare ed eseguire, "
            "oppure 'm' per modificare i percorsi, 'i' per tornare indietro: "
        ).strip().lower()
        if not risposta:
            return True
        if risposta == "m":
            modifica_parametri(esecuzione)
            continue
        if risposta in {"i", "indietro"}:
            return False
        print(rosso("Scelta non valida: premi INVIO, 'm' oppure 'i'."))


def esegui_dataset(esecuzione: Esecuzione, dataset: DatasetInfo) -> None:
    dataset_path = esecuzione.cartella_dataset / dataset.file_name
    tuple_path = esecuzione.cartella_tuple / dataset.file_name
    if not dataset_path.exists():
        raise FileNotFoundError(f"Dataset non trovato: {dataset_path}")
    if not tuple_path.exists():
        raise FileNotFoundError(f"Ground truth non trovato: {tuple_path}")

    print()
    print(grassetto(f"=== Dataset {dataset.stem} ==="))
    for soglia in esecuzione.soglie:
        rfd = esecuzione.cartella_rfd / esecuzione.pattern_rfd.format(
            thr=soglia
        )
        if not rfd.exists():
            raise FileNotFoundError(f"RFD originale non trovata: {rfd}")
        print(grigio(f"--- Potatura semantica: soglia {soglia} ---"))
        comando = [
            sys.executable,
            str(BASE_DIR / "potatura_semantica_rfd.py"),
            "--dataset",
            esecuzione.famiglia,
            "--threshold",
            str(soglia),
            "--rfd",
            str(rfd),
            "--dataset-file",
            str(dataset_path),
            "--epsilon",
            str(esecuzione.epsilon),
            "--output-dir",
            str(esecuzione.cartella_output),
            "--non-stampare-report",
        ]
        subprocess.run(comando, cwd=BASE_DIR, check=True)
        rfd_potate = (
            esecuzione.cartella_output
            / esecuzione.famiglia
            / dataset.stem
            / f"soglia_{soglia}"
            / f"rfd_potate_{dataset.stem}_soglia_{soglia}.csv"
        )
        if not rfd_potate.exists():
            raise RuntimeError(
                f"Potatura non completata: manca {rfd_potate}"
            )
        originali = conta_regole(rfd)
        rimaste = conta_regole(rfd_potate)
        riduzione = (
            100.0 * (originali - rimaste) / originali if originali else 0.0
        )
        print(
            verde(
                f"Potatura soglia {soglia}: {originali} -> {rimaste} "
                f"regole ({riduzione:.1f}% di riduzione)."
            )
        )

    print(grigio("--- Benchmark RENUVER ---"))
    comando = [
        sys.executable,
        str(BASE_DIR / "valutazione_benchmark_renuver.py"),
        "--dataset",
        esecuzione.famiglia,
        "--soglie",
        ",".join(str(s) for s in esecuzione.soglie),
        "--dataset-file",
        str(dataset_path),
        "--tuple-file",
        str(tuple_path),
        "--tipi",
        esecuzione.tipi,
        "--cartella-rfd",
        str(esecuzione.cartella_rfd),
        "--pattern-rfd",
        esecuzione.pattern_rfd,
        "--cartella-output",
        str(esecuzione.cartella_output),
    ]
    subprocess.run(comando, cwd=BASE_DIR, check=True)
    print(verde(f"Dataset {dataset.stem} completato."))


def esegui_flusso(esecuzione: Esecuzione) -> None:
    if shutil.which("java") is None:
        raise RuntimeError(
            "java non è nel PATH: installa Java oppure aggiungilo al PATH."
        )
    print()
    print(grassetto("=" * 72))
    print(
        grassetto(
            f"Flusso completo — {esecuzione.famiglia}, "
            f"{len(esecuzione.datasets)} dataset, "
            f"soglie: {', '.join(str(s) for s in esecuzione.soglie)}"
        )
    )
    print(grassetto("=" * 72))

    errori = 0
    for posizione, dataset in enumerate(esecuzione.datasets, start=1):
        if len(esecuzione.datasets) > 1:
            print()
            print(
                grassetto(
                    f"[{posizione}/{len(esecuzione.datasets)}] "
                    f"{dataset.stem}"
                )
            )
        try:
            esegui_dataset(esecuzione, dataset)
        except subprocess.CalledProcessError as exc:
            errori += 1
            print(
                rosso(
                    f"Errore su {dataset.stem} (codice {exc.returncode}). "
                    "Controlla i messaggi sopra."
                )
            )
        except FileNotFoundError as exc:
            errori += 1
            print(rosso(f"File non trovato su {dataset.stem}: {exc}"))
        except RuntimeError as exc:
            errori += 1
            print(rosso(f"Errore su {dataset.stem}: {exc}"))
        except Exception as exc:  # pragma: no cover - rete di sicurezza
            errori += 1
            print(rosso(f"Errore imprevisto su {dataset.stem}: {exc}"))

    if errori:
        print()
        print(rosso(f"Completati con {errori} errore/i."))
    else:
        print()
        print(verde("Tutti i dataset selezionati sono stati completati."))


def main(argv: list[str] | None = None) -> int:
    _ = argv
    cartella_output = CARTELLA_OUTPUT

    if importlib.util.find_spec("numpy") is None:
        print(
            rosso(
                "Attenzione: numpy non è disponibile in questo Python. "
                "Usa .venv/bin/python TestHub.py."
            )
        )
        return 1
    if shutil.which("java") is None:
        print(
            giallo(
                "Attenzione: java non è nel PATH. Il benchmark non potrà "
                "partire finché Java non è disponibile."
            )
        )

    migra_output_vecchi(cartella_output)
    aggiorna_aggregati(cartella_output)

    while True:
        mostra_menu_principale(cartella_output)
        scelta = input("Scegli una famiglia (1-3) o q per uscire: ").strip().lower()
        if scelta in {"q", "esci"}:
            print("Arrivederci.")
            return 0
        if not scelta.isdigit() or not 1 <= int(scelta) <= len(FAMIGLIE):
            print(rosso("Scelta non valida: digita 1, 2, 3 oppure q."))
            continue
        famiglia = FAMIGLIE[int(scelta) - 1]

        while True:
            selezione = mostra_famiglia(famiglia, cartella_output)
            if selezione == "esci":
                print("Arrivederci.")
                return 0
            if selezione is None:
                break
            soglie = scegli_soglie(selezione, cartella_output)
            if not soglie:
                continue
            esecuzione = prepara_esecuzione(
                selezione, soglie, cartella_output
            )
            if not conferma_parametri(esecuzione):
                continue
            try:
                esegui_flusso(esecuzione)
                cartella_output = esecuzione.cartella_output
            except KeyboardInterrupt:
                print()
                print(giallo("Esecuzione interrotta dall'utente."))
            except Exception as exc:  # pragma: no cover - rete di sicurezza
                print()
                print(rosso(f"Errore: {exc}"))
            try:
                input("\nPremere INVIO per aggiornare lo stato...")
            except EOFError:
                return 0

    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("\nArrivederci.")
        raise SystemExit(0)
    except EOFError:
        print("\nArrivederci.")
        raise SystemExit(0)
