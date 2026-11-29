"""``afg`` -- command-line entry point for the evaluation harness.

Every command is written to either work or fail with a clear, actionable message when the
AMI corpus has not been downloaded yet -- most commands cannot do anything useful before
paso cero (thesis section 5.0), and they say so instead of crashing with a stack trace.
"""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path
from typing import TYPE_CHECKING, Annotated, Any

import typer
import typer.rich_utils as typer_rich_utils
from rich.console import Console
from rich.markup import escape

if TYPE_CHECKING:
    from collections.abc import Collection, Mapping, Sequence

    from afg.annotation.workspace import AnnotationPlan, WorkspacePaths
    from afg.corpus.frozen import FrozenTurn
    from afg.evaluation.scoring import SimilarityFn

from afg.annotation.blocking import (
    BLOCKER_VERSION,
    decisions_from_abstractive,
    generate_candidates,
    sample_rejected,
    write_candidate_pairs_csv,
)
from afg.annotation.linking import chronological_candidate_pairs
from afg.bibliography.audit import render_table as render_biblio_table
from afg.bibliography.audit import run_audit
from afg.bibliography.audit import write_csv as write_biblio_csv
from afg.bibliography.library import load_library
from afg.conditions.base import Condition
from afg.conditions.c0_closed_book import (
    ClosedBookCondition,
    EvaluationSeriesError,
    require_development_series,
)
from afg.conditions.c1_ablation import ABLATION_PATH as C1_ABLATION_PATH
from afg.conditions.c1_ablation import evaluate_modes, save_ablation_results
from afg.conditions.c1_document_rag import (
    ChatError,
    DocumentRagCondition,
    GenerationSettings,
    OllamaChatBackend,
)
from afg.conditions.c1_retrieval import OllamaEmbedder, configured_embedding_model
from afg.conditions.c1_tuning import (
    RESULTS_PATH as C1_TUNING_RESULTS_PATH,
)
from afg.conditions.c1_tuning import (
    NoEligibleConfigError,
    TuningConfig,
    TuningQuestion,
    evaluate_grid,
    load_pinned_c1_params,
    load_tuning_config,
    load_tuning_questions,
    questions_with_any_delivered_hit,
    questions_with_any_hit,
    save_tuning_results,
    select_winner,
    series_meetings,
)
from afg.conditions.c2_compiled_auto import CompiledAutoCondition
from afg.conditions.c3_compiled_gold import CompiledGoldCondition
from afg.corpus.download import DownloadError, download_annotations
from afg.corpus.inventory import (
    CorpusNotDownloadedError,
    build_inventory,
)
from afg.corpus.inventory import (
    render_table as render_inventory_table,
)
from afg.corpus.inventory import (
    write_csv as write_inventory_csv,
)
from afg.corpus.participants import (
    load_native_language_records,
    load_participants,
)
from afg.corpus.participants import (
    render_table as render_participants_table,
)
from afg.corpus.participants import (
    write_csv as write_participants_csv,
)
from afg.corpus.render import discover_meeting_ids, render_meetings
from afg.domain.decision import Decision
from afg.domain.question import Question, QuestionStratum
from afg.evaluation.judge import (
    JudgeConfigurationError,
    OllamaJudgeBackend,
    PresentationOrder,
    list_installed_models,
    missing_models,
)
from afg.evaluation.judge_calibration import load_thresholds
from afg.evaluation.judge_calibration_agreement import (
    AGREEMENT_PATH,
    DEFAULT_SAMPLE_SEED,
    DEFAULT_SAMPLE_SIZE,
    SECOND_SHEET_PATH,
    AgreementError,
    SecondSheetLabeledError,
    compute_human_agreement,
    read_label_rows,
    save_agreement,
    select_second_sheet_rows,
    write_second_sheet,
)
from afg.evaluation.judge_calibration_checkpoint import CandidateCheckpoints, calibration_key
from afg.evaluation.judge_calibration_generation import (
    CALIBRATION_PATH,
    OllamaGenerationBackend,
    generate_calibration_set,
)
from afg.evaluation.judge_calibration_results import RESULTS_PATH, save_calibration_results
from afg.evaluation.judge_calibration_runner import (
    CandidateRun,
    load_candidates,
    load_think_settings,
    run_calibration,
    stored_excerpt_for,
)
from afg.evaluation.judge_calibration_set import (
    CalibrationSetError,
    development_series,
    load_calibration_items,
    summarize_calibration_set,
)
from afg.evaluation.judge_calibration_worksheet import (
    E4_BLANK_ROWS,
    WORKSHEET_PATH,
    WorksheetError,
    WorksheetNotEmptyError,
    build_worksheet_rows,
    load_worksheet,
    make_act_resolver,
    validate_worksheet,
    worksheet_questions,
    write_worksheet,
)
from afg.evaluation.reference import (
    NotAdjudicatedError,
    ReferenceDecision,
    load_series_reference,
)
from afg.evaluation.relations import gold_source, load_gold_pairs
from afg.evaluation.translation import TranslationError
from afg.experiments.freeze import (
    FREEZE_PATH,
    FreezeError,
    FreezeSources,
    SeriesGateError,
    freeze_provenance,
    gate_partition,
    manifest_series,
    read_freeze_record,
    verify_run_against_freeze,
    write_freeze_record,
)
from afg.experiments.manual_validation import (
    VALIDATION_DIR,
    VALIDATION_KEY_DIR,
    ManualValidationError,
    ManualValidationSheetLabeledError,
    candidate_pairs,
    draw_validation_sample,
    load_run_decisions,
    load_validation_config,
    score_validation,
    source_sha256,
    write_validation_files,
)
from afg.experiments.pinned_environment import PinnedEnvironmentError, check_pinned_environment
from afg.experiments.provenance import (
    LiveProbe,
    ProvenanceProbe,
    collect_provenance,
    file_sha256,
)
from afg.experiments.question_bank import (
    QuestionBankIssue,
    QuestionBankReport,
    configured_minimums,
    is_question_bank,
    load_configured_question_bank,
)
from afg.experiments.questions import QuestionBankError, load_experiment_questions
from afg.experiments.runner import (
    ManifestMismatchError,
    RunAbortedError,
    RunSettings,
    configured_partition_of,
    current_git_commit,
    default_excerpt_for,
    run_experiment_b,
)
from afg.experiments.tau_calibration import JudgmentStore, load_stored_judgments
from afg.experiments.tau_concordance import (
    CONCORDANCE_KEY_PATH,
    CONCORDANCE_RESULT_PATH,
    CONCORDANCE_SHEET_PATH,
    TAU_CALIBRATION_DIR,
    ConcordanceError,
    ConcordanceSheetLabeledError,
    draw_concordance_sample,
    load_concordance_config,
    save_concordance_result,
    score_concordance,
    write_concordance_files,
)
from afg.extraction.openkos.commands import OpenKosError, SubprocessRunner
from afg.extraction.openkos.gold_bundle import (
    MANIFEST_NAME as C3_MANIFEST_NAME,
)
from afg.extraction.openkos.gold_bundle import (
    GoldWorkspaceExistsError,
    build_gold_workspace,
    gold_relations_kind,
    load_gold_relations,
)
from afg.extraction.openkos.query_workspace import (
    SOURCE_KIND_C2,
    SOURCE_KIND_C3,
    SOURCE_KINDS,
    DerivedManifest,
    DerivedWorkspaceExistsError,
    ExecutableVersionError,
    QuerySideSettings,
    derive_query_workspaces,
    executable_for_version,
    load_derived_manifest,
    source_openkos_version,
)
from afg.extraction.openkos.settings import openkos_run_settings
from afg.extraction.openkos.workspace import OpenKosRunSettings
from afg.extraction.openkos_adapter import OpenKosAdapter
from afg.shared.config import Settings, get_settings, load_corpus_config, load_experiments_config
from afg.shared.csvio import CsvFormatError
from afg.shared.logging import configure_logging, get_logger, quiet_http_logs
from afg.shared.paths import (
    AMI_DIR,
    EXPERIMENT_A_DIR,
    EXPERIMENT_B_DIR,
    FIGURES_DIR,
    GOLD_DECISIONS_DIR,
    GOLD_RELATIONS_DIR,
    OPENKOS_C3_WORKSPACES_DIR,
    OPENKOS_QUERY_WORKSPACES_DIR,
    OPENKOS_WORKSPACES_DIR,
    PROJECT_ROOT,
    QUESTIONS_DIR,
    SKILLS_DIR,
    TABLES_DIR,
    TRANSCRIPTS_DIR,
    ensure_dirs,
)
from afg.shared.skills import SkillAssetsError, link_skill, sync_assets, verify_installed

console = Console()
logger = get_logger(__name__)

# Section titles of ``--help`` in Spanish (typer reads these module constants at render time).
typer_rich_utils.COMMANDS_PANEL_TITLE = "Comandos"
typer_rich_utils.OPTIONS_PANEL_TITLE = "Opciones"
typer_rich_utils.ARGUMENTS_PANEL_TITLE = "Argumentos"

_PANEL_ANNOTATORS = "Para anotadores"
TAU_PRINCIPAL = 0.70
"""The principal alignment threshold of Experiment A (ADR 0012)."""
TAU_SENSIBILIDAD = (0.75, 0.80)
"""The sensitivity thresholds reported beside the principal one (ADR 0012)."""

_PANEL_MAINTENANCE = "Para mantenimiento (mantenedor)"

app = typer.Typer(
    name="afg",
    help="Banco de pruebas de la tesis: RAG sobre documentos frente a representaciones "
    "compiladas de decisiones, sobre el corpus de reuniones AMI. Quien anota usa solo "
    "`afg gold` (ver `afg gold --help`).",
    no_args_is_help=True,
)
corpus_app = typer.Typer(
    help="Descarga, inventario y transcripciones del corpus AMI (paso cero, sección 5.0)."
)
biblio_app = typer.Typer(
    help="Cobertura y estadísticas de la bibliografía (bibliography/refs.bib)."
)
gold_app = typer.Typer(
    help="Conjunto de referencia de OE1: anotación de decisiones y relaciones. Quien anota "
    "usa los comandos de «Para anotadores»; el resto es del mantenedor."
)
judge_app = typer.Typer(
    help="Selección del modelo juez: preguntas, respuestas y calibración (issue #82)."
)
c1_app = typer.Typer(help="C1 (RAG sobre documentos): ajuste de la segmentación y de K (ADR 0005).")
c3_app = typer.Typer(
    help="C3 (base compilada desde la anotación de oro): construcción de sus espacios de trabajo "
    "(ADR 0013)."
)
experiment_app = typer.Typer(
    help="OE2/OE3: corre el Experimento A y el Experimento B (tesis, sección 3)."
)
skills_app = typer.Typer(help="Instala, verifica y enlaza las skills de .agents/skills/.")
informe_app = typer.Typer(
    help="Versiones derivadas de los informes (carpeta docs/avances/informes/)."
)
freeze_app = typer.Typer(
    help="Registro del congelamiento: lo que deben cumplir las corridas sobre las series de "
    "evaluación."
)

app.add_typer(gold_app, name="gold")
app.add_typer(corpus_app, name="corpus", rich_help_panel=_PANEL_MAINTENANCE)
app.add_typer(biblio_app, name="biblio", rich_help_panel=_PANEL_MAINTENANCE)
app.add_typer(judge_app, name="judge", rich_help_panel=_PANEL_MAINTENANCE)
app.add_typer(c1_app, name="c1", rich_help_panel=_PANEL_MAINTENANCE)
app.add_typer(c3_app, name="c3", rich_help_panel=_PANEL_MAINTENANCE)
app.add_typer(experiment_app, name="experiment", rich_help_panel=_PANEL_MAINTENANCE)
app.add_typer(skills_app, name="skills", rich_help_panel=_PANEL_MAINTENANCE)
app.add_typer(informe_app, name="informe", rich_help_panel=_PANEL_MAINTENANCE)
app.add_typer(freeze_app, name="freeze", rich_help_panel=_PANEL_MAINTENANCE)


@app.callback()
def main(
    log_level: str | None = typer.Option(
        None, help="Nivel de registro (log). Si se omite, usa AFG_LOG_LEVEL o INFO."
    ),
) -> None:
    configure_logging(log_level or Settings().log_level)
    ensure_dirs()


# --- skills -----------------------------------------------------------------------------


@skills_app.command("sync-assets")
def skills_sync_assets(
    skill: Annotated[str, typer.Argument(help="Nombre de la skill, p. ej. deck-uc.")],
    source: Annotated[
        Path | None,
        typer.Option(
            "--source",
            help="Carpeta compartida sincronizada; por defecto, AFG_SKILL_ASSETS_DIR. Los "
            "archivos se leen de <source>/<skill>/ si esa carpeta existe; si no, de <source>/.",
        ),
    ] = None,
) -> None:
    """Copia los archivos no versionados de una skill, tras verificar su SHA-256."""
    origin = source or get_settings().skill_assets_dir
    if origin is None:
        console.print(
            "[red]Falta la carpeta de origen.[/red] Define AFG_SKILL_ASSETS_DIR en .env con la "
            "carpeta compartida sincronizada en tu equipo, o pasa --source."
        )
        raise typer.Exit(code=1)
    try:
        copied = sync_assets(skill, origin, SKILLS_DIR)
    except SkillAssetsError as error:
        console.print(f"[red]{error}[/red]", markup=True, highlight=False)
        raise typer.Exit(code=1) from error
    if copied:
        console.print(f"Instalados {len(copied)} archivo(s) de '{skill}': {', '.join(copied)}")
    else:
        console.print(f"Los archivos de '{skill}' ya estaban al día.")


@skills_app.command("verify")
def skills_verify(
    skill: Annotated[str, typer.Argument(help="Nombre de la skill, p. ej. deck-uc.")],
) -> None:
    """Verifica los archivos instalados de una skill contra su lista de sumas de control."""
    try:
        verify_installed(skill, SKILLS_DIR)
    except SkillAssetsError as error:
        console.print(f"[red]{error}[/red]", markup=True, highlight=False)
        raise typer.Exit(code=1) from error
    console.print(
        f"Los archivos de '{skill}' están completos y coinciden con sus sumas de control."
    )


@skills_app.command("link")
def skills_link(
    skill: Annotated[str, typer.Argument(help="Nombre de la skill, p. ej. deck-uc.")],
    dest_dir: Annotated[
        Path, typer.Argument(help="Carpeta desde la que una herramienta lee skills.")
    ],
) -> None:
    """Enlaza una skill en otra carpeta y mantiene esa carpeta fuera de git."""
    try:
        link = link_skill(skill, dest_dir, SKILLS_DIR, PROJECT_ROOT)
    except SkillAssetsError as error:
        console.print(f"[red]{error}[/red]", markup=True, highlight=False)
        raise typer.Exit(code=1) from error
    console.print(f"Enlazado: {link} -> {link.readlink()}")


# --- corpus -----------------------------------------------------------------------------


def _print_corpus_licence() -> None:
    """Tell the person, in Spanish, what is about to be downloaded and under which terms."""
    cfg = load_corpus_config()
    licence = cfg["corpus"]["licence"]
    annotations = cfg["corpus"]["annotations"]
    console.print(
        f"[bold]Licencia:[/bold] el corpus AMI se publica con la licencia {licence['name']}: "
        "se puede usar citando la fuente. Texto de la licencia: "
        f"{licence['licence_page']}"
    )
    console.print(f"[bold]Fuente:[/bold] {annotations['url']}")
    console.print(
        f"[bold]Tamaño:[/bold] la descarga pesa unos {annotations['approximate_size_mb']} MB; "
        f"ya extraído, el corpus ocupa unos {annotations['extracted_size_mb']} MB en disco."
    )


def _confirm_and_download_corpus(yes: bool) -> None:
    """Print the licence, ask for confirmation unless ``yes``, then download.

    Shared by ``corpus download`` and ``gold setup`` so the licence text and the
    confirmation are asked in exactly one place. Exits the process (code 1) on decline or
    on download failure.
    """
    _print_corpus_licence()

    if not yes and not typer.confirm("¿Descargar el corpus ahora?"):
        console.print("Cancelado: no se descargó nada.")
        raise typer.Exit(code=1)

    try:
        result = download_annotations(AMI_DIR)
    except DownloadError as exc:
        console.print(f"[bold red]La descarga falló:[/bold red] {exc}")
        raise typer.Exit(code=1) from exc

    console.print(
        f"Descargados {result.bytes_downloaded} bytes y extraídos en {result.extracted_to}"
    )


@corpus_app.command("download")
def corpus_download(
    yes: bool = typer.Option(False, "--yes", help="Omite la confirmación de descarga."),
) -> None:
    """Descarga y extrae las anotaciones manuales de AMI (CC BY 4.0), tras mostrar la licencia."""
    _confirm_and_download_corpus(yes)


@corpus_app.command("inventory")
def corpus_inventory() -> None:
    """Paso cero: verifica las series y cuenta decisiones y enlaces candidatos."""
    settings = get_settings()
    ami_root = settings.ami_root or AMI_DIR
    try:
        inventory = build_inventory(ami_root)
    except CorpusNotDownloadedError as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc

    render_inventory_table(inventory, console)
    out_path = write_inventory_csv(inventory)
    console.print(f"Escrito: {out_path}")


@corpus_app.command("participants")
def corpus_participants() -> None:
    """Desglose de participantes por inglés nativo o no nativo y por rol, en todo el corpus y por
    serie objetivo (tesis, secciones 5.1 y 6.3)."""
    settings = get_settings()
    ami_root = settings.ami_root or AMI_DIR
    if not ami_root.exists():
        console.print(
            f"[bold red]No se encontró el corpus AMI en {ami_root}. "
            "Ejecuta primero `uv run afg corpus download`.[/bold red]"
        )
        raise typer.Exit(code=1)

    corpus_wide = load_native_language_records(ami_root)
    series_participants = load_participants(ami_root)
    if not corpus_wide or not series_participants:
        console.print(
            "[yellow]No se pudo cargar ningún participante del archivo de recursos del corpus. "
            "Es lo esperado mientras no se confirme el formato real del archivo con un corpus "
            "descargado (ver src/afg/corpus/participants.py).[/yellow]"
        )
        raise typer.Exit(code=1)

    render_participants_table(corpus_wide, series_participants, console)
    out_path = write_participants_csv(series_participants)
    console.print(f"Escrito: {out_path}")


_TRANSCRIPTS_SERIES_OPTION = typer.Option(
    None, "--series", help="Serie de AMI a renderizar, p. ej. IS1004. Repetible; sin ella, todas."
)
_TRANSCRIPTS_OUT_OPTION = typer.Option(
    None,
    "--out",
    help="Carpeta de salida de las transcripciones (por defecto, data/interim/transcripts).",
)


@corpus_app.command("transcripts")
def corpus_transcripts(
    series: list[str] | None = _TRANSCRIPTS_SERIES_OPTION,
    out: Path | None = _TRANSCRIPTS_OUT_OPTION,
    force: bool = typer.Option(
        False, "--force/--no-force", help="Sobrescribe una carpeta de salida que ya tiene archivos."
    ),
) -> None:
    """Congela las transcripciones (.md y .jsonl) y su manifiesto (tesis, secciones 5.3 y 5.4).

    No sobrescribe una carpeta con archivos salvo con --force: las transcripciones se congelan
    antes de anotar, y volver a renderizarlas bajo quienes anotan invalidaría sus posiciones.
    """
    settings = get_settings()
    ami_root = settings.ami_root or AMI_DIR
    out_dir = out or TRANSCRIPTS_DIR
    if not ami_root.exists():
        console.print(
            f"[bold red]No se encontró el corpus AMI en {ami_root}. "
            "Ejecuta primero `uv run afg corpus download`.[/bold red]"
        )
        raise typer.Exit(code=1)

    meeting_ids = discover_meeting_ids(ami_root, series)
    if not meeting_ids:
        console.print(
            f"[bold red]No se encontraron reuniones en {ami_root}/words/"
            f"{' para la serie ' + ', '.join(series) if series else ''}.[/bold red]"
        )
        raise typer.Exit(code=1)

    if out_dir.exists() and any(out_dir.iterdir()) and not force:
        console.print(
            f"[bold red]{out_dir} ya existe y no está vacía. Las transcripciones se congelan "
            "antes de anotar; volver a renderizarlas bajo quienes anotan invalidaría sus "
            "posiciones de carácter sin avisar. Usa --force para sobrescribir.[/bold red]"
        )
        raise typer.Exit(code=1)

    # A render into the canonical transcripts directory writes the tracked manifest at
    # TABLES_DIR (and merges into it, see write_manifest_csv). Any other --out is a
    # scratch render and must not touch that tracked file at all -- its manifest goes
    # next to its own output instead.
    is_canonical_out_dir = out_dir.resolve() == TRANSCRIPTS_DIR.resolve()
    manifest_dir = TABLES_DIR if is_canonical_out_dir else out_dir

    console.print(f"Renderizando {len(meeting_ids)} reunión(es)...")
    result = render_meetings(ami_root, meeting_ids, out_dir, manifest_dir=manifest_dir)

    for meeting_id in result.meeting_ids:
        console.print(f"Escrito: {out_dir / f'{meeting_id}.md'}")
        console.print(f"Escrito: {out_dir / f'{meeting_id}.jsonl'}")
    console.print(f"Escrito: {result.manifest_path}")

    console.print(
        f"[bold]{len(result.meeting_ids)} reunión(es) renderizada(s)[/bold], "
        f"{result.total_turns} turnos, {result.total_characters} caracteres, "
        f"renderizador {result.renderer_revision}."
    )
    console.print(f"Transcripciones: {result.out_dir}")
    console.print(f"Manifiesto:      {result.manifest_path}")


# --- bibliography -------------------------------------------------------------------------


@biblio_app.command("audit")
def biblio_audit() -> None:
    """Cobertura por sección de la tesis, preprints sin revisar y DOI faltantes o repetidos."""
    audit = run_audit()
    render_biblio_table(audit, console)
    out_path = write_biblio_csv(audit)
    console.print(f"Escrito: {out_path}")


@biblio_app.command("stats")
def biblio_stats() -> None:
    """Conteo por sección de la tesis y división entre preprints y artículos revisados por pares."""
    entries = load_library()
    console.print(f"Total de entradas: {len(entries)}")
    by_section: dict[str, int] = {}
    for entry in entries:
        for section in entry.sections:
            by_section[section] = by_section.get(section, 0) + 1
    for section in sorted(by_section):
        console.print(f"  {section}: {by_section[section]}")
    preprints = sum(1 for e in entries if e.is_preprint)
    console.print(f"Preprints (sin revisión por pares): {preprints}")
    console.print(f"Revisadas por pares o estándar: {len(entries) - preprints}")


# --- gold (OE1) ---------------------------------------------------------------------------


def _refuse_or_warn_if_series_annotated(series: str, *, force: bool) -> None:
    """Shared guard for ``afg gold build`` and ``afg gold candidates``.

    Both commands regenerate a base file (``<series>.decisions.csv`` /
    ``<series>.candidates.csv``) from scratch from the AMI abstractive summary. Refuses
    when any derived per-annotator file for ``series`` already holds annotation, unless
    ``force`` -- naming the files found and what regenerating would lose. With ``force``,
    still warns: the named files will fail ``afg gold validate`` until they are prepared
    again.
    """
    from afg.annotation.workspace import series_has_annotated_work

    annotated = series_has_annotated_work(series, paths=_workspace_paths())
    if not annotated:
        return

    names = ", ".join(_short(path) for path in annotated)
    if not force:
        console.print(
            f"[bold red]La serie {series} ya tiene anotación cargada en los siguientes "
            f"archivos derivados: {names}.[/bold red]\n"
            "[bold red]No se regenera la base.[/bold red] Hacerlo ahora mismo:\n"
            "  - borraría en silencio cualquier fila `compuesta` que ya se haya dividido "
            "en filas hijas (manual de anotación sección 2), y\n"
            "  - desalinearía las columnas de máquina de esos archivos frente a la base "
            "nueva, lo que hace que `afg gold validate` reporte error para todo el mundo, "
            "no solo para quien anotó.\n"
            "Usa --force solo si de verdad quieres perder eso."
        )
        raise typer.Exit(code=1)

    console.print(
        f"[yellow]--force: regenerando con anotación cargada en: {names}. Esos archivos "
        "quedarán desalineados frente a la base nueva hasta que se vuelvan a preparar "
        "(`uv run afg gold prepare --force`).[/yellow]"
    )


@gold_app.command("build", rich_help_panel=_PANEL_MAINTENANCE)
def gold_build(
    series: str = typer.Option(..., "--series", help="Serie de AMI, p. ej. IS1004."),
    force: bool = typer.Option(
        False,
        "--force",
        help="Regenera aunque haya anotación cargada en los archivos derivados de la serie. "
        "Desalinea `afg gold validate` para todo el mundo.",
    ),
) -> None:
    """(Mantenedor) Genera el archivo base de la Tarea A de una serie (manual, secciones 2 y 3).

    Escribe ``data/processed/decisions/<serie>.decisions.csv``. Es un
    archivo de trabajo para quien anota, no un conjunto de referencia
    terminado: ``machine_flags`` son solo pistas de triaje, nunca un
    veredicto, y ``status``, ``decision_object``, ``decision_content``,
    ``annotator`` y ``notes`` salen siempre vacías para que las llene una
    persona. Se niega a correr si algún
    ``<serie>.decisions.<iniciales>.csv`` o
    ``<serie>.candidates.<iniciales>.csv`` derivado ya tiene anotación,
    salvo con ``--force``.
    """
    from afg.annotation.goldset import build_gold_decisions, write_gold_decisions_csv

    _refuse_or_warn_if_series_annotated(series, force=force)

    settings = get_settings()
    ami_root = settings.ami_root or AMI_DIR
    if not ami_root.exists():
        console.print(
            f"[bold red]No se encontró el corpus AMI en {ami_root}. "
            "Ejecuta primero `uv run afg corpus download`.[/bold red]"
        )
        raise typer.Exit(code=1)

    rows = build_gold_decisions(ami_root, series)
    if not rows:
        console.print(
            f"[bold red]No se encontraron oraciones DECISIONS del resumen abstractivo para "
            f"la serie {series!r} en {ami_root}. Revisa el identificador de la serie "
            "(p. ej. 'IS1004') y que el corpus se haya extraído bien.[/bold red]"
        )
        raise typer.Exit(code=1)

    out_path = GOLD_DECISIONS_DIR / f"{series}.decisions.csv"
    write_gold_decisions_csv(rows, out_path)

    per_meeting: dict[str, int] = {}
    flag_counts: dict[str, int] = {}
    for row in rows:
        per_meeting[row.meeting_id] = per_meeting.get(row.meeting_id, 0) + 1
        for flag in row.machine_flags.split(";"):
            if flag:
                flag_counts[flag] = flag_counts.get(flag, 0) + 1

    console.print(
        f"[bold]Serie {series}[/bold]: {len(rows)} oraciones de decisión en "
        f"{len(per_meeting)} reuniones."
    )
    for meeting_id in sorted(per_meeting):
        console.print(f"  {meeting_id}: {per_meeting[meeting_id]}")

    console.print(
        "[bold]machine_flags[/bold] son pistas de triaje, NO un veredicto: status, "
        "decision_object, decision_content, annotator y notes se escribieron VACÍOS en "
        "todas las filas y las debe llenar una persona que anota:"
    )
    if flag_counts:
        for flag in sorted(flag_counts):
            console.print(f"  {flag}: {flag_counts[flag]}")
    else:
        console.print("  (ninguna)")

    console.print(f"Escrito: {out_path}")


def _print_pooled_agreement() -> None:
    from afg.annotation import pooled

    report = pooled.pooled_agreement_report(_plan_or_exit())
    if not report:
        console.print("[bold red]Ninguna serie tiene la adjudicación completa.[/bold red]")
        raise typer.Exit(code=1)
    for group in report:
        console.print(f"[bold]Kappa agrupado ({group.scope})[/bold]: {', '.join(group.series)}")
        for item in group.axes:
            console.print(
                f"  {item.axis:<10} n={item.n_items:<3} desacuerdos={item.n_disagreements:<3} "
                f"kappa={item.kappa:.3f}  acuerdo crudo={item.percent_agreement:.1%}"
            )
    out_path = pooled.write_pooled_csv(report, TABLES_DIR / "agreement-pooled.csv")
    console.print(f"Escrito: {out_path}")


@gold_app.command("agreement", rich_help_panel=_PANEL_MAINTENANCE)
def gold_agreement(
    series: str | None = typer.Option(None, "--series", help="Serie de AMI, p. ej. IS1004."),
    pooled: bool = typer.Option(
        False,
        "--pooled",
        help="Kappa agrupado de todas las series adjudicadas (en total y por fase).",
    ),
) -> None:
    """(Mantenedor) Calcula el kappa de Cohen de existencia, tipo y dirección (manual, sección 6).

    Lee cada ``data/processed/relations/<serie>.candidates.<iniciales>.csv``
    (uno por anotador independiente) y escribe
    ``reports/tables/<serie>.agreement.csv``. Con ``--pooled`` calcula un solo kappa por eje
    sobre los ítems de todas las series adjudicadas (no el promedio de kappas) y escribe
    ``reports/tables/agreement-pooled.csv``.
    """
    from afg.annotation.agreement import (
        AgreementInputError,
        annotator_csvs,
        compute_series_agreement,
        write_agreement_csv,
    )

    if pooled:
        _print_pooled_agreement()
        return
    if series is None:
        console.print("[bold red]Indica --series <serie> o --pooled.[/bold red]")
        raise typer.Exit(code=2)

    pattern = f"{series}.candidates.<initials>.csv"
    paths = annotator_csvs(GOLD_RELATIONS_DIR, series, "candidates")
    if len(paths) < 2:
        console.print(
            f"[bold red]Hacen falta al menos 2 archivos de anotadores que coincidan con "
            f"data/processed/relations/{pattern} (hay {len(paths)}). La copia independiente "
            "de cada anotador debe llamarse <serie>.candidates.<iniciales>.csv, según la "
            "sección 6 del manual de anotación.[/bold red]"
        )
        raise typer.Exit(code=1)
    if len(paths) > 2:
        console.print(
            f"[yellow]Se encontraron {len(paths)} archivos de anotadores; se usan los dos "
            f"primeros ({paths[0].name}, {paths[1].name}): el kappa de Cohen es de a pares."
            "[/yellow]"
        )

    try:
        result = compute_series_agreement(paths)
    except AgreementInputError as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc

    out_path = TABLES_DIR / f"{series}.agreement.csv"
    write_agreement_csv(result, out_path)

    console.print(
        f"[bold]Serie {series}[/bold]: {result.annotator_a} vs {result.annotator_b} "
        f"({result.n_items} ítems pareados)."
    )
    console.print(
        f"  kappa de existencia: {result.existence_kappa:.3f} "
        f"({len(result.existence_disagreements)} desacuerdos)"
    )
    if result.type_kappa is not None:
        console.print(
            f"  kappa de tipo:      {result.type_kappa:.3f} "
            f"({len(result.type_disagreements)} desacuerdos, sobre "
            f"{result.n_type_items} pares que ambos anotadores marcaron como vínculo existente)"
        )
    else:
        console.print(
            "  kappa de tipo:      n/d (ningún par fue marcado como vínculo existente por "
            "ambos anotadores)"
        )
    console.print(
        f"  kappa de dirección: {result.direction_kappa:.3f} "
        f"({len(result.direction_disagreements)} desacuerdos)"
    )
    for axis, disagreements in (
        ("existencia", result.existence_disagreements),
        ("tipo", result.type_disagreements),
        ("dirección", result.direction_disagreements),
    ):
        if disagreements:
            console.print(f"  desacuerdos de {axis} (por adjudicar): {', '.join(disagreements)}")

    console.print(f"Escrito: {out_path}")


@gold_app.command("evidence", hidden=True)
def gold_evidence(
    meeting: Annotated[
        str | None, typer.Option("--meeting", help="Reunión, p. ej. ES2015a.")
    ] = None,
    term: Annotated[str | None, typer.Option("--term", help="Palabra o frase a buscar.")] = None,
) -> None:
    """Nombre anterior de `afg gold evidencia`, que ahora cubre también este uso."""
    console.print(
        "[dim]Este comando se llama ahora `uv run afg gold evidencia`; se ejecuta ese.[/dim]"
    )
    gold_evidencia(meeting=meeting, term=term, turns=None, decision=None)


@gold_app.command("evidencia", rich_help_panel=_PANEL_ANNOTATORS)
def gold_evidencia(
    meeting: Annotated[
        str | None, typer.Option("--meeting", help="Reunión de AMI, p. ej. ES2015a.")
    ] = None,
    term: Annotated[
        str | None,
        typer.Option(
            "--term", help="Palabra o frase a buscar en la reunión (sin distinguir mayúsculas)."
        ),
    ] = None,
    turns: Annotated[
        str | None,
        typer.Option("--turnos", help="Turno o rango de turnos de esa reunión, p. ej. 40 o 40-46."),
    ] = None,
    decision: Annotated[
        str | None,
        typer.Option(
            "--decision",
            help="Decisión de la referencia (p. ej. ES2015a.d01): su evidencia lista para pegar.",
        ),
    ] = None,
) -> None:
    """Busca en la transcripción de una reunión (Tarea A y banco de preguntas).

    \b
    Cuándo usarlo:
    1. Tarea A, si `evidence_text` no alcanza: busca una palabra con su
       contexto. Ejemplo: --meeting ES2015a --term "remote" (con
       --turnos 40-46 para ver un tramo).
    2. Banco de preguntas, para llenar `reference_evidence`: cada turno
       trae quién habló, el texto y el valor para pegar en la celda.
       Si la decisión ya está en la referencia, --decision ES2015a.d01 lo da
       directo.

    Necesita las transcripciones: `uv run afg gold setup`.
    """
    from afg.annotation.evidence_lookup import (
        EvidenceLookupError,
        find_turns,
        format_evidence,
        parse_turn_range,
    )

    try:
        if decision:
            _evidencia_por_decision(decision)
            return
        if not meeting or not (term or turns):
            console.print(
                "[bold red]Indica una forma de búsqueda:[/bold red] `--decision ES2015a.d01`, o "
                '`--meeting ES2015a` con `--term "palabra"` y/o `--turnos 40-46`.'
            )
            raise typer.Exit(code=1)
        found = find_turns(
            meeting,
            term=term,
            turn_range=parse_turn_range(turns) if turns else None,
            transcripts_dir=TRANSCRIPTS_DIR,
        )
    except EvidenceLookupError as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc

    if not found:
        what = f"{term!r}" if term else f"los turnos {turns}"
        console.print(f"[yellow]No hay turnos de {meeting} con {what}.[/yellow]")
        raise typer.Exit(code=1)

    console.print(f"[bold]{len(found)} turno(s) de {meeting}:[/bold]")
    for turn in found:
        _print_turn(turn)
        console.print(
            f"  para pegar: {format_evidence(meeting, [turn])}", markup=False, soft_wrap=True
        )
    if len(found) > 1:
        console.print("\n[bold]Todos los turnos juntos:[/bold]")
        console.print(f"  {format_evidence(meeting, found)}", markup=False, soft_wrap=True)
    console.print(
        "\nEn la celda `reference_evidence` de una pregunta se pega solo lo que respalda la "
        "respuesta; varias reuniones se separan con `|`.",
        markup=False,
    )


def _print_turn(turn: FrozenTurn, only: Collection[str] | None = None) -> None:
    console.print(f"\n[bold]turno {turn.turn_index}[/bold] ({turn.role})")
    console.print(f"  {turn.text}", markup=False, soft_wrap=True)
    shown = [a for a in turn.dialogue_act_ids if only is None or a in only]
    console.print(f"  actos: {'; '.join(shown)}", markup=False, soft_wrap=True)


def _evidencia_por_decision(decision: str) -> None:
    from afg.annotation.evidence_lookup import (
        EvidenceLookupError,
        format_evidence,
        turns_with_acts,
    )
    from afg.annotation.goldset import summlink_dialogue_act_ids
    from afg.evaluation.reference import (
        DecisionNotFoundError,
        NotAdjudicatedError,
        adjudicated_decision_evidence,
        resolve_reference,
    )

    meeting_id, _, _ = decision.partition(".")
    series = meeting_id[:-1]
    try:
        path = resolve_reference(series, GOLD_DECISIONS_DIR).path
    except FileNotFoundError:
        console.print(
            f"[bold red]La serie {series} aún no tiene referencia de decisiones: ni "
            f"`{series}.decisions.adjudicated.csv` ni un único `{series}.decisions.<ini>.csv` "
            f"en {_short(GOLD_DECISIONS_DIR)}.[/bold red] Mientras tanto busca en la "
            f'transcripción: `uv run afg gold evidencia --meeting {meeting_id} --term "palabra"`.'
        )
        raise typer.Exit(code=1) from None
    except NotAdjudicatedError as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    if not (AMI_DIR.exists() and TRANSCRIPTS_DIR.exists()):
        console.print(
            "[bold red]Falta el corpus o las transcripciones.[/bold red] "
            "Corre `uv run afg gold setup`."
        )
        raise typer.Exit(code=1)
    try:
        acts = summlink_dialogue_act_ids(AMI_DIR, meeting_id)
        info = adjudicated_decision_evidence(
            path, decision, sentence_acts=acts, transcripts_dir=TRANSCRIPTS_DIR
        )
        if info.final_status != "decision":
            console.print(
                f"[bold red]{decision} quedó en la referencia como `{info.final_status}`, no como "
                "decisión:[/bold red] no sirve de base para una pregunta."
            )
            raise typer.Exit(code=1)
        if not info.act_ids:
            console.print(
                f"[bold red]No se encontró evidencia automática para {decision}.[/bold red] "
                f"Búscala a mano: `uv run afg gold evidencia --meeting {meeting_id} --term "
                '"palabra"`.'
            )
            raise typer.Exit(code=1)
        found = turns_with_acts(meeting_id, info.act_ids, transcripts_dir=TRANSCRIPTS_DIR)
    except (EvidenceLookupError, DecisionNotFoundError, NotAdjudicatedError, ValueError) as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc

    console.print(f"[bold]{decision}[/bold]: {info.final_object} — {info.final_content}")
    console.print(f"Evidencia en {len(found)} turno(s) de {meeting_id}:")
    for turn in found:
        _print_turn(turn, set(info.act_ids))
    console.print("\n[bold]Para pegar en `reference_evidence`:[/bold]")
    console.print(
        f"  {format_evidence(meeting_id, found, only=info.act_ids)}", markup=False, soft_wrap=True
    )
    console.print(
        "\nRevisa que los turnos de arriba respalden de verdad tu respuesta de referencia; "
        "si sobra alguno, quita sus ids de la celda.",
        markup=False,
    )


def _decisions_for_series_or_exit(ami_root: Path, series: str) -> list[Decision]:
    if not ami_root.exists():
        console.print(
            f"[bold red]No se encontró el corpus AMI en {ami_root}. "
            "Ejecuta primero `uv run afg corpus download`.[/bold red]"
        )
        raise typer.Exit(code=1)

    decisions = decisions_from_abstractive(ami_root, series)
    if not decisions:
        console.print(
            f"[bold red]No se encontraron oraciones DECISIONS del resumen abstractivo para "
            f"la serie {series!r} en {ami_root}. Revisa el identificador de la serie "
            "(p. ej. 'IS1004') y que el corpus se haya extraído bien.[/bold red]"
        )
        raise typer.Exit(code=1)
    return decisions


@gold_app.command("candidates", rich_help_panel=_PANEL_MAINTENANCE)
def gold_candidates(
    series: str = typer.Option(..., "--series", help="Serie de AMI, p. ej. IS1004."),
    threshold: float = typer.Option(
        0.30,
        "--threshold",
        help="Umbral de bloqueo por coeficiente de solapamiento (manual de la tesis, sección 4).",
    ),
    min_overlap: int = typer.Option(
        2,
        "--min-overlap",
        help="Mínimo absoluto de palabras compartidas (|A & B|), junto con --threshold.",
    ),
    force: bool = typer.Option(
        False,
        "--force",
        help="Regenera aunque haya anotación cargada en los archivos derivados de la serie. "
        "Desalinea `afg gold validate` para todo el mundo.",
    ),
) -> None:
    """(Mantenedor) Genera el archivo base de la Tarea B: pares candidatos entre reuniones.

    Provisional: los candidatos salen de las oraciones DECISIONS del resumen
    abstractivo (``afg.annotation.blocking.decisions_from_abstractive``),
    todavía no de las decisiones normalizadas del conjunto de referencia.
    Escribe ``data/processed/relations/<serie>.candidates.csv``. Se niega a
    correr si algún ``<serie>.decisions.<iniciales>.csv`` o
    ``<serie>.candidates.<iniciales>.csv`` derivado ya tiene anotación,
    salvo con ``--force``.
    """
    _refuse_or_warn_if_series_annotated(series, force=force)

    settings = get_settings()
    ami_root = settings.ami_root or AMI_DIR
    decisions = _decisions_for_series_or_exit(ami_root, series)

    total_pairs = len(chronological_candidate_pairs(decisions))
    candidates = generate_candidates(decisions, threshold=threshold, min_overlap_tokens=min_overlap)
    out_path = GOLD_RELATIONS_DIR / f"{series}.candidates.csv"
    write_candidate_pairs_csv(candidates, out_path)

    pct = (len(candidates) / total_pairs * 100) if total_pairs else 0.0
    console.print(
        f"Serie {series}: {total_pairs} pares considerados, {len(candidates)} candidatos "
        f"seleccionados ({pct:.1f} %) con threshold={threshold:.2f}, min_overlap={min_overlap}, "
        f"blocker_version={BLOCKER_VERSION}."
    )
    console.print(f"Escrito: {out_path}")


@gold_app.command("recall-sample", rich_help_panel=_PANEL_MAINTENANCE)
def gold_recall_sample(
    series: str = typer.Option(..., "--series", help="Serie de AMI, p. ej. IS1004."),
    n: int = typer.Option(50, "--n", help="Cantidad de pares rechazados a muestrear."),
    seed: int = typer.Option(42, "--seed", help="Semilla para que la muestra sea reproducible."),
    threshold: float = typer.Option(
        0.30,
        "--threshold",
        help="Umbral de bloqueo por coeficiente de solapamiento (manual de la tesis, sección 4).",
    ),
    min_overlap: int = typer.Option(
        2,
        "--min-overlap",
        help="Mínimo absoluto de palabras compartidas (|A & B|), junto con --threshold.",
    ),
    force: bool = typer.Option(
        False,
        "--force",
        help="Sobrescribe una muestra existente. Invalida la anotación hecha sobre ella.",
    ),
) -> None:
    """(Mantenedor) Muestrea pares rechazados para la Tarea C (recall del bloqueador).

    Provisional: la muestra sale de las oraciones DECISIONS del resumen
    abstractivo, con la misma salvedad que ``afg gold candidates``. Escribe
    ``data/processed/relations/<serie>.recall-sample.csv``.

    Se niega a sobrescribir una muestra existente salvo con ``--force``: la
    muestra se saca una sola vez con semilla fija, y una regenerada tras ver
    resultados deja de ser una estimación válida
    (docs/anotacion/asignacion/tareas-jss.md, sección 5).
    """
    out_path = GOLD_RELATIONS_DIR / f"{series}.recall-sample.csv"
    if out_path.exists() and not force:
        console.print(
            f"[bold red]{out_path} ya existe y no se sobrescribe.[/bold red] La muestra de "
            "recall se genera una sola vez; regenerarla invalida la Tarea C. Si de verdad "
            "hay que reemplazarla, lo decide quien adjudica y se corre con --force."
        )
        raise typer.Exit(code=1)

    settings = get_settings()
    ami_root = settings.ami_root or AMI_DIR
    decisions = _decisions_for_series_or_exit(ami_root, series)

    sample = sample_rejected(
        decisions, n=n, seed=seed, threshold=threshold, min_overlap_tokens=min_overlap
    )
    write_candidate_pairs_csv(sample, out_path)

    console.print(
        f"Serie {series}: muestra de {len(sample)} pares rechazados (semilla={seed}), "
        f"threshold={threshold:.2f}, min_overlap={min_overlap}, "
        f"blocker_version={BLOCKER_VERSION}."
    )
    console.print(f"Escrito: {out_path}")


# --- gold: per-annotator workspace (docs/anotacion/asignacion/) -----------------------------
#
# These six commands exist so an annotator never copies, renames, or remembers anything.
# All the logic lives in afg.annotation.workspace (and, for `setup`, its sibling module
# afg.annotation.setup); this layer only parses options, prints Spanish, and picks an exit
# code.


def _plan_or_exit() -> AnnotationPlan:
    from afg.annotation.workspace import load_annotation_plan

    try:
        return load_annotation_plan()
    except FileNotFoundError as exc:
        console.print(f"[bold red]No se encontró config/annotation.toml. {exc}[/bold red]")
        raise typer.Exit(code=1) from exc


def _workspace_paths() -> WorkspacePaths:
    from afg.annotation.workspace import WorkspacePaths

    return WorkspacePaths(
        decisions_dir=GOLD_DECISIONS_DIR,
        relations_dir=GOLD_RELATIONS_DIR,
        questions_dir=QUESTIONS_DIR,
    )


def _short(path: Path) -> str:
    """Path relative to the repository root, so a list of 21 files stays readable."""
    try:
        return str(path.relative_to(PROJECT_ROOT))
    except ValueError:
        return str(path)


@gold_app.command("setup", rich_help_panel=_PANEL_ANNOTATORS)
def gold_setup(
    annotator: str = typer.Option(..., "--annotator", help="Iniciales del anotador, p. ej. gv."),
    yes: bool = typer.Option(
        False, "--yes", help="Salta la confirmación de la licencia del corpus (paso 1)."
    ),
) -> None:
    """De un clon nuevo a "abre este archivo y empieza", en un solo comando.

    Corre, en orden, saltando lo que ya esté hecho: descarga el corpus AMI (pide
    confirmación explícita de la licencia CC BY 4.0 y del tamaño de la descarga, salvo
    que pases --yes), genera las 171 transcripciones y prepara tu espacio de trabajo.
    Nunca usa --force, así que jamás borra anotación ya hecha. Termina diciendo
    exactamente qué archivo abrir primero.
    """
    from afg.annotation.progress import NextKind
    from afg.annotation.setup import CorpusDownloadDeclinedError, run_setup
    from afg.annotation.workspace import UnknownAnnotatorError

    plan = _plan_or_exit()

    def confirm_corpus_download() -> bool:
        _print_corpus_licence()
        if yes:
            return True
        return typer.confirm("¿Descargar el corpus ahora?")

    try:
        outcome = run_setup(
            plan,
            annotator,
            paths=_workspace_paths(),
            ami_root=AMI_DIR,
            transcripts_dir=TRANSCRIPTS_DIR,
            manifest_dir=TABLES_DIR,
            confirm_corpus_download=confirm_corpus_download,
            download=download_annotations,
            render=render_meetings,
            discover=discover_meeting_ids,
        )
    except UnknownAnnotatorError as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    except CorpusDownloadDeclinedError as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    except DownloadError as exc:
        console.print(f"[bold red]La descarga falló:[/bold red] {exc}")
        raise typer.Exit(code=1) from exc

    # --- 1/3 corpus ---
    if outcome.corpus_already_present:
        console.print(f"[green]1/3 El corpus ya está en {_short(AMI_DIR)}: se salta.[/green]")
    else:
        result = outcome.corpus_download
        assert result is not None  # not present -> confirmed -> downloaded, or we'd have raised
        console.print(
            f"[bold]1/3 Corpus descargado[/bold]: {result.bytes_downloaded} bytes en "
            f"{_short(result.extracted_to)}."
        )

    # --- 2/3 transcripts ---
    if outcome.transcripts_already_rendered:
        console.print(
            f"[green]2/3 Las transcripciones ya están en {_short(TRANSCRIPTS_DIR)}: "
            "se salta.[/green]"
        )
    else:
        render_result = outcome.transcripts_render
        assert render_result is not None
        console.print(
            f"[bold]2/3 {len(render_result.meeting_ids)} transcripción(es) generadas[/bold] "
            f"en {_short(TRANSCRIPTS_DIR)}."
        )

    # --- 3/3 workspace ---
    prep = outcome.prepare
    if outcome.is_maintainer:
        person = plan.annotator(annotator)
        console.print(
            f"[yellow]3/3 {person.name} (`{annotator}`) no anota ninguna serie: "
            "adjudica.[/yellow]\n"
            "Por diseño, quien adjudica no anota (CONTRIBUTING.md §1). Lo que sí te toca:\n"
            "  uv run afg gold status\n"
            "  uv run afg gold adjudicate --series <ID>   (tras cada serie doble)"
        )
        return

    if prep.created:
        console.print(f"[bold]3/3 Creados {len(prep.created)} archivo(s):[/bold]")
        for workspace_file in prep.created:
            console.print(f"  fase {workspace_file.phase}  {_short(workspace_file.target)}")
    if prep.skipped_annotated:
        console.print(
            f"[yellow]3/3 Respetados {len(prep.skipped_annotated)} archivo(s) que ya "
            "tienen trabajo hecho (no se tocaron):[/yellow]"
        )
        for workspace_file in prep.skipped_annotated:
            console.print(f"  {_short(workspace_file.target)}")
    if prep.missing_sources:
        console.print(
            "[bold red]3/3 Faltan archivos base; esas series no se prepararon:[/bold red]"
        )
        for workspace_file in prep.missing_sources:
            command = (
                "build" if workspace_file.kind.value == "decisions" else workspace_file.kind.value
            )
            console.print(
                f"  {_short(workspace_file.source)}  ->  uv run afg gold {command} "
                f"--series {workspace_file.series_id}"
            )

    if not prep.created and not prep.skipped_annotated and not prep.not_open:
        console.print("[bold red]No se creó ningún archivo.[/bold red]")
        raise typer.Exit(code=1)

    if prep.not_open:
        waiting = dict.fromkeys(f.series_id for f in prep.not_open)
        console.print(
            f"[dim]Series aún no abiertas: {', '.join(waiting)}. No se crearon archivos de "
            f"ellas; {plan.adjudicator} avisa cuándo toca cada una.[/dim]"
        )

    status = outcome.status
    assert status is not None  # only the maintainer has none, and returned above
    if status.bank_gate is not None:
        console.print(f"[dim]{status.bank_gate}[/dim]")
    action = status.next_action
    console.print("\n[bold]Qué hacer ahora.[/bold]")
    if action.kind is NextKind.ANNOTATE and action.target and action.partner:
        console.print(
            f"  1. Lee la transcripción de la serie {action.series_id} (fase {action.phase}) en "
            f"{_short(TRANSCRIPTS_DIR)}/{action.series_id}*.md antes de llenar una sola "
            "fila -- anotar solo desde el resumen es el error que más cuesta corregir.\n"
            f"  2. Abre {_short(action.target)} y llena las columnas humanas (luego "
            f"{_short(action.partner)} para la otra tarea de la misma serie).\n"
            f"  3. Cuando cierres esa serie: uv run afg gold validate --annotator {annotator} "
            f"--series {action.series_id}\n"
            "  4. Sin errores -> abre el PR de esa serie (una serie por PR).",
            markup=False,
            soft_wrap=True,
        )
    else:
        console.print(f"  {action.message}", markup=False, soft_wrap=True)
    console.print(
        f"\nPara ver tu avance en cualquier momento: uv run afg gold status --annotator {annotator}"
    )


@gold_app.command("prepare", rich_help_panel=_PANEL_ANNOTATORS)
def gold_prepare(
    annotator: str = typer.Option(..., "--annotator", help="Iniciales del anotador, p. ej. gv."),
    force: bool = typer.Option(
        False,
        "--force",
        help="Regenera incluso los archivos que ya tienen anotación. DESTRUYE trabajo.",
    ),
) -> None:
    """Crea los archivos que esta persona debe llenar, ya con el nombre correcto.

    Columnas de máquina puestas, columnas humanas vacías, un archivo por serie asignada
    según config/annotation.toml. Nunca sobrescribe un archivo que ya tenga anotación:
    volver a correr este comando después de un día de trabajo es inofensivo.
    """
    from afg.annotation.workspace import UnknownAnnotatorError, prepare_annotator_workspace

    plan = _plan_or_exit()
    try:
        outcome = prepare_annotator_workspace(
            plan, annotator, paths=_workspace_paths(), force=force
        )
    except UnknownAnnotatorError as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc

    if outcome.is_maintainer:
        person = plan.annotator(annotator)
        console.print(
            f"[yellow]{person.name} (`{annotator}`) no anota ninguna serie: adjudica.[/yellow]\n"
            "Por diseño, quien adjudica no anota (CONTRIBUTING.md §1). Lo que sí te toca:\n"
            "  uv run afg gold adjudicate --series <ID>   (tras cada serie doble)"
        )
        return

    if outcome.created:
        console.print(f"[bold]Creados {len(outcome.created)} archivos:[/bold]")
        for workspace_file in outcome.created:
            console.print(f"  fase {workspace_file.phase}  {_short(workspace_file.target)}")
    if outcome.overwritten:
        console.print(
            f"[bold red]Sobrescritos {len(outcome.overwritten)} archivos que TENÍAN "
            "anotación (--force):[/bold red]"
        )
        for workspace_file in outcome.overwritten:
            console.print(f"  {_short(workspace_file.target)}")
    if outcome.skipped_annotated:
        console.print(
            f"[yellow]Respetados {len(outcome.skipped_annotated)} archivos que ya tienen "
            "trabajo hecho (no se tocaron):[/yellow]"
        )
        for workspace_file in outcome.skipped_annotated:
            console.print(f"  {_short(workspace_file.target)}")
    if outcome.missing_sources:
        console.print("[bold red]Faltan archivos base; esas series no se prepararon:[/bold red]")
        for workspace_file in outcome.missing_sources:
            command = (
                "build" if workspace_file.kind.value == "decisions" else workspace_file.kind.value
            )
            console.print(
                f"  {_short(workspace_file.source)}  ->  uv run afg gold {command} "
                f"--series {workspace_file.series_id}"
            )

    if outcome.not_open:
        waiting = dict.fromkeys(f.series_id for f in outcome.not_open)
        console.print(
            f"[dim]Series aún no abiertas: {', '.join(waiting)}. No se crean archivos de "
            f"series que {plan.adjudicator} no ha abierto.[/dim]"
        )

    if (
        not outcome.created
        and not outcome.overwritten
        and not outcome.skipped_annotated
        and not outcome.not_open
    ):
        console.print("[yellow]No se creó ningún archivo.[/yellow]")
        raise typer.Exit(code=1)

    console.print(
        "\n[bold]Qué sigue.[/bold] Llena solo las columnas humanas; las de máquina no se "
        "tocan (`afg gold validate` lo verifica).\n"
        "  1. Trabaja las series en el orden en que aparecen arriba: fase 1, luego 2, luego 3.\n"
        f"  2. Al cerrar una serie: uv run afg gold validate --annotator {annotator} "
        "--series <ID>\n"
        "  3. Si sale sin errores, abre el PR de esa serie (una serie por PR)."
    )


@gold_app.command("validate", rich_help_panel=_PANEL_ANNOTATORS)
def gold_validate(
    annotator: str = typer.Option(..., "--annotator", help="Iniciales del anotador, p. ej. gv."),
    series: str | None = typer.Option(
        None, "--series", help="Valida solo esta serie en lugar de todas las asignadas."
    ),
) -> None:
    """Verifica el trabajo de una persona antes de abrir el pull request.

    Tres controles por archivo: los valores de conjunto cerrado son legales, ninguna fila
    quedó a medio llenar, y las columnas de máquina siguen idénticas al archivo base. Una
    serie sin preparar no cuenta como error de contenido -- se marca `sin preparar`, no
    `errores` -- pero de todos modos sale con código distinto de cero: no se puede abrir un
    PR para archivos que no existen. La Tarea C (muestra de recall) se entrega en un PR
    aparte: si su archivo aún no existe se informa como `pendiente`, sin fallar.
    """
    from afg.annotation.workspace import IssueKind, UnknownAnnotatorError, validate_annotator

    plan = _plan_or_exit()
    try:
        report = validate_annotator(plan, annotator, paths=_workspace_paths(), series=series)
    except (UnknownAnnotatorError, ValueError) as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc

    person = plan.annotator(annotator)
    console.print(f"[bold]{person.name} (`{annotator}`)[/bold]")
    for progress in report.series:
        if progress.ok:
            mark = "[green]ok[/green]"
        elif progress.not_started:
            mark = "[dim]sin preparar[/dim]"
        else:
            mark = "[bold red]errores[/bold red]"
        console.print(
            f"  {progress.series_id}: {progress.decisions_filled}/"
            f"{progress.decisions_total} decisiones, {progress.candidates_filled}/"
            f"{progress.candidates_total} candidatos  (fase {progress.phase})  {mark}"
        )
        if progress.recall_pending:
            console.print(
                f"  [dim]{progress.series_id} Tarea C: pendiente (se entrega en un PR aparte)[/dim]"
            )

    if report.ok:
        console.print(
            "\n[green]Sin errores.[/green] Recuerda que 0/N no es un error: es trabajo por hacer."
        )
        return

    real_issues = [issue for issue in report.issues if issue.kind is not IssueKind.MISSING_FILE]
    not_started = [progress for progress in report.series if progress.not_started]

    if real_issues:
        console.print(f"\n[bold red]{len(real_issues)} problema(s):[/bold red]")
        for issue in real_issues:
            console.print(f"  - {issue.message}")
    if not_started:
        console.print(
            f"\n[dim]{len(not_started)} serie(s) sin preparar.[/dim] Ejecuta "
            f"`uv run afg gold prepare --annotator {annotator}` para crear tus archivos."
        )
    raise typer.Exit(code=1)


@gold_app.command("status", rich_help_panel=_PANEL_ANNOTATORS)
def gold_status(
    annotator: str | None = typer.Option(
        None, "--annotator", help="Muestra solo las series de esta persona, p. ej. gv."
    ),
) -> None:
    """Avance por persona y serie, y qué hacer a continuación.

    Cada serie está en uno de estos estados: `pendiente (aún no)` (el mantenedor todavía no
    la abre), `sin preparar` (abierta pero sin archivos), `por empezar`, `en curso`,
    `con errores`, `lista para entregar` (todo lleno y válido), `entregada` (además, sus
    archivos ya están en `main` sin cambios) o `adjudicada` (cerrada). Con
    `--annotator`, muestra solo la fila de esa persona, la Tarea C y el banco de preguntas
    si le tocan, y termina con una línea `Siguiente:` con lo único que toca hacer ahora.
    """
    from rich import box
    from rich.table import Table

    from afg.annotation.progress import SeriesState, annotator_status
    from afg.annotation.workspace import UnknownAnnotatorError

    plan = _plan_or_exit()
    paths = _workspace_paths()

    if annotator is not None:
        try:
            plan.annotator(annotator)
        except UnknownAnnotatorError as exc:
            console.print(f"[bold red]{exc}[/bold red]")
            raise typer.Exit(code=1) from exc

    table = Table(title="Anotación OE1 — avance por persona y serie", box=box.SIMPLE_HEAD)
    table.add_column("Anotador", no_wrap=True)
    table.add_column("Serie", no_wrap=True)
    table.add_column("Fase", justify="right")
    table.add_column("Estado", no_wrap=True)
    table.add_column("Tarea A", justify="right")
    table.add_column("Tarea B", justify="right")

    colors = {
        SeriesState.NOT_YET: "dim",
        SeriesState.NOT_PREPARED: "dim",
        SeriesState.TO_START: "yellow",
        SeriesState.IN_PROGRESS: "yellow",
        SeriesState.ERRORS: "bold red",
        SeriesState.READY: "green",
        SeriesState.DELIVERED: "green",
        SeriesState.ADJUDICATED: "green",
    }
    notes: list[str] = []
    statuses = []
    for person in plan.annotators:
        if not person.annotates:
            continue
        if annotator is not None and person.initials != annotator:
            continue
        try:
            status = annotator_status(plan, person.initials, paths=paths)
        except ValueError as exc:
            console.print(f"[bold red]{exc}[/bold red]")
            raise typer.Exit(code=1) from exc
        statuses.append(status)
        for item in status.series:
            label = item.state.value
            if item.state is SeriesState.ERRORS:
                label = f"{item.issue_count} error(es)"
            started = item.state not in (SeriesState.NOT_YET, SeriesState.NOT_PREPARED)
            table.add_row(
                f"{person.initials} ({person.github})",
                item.series_id,
                str(item.phase),
                f"[{colors[item.state]}]{label}[/{colors[item.state]}]",
                f"{item.decisions_filled}/{item.decisions_total}" if started else "—",
                f"{item.candidates_filled}/{item.candidates_total}" if started else "—",
            )
            if item.parts:
                notes.append(
                    f"{item.series_id}: {item.decisions_total} filas ({item.originals} "
                    f"originales + {item.parts} partes de compuestas)"
                )

    if not statuses:
        console.print("[yellow]No hay ninguna serie asignada en config/annotation.toml.[/yellow]")
        raise typer.Exit(code=1)

    console.print(table)
    for note in notes:
        console.print(f"  {note}", markup=False, soft_wrap=True)

    if annotator is None:
        console.print(
            f"Adjudica `{plan.adjudicator}`. Banco de preguntas: lo escribe "
            f"`{plan.question_bank.author}`, lo valida `{plan.question_bank.validator}`. "
            f"Muestra de recall (Tarea C): `{plan.recall_sample.owner}` sobre "
            f"{', '.join(plan.recall_sample.series_ids)}."
        )
        return

    status = statuses[0]
    for rec in status.recall:
        progress = f" {rec.filled}/{rec.total}" if rec.total else ""
        console.print(
            f"Tarea C (muestra de recall) {rec.series_id}: {rec.state.value}{progress}",
            markup=False,
        )
    if status.bank_gate is not None:
        console.print(status.bank_gate, markup=False, soft_wrap=True)
    if status.bank is not None:
        bank = status.bank
        per_stratum = ", ".join(
            f"{s.stratum.value} {s.written}/{s.minimum}"
            + (f" (hasta {s.rows})" if s.rows > s.minimum else "")
            for s in bank.strata
        )
        console.print(
            f"Banco de preguntas (escritas/mínimo por estrato): {per_stratum}; "
            f"validadas {bank.validated} de {bank.written} escritas.",
            markup=False,
            soft_wrap=True,
        )
        console.print(
            "E3 depende de relaciones ya adjudicadas: la mayoría llegará con la Fase 3.",
            markup=False,
        )
    console.print(f"Siguiente: {status.next_action.message}", markup=False, soft_wrap=True)


@gold_app.command("adjudicate", rich_help_panel=_PANEL_MAINTENANCE)
def gold_adjudicate(
    series: str = typer.Option(..., "--series", help="Serie de doble anotación, p. ej. ES2015."),
    force: bool = typer.Option(
        False, "--force", help="Regenera aunque los CSV ya tengan veredictos escritos."
    ),
) -> None:
    """(Mantenedor) Escribe los dos CSV de adjudicación de una serie, lado a lado.

    Genera `<serie>.decisions.adjudicated.csv` (una fila por decisión base) y
    `<serie>.candidates.adjudicated.csv` (una fila por par). Cada archivo trae las columnas
    de los dos anotadores, `acuerdo` (`si`/`no`) y las columnas del veredicto final. Solo
    donde los dos coinciden se prellena el veredicto; donde discrepan, lo decide el
    adjudicador.
    """
    from afg.annotation.adjudication import write_adjudication_csvs
    from afg.annotation.agreement import AgreementInputError

    plan = _plan_or_exit()
    try:
        decisions_path, candidates_path = write_adjudication_csvs(
            plan, series, paths=_workspace_paths(), force=force
        )
    except (FileExistsError, FileNotFoundError, AgreementInputError) as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc

    console.print(f"Escrito {_short(decisions_path)}")
    console.print(f"Escrito {_short(candidates_path)}")
    console.print(
        "Donde `acuerdo` es `no`, el adjudicador llena `final_*` y `razon` (y su "
        "iniciales en `adjudicator`). Si una fila resulta `compuesta`, agrega debajo sus "
        "filas hijas `<id>-1`, `<id>-2`, ... con `final_*` cada una.\n"
        f"Luego corre: uv run afg gold validate-adjudication --series {series}\n"
        f"Y los kappas: uv run afg gold agreement --series {series}"
    )


@gold_app.command("validate-adjudication", rich_help_panel=_PANEL_MAINTENANCE)
def gold_validate_adjudication(
    series: str = typer.Option(..., "--series", help="Serie de doble anotación, p. ej. ES2015."),
) -> None:
    """(Mantenedor) Verifica que el adjudicador terminó los dos CSV de adjudicación de una serie.

    Cada fila necesita un `final_*` legal, `razon` donde hubo desacuerdo o `sin_soporte`,
    y `adjudicator`; una fila `compuesta` necesita al menos dos filas hijas consecutivas.
    Sale con código distinto de cero si queda algo pendiente.
    """
    from afg.annotation.adjudication import validate_adjudication

    issues = validate_adjudication(series, paths=_workspace_paths())
    if not issues:
        console.print(f"[green]Sin errores.[/green] La adjudicación de {series} está completa.")
        return

    console.print(f"[bold red]{len(issues)} problema(s) en la adjudicación de {series}:[/bold red]")
    for issue in issues:
        console.print(f"  - {issue.message}")
    raise typer.Exit(code=1)


@gold_app.command("translation-template", rich_help_panel=_PANEL_MAINTENANCE)
def gold_translation_template(
    series: str = typer.Option(
        ...,
        "--series",
        help="Serie con referencia (adjudicada o de un solo anotador), p. ej. IS1004.",
    ),
    force: bool = typer.Option(
        False, "--force", help="Regenera aunque el archivo ya exista (borra la traducción)."
    ),
) -> None:
    """(Mantenedor) Crea la plantilla de traducción al inglés de la referencia de una serie.

    Escribe `<serie>.reference-en.csv` con una fila por decisión de la referencia, el español
    copiado y `object_en`/`content_en` vacíos. La referencia es `<serie>.decisions.adjudicated.csv`
    o, si la serie tiene un solo anotador, su único `<serie>.decisions.<ini>.csv`. La traducción
    es automática y no es una etiqueta: el español de la referencia sigue siendo la verdad. Ver
    docs/anotacion/traduccion-referencia.md.
    """
    from afg.evaluation.translation import write_translation_template

    try:
        path = write_translation_template(series, decisions_dir=GOLD_DECISIONS_DIR, force=force)
    except (FileExistsError, FileNotFoundError, NotAdjudicatedError) as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    console.print(f"Escrito {_short(path)}")
    console.print(
        "Llena `object_en` y `content_en` de cada fila (sin tocar el español) y luego corre: "
        f"uv run afg gold validate-translation --series {series}"
    )


@gold_app.command("validate-translation", rich_help_panel=_PANEL_MAINTENANCE)
def gold_validate_translation(
    series: str = typer.Option(
        ...,
        "--series",
        help="Serie con referencia (adjudicada o de un solo anotador), p. ej. IS1004.",
    ),
) -> None:
    """(Mantenedor) Verifica que la traducción de la referencia está completa y vigente.

    Cada decisión de la referencia necesita exactamente una fila con `object_en` y
    `content_en` llenos, el español igual al adjudicado actual (si no, está desactualizada)
    y un `translation_method` permitido. Lee la misma referencia que `translation-template`
    (adjudicada o de un solo anotador). Sale con código distinto de cero si algo falla.
    """
    from afg.evaluation.translation import validate_translation

    try:
        issues = validate_translation(series, decisions_dir=GOLD_DECISIONS_DIR)
    except (FileNotFoundError, NotAdjudicatedError) as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    if not issues:
        console.print(f"[green]Sin errores.[/green] La traducción de {series} está completa.")
        return
    console.print(f"[bold red]{len(issues)} problema(s) en la traducción de {series}:[/bold red]")
    for issue in issues:
        console.print(f"  - {issue}", markup=False, soft_wrap=True)
    raise typer.Exit(code=1)


@gold_app.command("questions-init", rich_help_panel=_PANEL_MAINTENANCE)
def gold_questions_init(
    force: bool = typer.Option(
        False, "--force", help="Regenera aunque el banco ya tenga preguntas escritas."
    ),
) -> None:
    """(Mantenedor) Crea el banco de preguntas: filas numeradas y vacías (25 por estrato, 40 en E3).

    Quien escribe el banco llena texto en filas que ya existen: nunca inventa un id ni
    escribe un estrato, que es lo que hacía que un estrato corto se descubriera contando
    al final.
    """
    from afg.annotation.workspace import QuestionBankNotEmptyError, write_question_bank_template

    plan = _plan_or_exit()
    bank = plan.question_bank
    out_path = _workspace_paths().question_bank
    try:
        write_question_bank_template(
            out_path,
            total=bank.total_questions,
            per_stratum=bank.questions_per_stratum,
            rows_per_stratum={s: bank.rows_for(s) for s in QuestionStratum},
            author=bank.author,
            force=force,
        )
    except QuestionBankNotEmptyError as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc

    console.print(
        f"Escrito {_short(out_path)}: {bank.total_questions} filas, "
        f"{bank.questions_per_stratum} por estrato (E1, E2, E3, E4), salvo "
        + ", ".join(
            f"{s.value} con {bank.rows_for(s)}"
            for s in QuestionStratum
            if bank.rows_for(s) != bank.questions_per_stratum
        )
        + ". Las filas de más sobre el mínimo pueden quedar vacías."
    )
    console.print(
        f"Escribe `{bank.author}`, valida `{bank.validator}`. Llena `series_id`, `text`, "
        "`reference_answer` y `reference_evidence`; `id` y `stratum` ya están puestos y no "
        "se tocan. En E4 la respuesta de referencia va vacía a propósito: ese estrato mide "
        "abstención."
    )


def _print_question_bank_report(report: QuestionBankReport) -> None:
    """Counts per stratum, then every error and warning, one line each."""
    console.print(
        f"{report.total_rows} filas: {len(report.usable)} validada(s) y sin errores, "
        f"{len(report.pending_ids)} pendiente(s), {len(report.optional_ids)} opcional(es) "
        "sin usar (filas vacías sobre el mínimo del estrato)."
    )
    for stratum, count in report.usable_per_stratum.items():
        console.print(f"  {stratum.value}: {count} validada(s)")
    for line in _collapsed_issue_lines(report.errors):
        console.print(f"[bold red]  error {escape(line)}[/bold red]")
    for line in _collapsed_issue_lines(report.warnings):
        console.print(f"[yellow]  aviso {escape(line)}[/yellow]")


def _collapsed_issue_lines(issues: Sequence[QuestionBankIssue]) -> list[str]:
    """One line per kind of problem: repeated messages become a count with a few row ids."""
    by_message: dict[str, list[str]] = {}
    for issue in issues:
        by_message.setdefault(issue.message, []).append(issue.row_id)
    lines: list[str] = []
    for message, row_ids in by_message.items():
        if len(row_ids) == 1:
            lines.append(f"{row_ids[0]}: {message}")
            continue
        shown = ", ".join(row_ids[:3])
        rest = len(row_ids) - 3
        examples = f"{shown} y {rest} más" if rest > 0 else shown
        lines.append(f"{len(row_ids)} filas ({examples}): {message}")
    return lines


@gold_app.command("questions-check", rich_help_panel=_PANEL_ANNOTATORS)
def gold_questions_check(
    path: Annotated[
        Path | None,
        typer.Option("--path", help="Banco a revisar (por defecto el banco del proyecto)."),
    ] = None,
    complete: Annotated[
        bool,
        typer.Option(
            "--complete",
            help=(
                "Exige el mínimo validado por estrato y ninguna fila escrita sin validar; "
                "las filas vacías sobre el mínimo son opcionales (cierre del banco)."
            ),
        ),
    ] = False,
) -> None:
    """Revisa el banco de preguntas sin correr nada: informe por fila, sin parar en el primer error.

    Por defecto tolera un banco a medias (las filas sin validar quedan pendientes y el mínimo
    por estrato es un aviso). Sale con código 1 si hay errores bloqueantes.
    """
    bank_path = path or _workspace_paths().question_bank
    try:
        if not is_question_bank(bank_path):
            console.print(
                f"[bold red]{_short(bank_path)} no tiene el formato del banco.[/bold red]"
            )
            raise typer.Exit(code=1)
        report = load_configured_question_bank(bank_path, require_complete=complete, strict=True)
    except (ValueError, FileNotFoundError) as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    _print_question_bank_report(report)
    if report.has_errors:
        raise typer.Exit(code=1)


# Annotator commands first in ``afg gold --help``; the sort is stable, so each group keeps the
# order in which its commands are defined above.
gold_app.registered_commands.sort(key=lambda c: c.rich_help_panel != _PANEL_ANNOTATORS)


# --- judge calibration (issue #82) ---------------------------------------------------------


_CALIBRATION_SERIES = "ES2015"


def _load_valid_worksheet_or_exit() -> list[dict[str, str]]:
    """The worksheet rows, or a clear message and exit 1 when missing or invalid."""
    if not WORKSHEET_PATH.exists():
        console.print(
            f"[bold red]No existe {_short(WORKSHEET_PATH)}.[/bold red] "
            "Créala con `uv run afg judge calibration-init`."
        )
        raise typer.Exit(code=1)
    try:
        rows = load_worksheet(WORKSHEET_PATH)
    except WorksheetError as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    report = validate_worksheet(rows)
    for warning in report.warnings:
        console.print(f"[yellow]Aviso: {warning}[/yellow]")
    if report.errors:
        console.print(
            f"[bold red]{len(report.errors)} problema(s) en {_short(WORKSHEET_PATH)}:[/bold red]"
        )
        for error in report.errors:
            console.print(f"  - {error}")
        for line in report.summary_lines():
            console.print(line)
        raise typer.Exit(code=1)
    return rows


@judge_app.command("calibration-init")
def judge_calibration_init(
    force: bool = typer.Option(
        False, "--force", help="Regenera aunque la hoja ya tenga celdas llenadas."
    ),
) -> None:
    """Crea la hoja de preguntas de la calibración, prellenada desde ES2015.

    Una fila por decisión adjudicada y por par con relación, con la evidencia ya resuelta a
    actos de diálogo, más filas en blanco para E4. Quien escribe solo llena `usar`,
    `stratum`, `pregunta` y `respuesta_referencia`.
    """
    decisions_path = GOLD_DECISIONS_DIR / f"{_CALIBRATION_SERIES}.decisions.adjudicated.csv"
    relations_path = GOLD_RELATIONS_DIR / f"{_CALIBRATION_SERIES}.candidates.adjudicated.csv"
    for needed in (decisions_path, relations_path):
        if not needed.exists():
            console.print(
                f"[bold red]Falta {_short(needed)}: la serie no está adjudicada.[/bold red]"
            )
            raise typer.Exit(code=1)
    ami_root = get_settings().ami_root or AMI_DIR
    if not ami_root.exists():
        console.print(
            f"[bold red]No se encontró el corpus AMI en {ami_root}. "
            "Ejecuta primero `uv run afg corpus download`.[/bold red]"
        )
        raise typer.Exit(code=1)
    try:
        rows = build_worksheet_rows(
            decisions_path,
            relations_path,
            resolve_acts=make_act_resolver(ami_root, TRANSCRIPTS_DIR),
        )
        write_worksheet(WORKSHEET_PATH, rows, force=force)
    except FileNotFoundError as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    except WorksheetNotEmptyError as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc

    n_pairs = sum(1 for r in rows if r["origen"].startswith(f"{_CALIBRATION_SERIES}.p"))
    n_decisions = len(rows) - n_pairs - E4_BLANK_ROWS
    unresolved = sum(1 for r in rows if r["origen"] != "E4" and not r["reference_evidence"])
    console.print(
        f"Escrito {_short(WORKSHEET_PATH)}: {n_decisions} decisiones, {n_pairs} pares con "
        f"relación y {E4_BLANK_ROWS} filas E4 en blanco."
    )
    console.print(
        f"Evidencia sin resolver: {unresolved} fila(s) (ver la columna `aviso_evidencia`)."
    )
    console.print(
        "Abre el archivo en una hoja de cálculo y llena solo las cuatro primeras columnas "
        "(`usar`, `stratum`, `pregunta`, `respuesta_referencia`). Luego: "
        "`uv run afg judge calibration-validate`."
    )


@judge_app.command("calibration-validate")
def judge_calibration_validate() -> None:
    """Revisa la selección de la hoja de preguntas y muestra cuántas hay por estrato."""
    rows = _load_valid_worksheet_or_exit()
    report = validate_worksheet(rows)
    console.print("[bold green]La hoja está lista.[/bold green]")
    for line in report.summary_lines():
        console.print(line)
    console.print("Siguiente paso: `uv run afg judge calibration-answers`.")


@judge_app.command("calibration-answers")
def judge_calibration_answers() -> None:
    """Genera con el modelo generativo dos respuestas por cada pregunta seleccionada.

    Usa Ollama (`qwen3:8b`). Las preguntas que ya tienen respuestas no se regeneran, así que
    las etiquetas ya puestas se conservan.
    """
    rows = _load_valid_worksheet_or_exit()
    quiet_http_logs()
    try:
        questions = worksheet_questions(rows)
        report = generate_calibration_set(
            WORKSHEET_PATH,
            CALIBRATION_PATH,
            backend=OllamaGenerationBackend(),
            transcripts_dir=TRANSCRIPTS_DIR,
            questions=questions,
            on_progress=lambda done, total: console.print(f"Pregunta {done}/{total} lista."),
        )
    except (WorksheetError, CalibrationSetError, FileNotFoundError, ValueError) as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    except RuntimeError as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    console.print(
        f"Se generaron {report.rows_written} respuestas para {report.questions_processed} "
        f"preguntas ({report.questions_skipped} ya tenían respuestas y no se tocaron)."
    )
    console.print(
        f"Etiqueta ahora {_short(CALIBRATION_PATH)}: llena `correct` y `evidence_supported` "
        "con si/no en cada fila (las demás columnas no se tocan). Luego: "
        "`uv run afg judge calibration-run`."
    )


@judge_app.command("calibration-run")
def judge_calibration_run() -> None:
    """Corre los modelos candidatos sobre el conjunto etiquetado y guarda los resultados.

    Llama a cada candidato (Ollama) en ambos órdenes y con cada semilla; tarda. Los
    resultados quedan en `reports/judge-calibration/resultados.json` y el notebook 05 los
    lee, sin volver a calcular.
    """
    if not CALIBRATION_PATH.exists():
        console.print(
            f"[bold red]No existe {_short(CALIBRATION_PATH)}.[/bold red] "
            "Genéralo con `uv run afg judge calibration-answers`."
        )
        raise typer.Exit(code=1)
    quiet_http_logs()
    try:
        items = load_calibration_items(CALIBRATION_PATH)
    except CalibrationSetError as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    summary = summarize_calibration_set(items)
    if not summary.ready:
        console.print(
            f"[bold red]Faltan etiquetas: {summary.n_items - summary.n_labeled} de "
            f"{summary.n_items} ítems sin etiquetas.[/bold red] Llena `correct` y "
            f"`evidence_supported` (si/no) en {_short(CALIBRATION_PATH)}."
        )
        raise typer.Exit(code=1)
    rebuilt = sum(1 for item in items if item.transcript_excerpt is None)
    if rebuilt:
        console.print(
            f"[yellow]Aviso: {rebuilt} ítem(s) sin pasaje guardado (el archivo no tiene la "
            "columna `pasaje_transcripcion`): el pasaje se reconstruye desde la transcripción "
            "con la ventana actual, que puede no ser el que vio quien etiquetó.[/yellow]"
        )
    candidates = load_candidates()
    pinned = require_pinned_environment(list(candidates), needs_openkos=False)
    try:
        absent = missing_models(candidates, list_installed_models())
    except (RuntimeError, ConnectionError, OSError) as exc:
        console.print(
            f"[bold red]No se pudo consultar los modelos instalados en Ollama: {exc}[/bold red] "
            "Comprueba que Ollama esté corriendo."
        )
        raise typer.Exit(code=1) from exc
    if absent:
        console.print(
            f"[bold red]Faltan {len(absent)} modelo(s) candidato(s) en Ollama; no se corrió "
            "nada:[/bold red]"
        )
        for model in absent:
            console.print(f"  - {model}: `ollama pull {model}`")
        raise typer.Exit(code=1)

    thresholds = load_thresholds()
    think = load_think_settings()
    generative_model = str(load_experiments_config()["shared_budget"]["generative_model"])
    try:
        excerpts = {
            item.id: stored_excerpt_for(item, transcripts_dir=TRANSCRIPTS_DIR) for item in items
        }
    except (ValueError, FileNotFoundError) as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    checkpoints = CandidateCheckpoints(
        RESULTS_PATH.parent / "candidatos",
        key_for=lambda model: calibration_key(
            items=items,
            excerpts=excerpts,
            thresholds=thresholds,
            model=model,
            generative_model=generative_model,
            think=think.get(model),
        ),
    )

    def report_progress(model: str, done: int, total: int) -> None:
        step = max(total // 10, 1)
        if done == total or done % step == 0:
            console.print(f"  {model}: {done}/{total} llamadas")

    def report_done(model: str, run: CandidateRun, reused: bool) -> None:
        metrics = run.metrics
        suffix = " (ya calculado, se reutiliza)" if reused else ""
        console.print(
            f"{model}: kappa {metrics.kappa_correct.point_estimate:.2f}, "
            f"posición {metrics.position_consistency:.2f}, "
            f"latencia {metrics.latency_seconds:.1f} s/llamada, "
            f"{run.calls} llamadas, {run.failures} fallos{suffix}"
        )

    console.print(f"Corriendo {len(candidates)} candidatos sobre {summary.n_items} ítems…")
    try:
        result = run_calibration(
            items,
            candidates=candidates,
            generative_model=generative_model,
            backend_for=lambda model: OllamaJudgeBackend(think=think),
            thresholds=thresholds,
            excerpt_for=lambda item: excerpts[item.id],
            progress=report_progress,
            load_run=checkpoints.load,
            save_run=checkpoints.save,
            on_done=report_done,
        )
    except (ValueError, RuntimeError, FileNotFoundError) as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        console.print("Lo ya terminado quedó guardado; al repetir el comando se reanuda desde ahí.")
        raise typer.Exit(code=1) from exc
    save_calibration_results(
        RESULTS_PATH, result, n_items=summary.n_items, pinned_environment=pinned
    )
    console.print(f"Resultados guardados en {_short(RESULTS_PATH)}.")
    console.print(
        "Vuelve a ejecutar el notebook 05 (`uv run jupyter nbconvert --to notebook --execute "
        "--inplace notebooks/05-jss-seleccion-juez.ipynb`) para ver la decisión."
    )


@judge_app.command("calibration-second-sheet")
def judge_calibration_second_sheet(
    n: int = typer.Option(DEFAULT_SAMPLE_SIZE, "--n", help="Ítems de la muestra."),
    seed: int = typer.Option(DEFAULT_SAMPLE_SEED, "--seed", help="Semilla del muestreo."),
    force: bool = typer.Option(
        False, "--force", help="Sobrescribe aunque la hoja ya tenga etiquetas."
    ),
) -> None:
    """Crea la hoja sin etiquetas para la segunda persona que etiqueta.

    La muestra es determinista (ids ordenados, barajados con la semilla). Si la hoja ya tiene
    etiquetas, no se toca salvo con `--force`.
    """
    if not CALIBRATION_PATH.exists():
        console.print(f"[bold red]No existe {_short(CALIBRATION_PATH)}.[/bold red]")
        raise typer.Exit(code=1)
    try:
        rows = select_second_sheet_rows(read_label_rows(CALIBRATION_PATH), n=n, seed=seed)
        write_second_sheet(SECOND_SHEET_PATH, rows, force=force)
    except SecondSheetLabeledError as exc:
        console.print(
            f"[bold red]{_short(SECOND_SHEET_PATH)} ya tiene etiquetas; no se sobrescribió "
            "nada.[/bold red] Usa `--force` solo si se quiere descartarlas."
        )
        raise typer.Exit(code=1) from exc
    except AgreementError as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    console.print(
        f"Escrito {_short(SECOND_SHEET_PATH)} con {len(rows)} ítems sin etiquetas (semilla "
        f"{seed}). La segunda persona llena `correct` y `evidence_supported` con si/no, sin "
        "mirar las etiquetas de la primera ni el sufijo del `id`. Luego: "
        "`uv run afg judge calibration-agreement`."
    )


@judge_app.command("calibration-agreement")
def judge_calibration_agreement(
    primary: str = typer.Option("jss", "--primary", help="Quien etiquetó el conjunto."),
    second: str = typer.Option("gm", "--second", help="Quien etiquetó la muestra aparte."),
) -> None:
    """Calcula el acuerdo (kappa) entre las dos personas que etiquetan, por columna.

    Compara la hoja de la segunda persona con el conjunto de calibración, por `id`, y guarda
    el resultado en `reports/judge-calibration/acuerdo-humano.json` para el notebook 05.
    """
    for needed in (CALIBRATION_PATH, SECOND_SHEET_PATH):
        if not needed.exists():
            hint = (
                " Créala con `uv run afg judge calibration-second-sheet`."
                if needed == SECOND_SHEET_PATH
                else ""
            )
            console.print(f"[bold red]No existe {_short(needed)}.[/bold red]{hint}")
            raise typer.Exit(code=1)
    min_kappa = load_thresholds().min_kappa_correct
    try:
        agreements = compute_human_agreement(
            read_label_rows(CALIBRATION_PATH),
            read_label_rows(SECOND_SHEET_PATH),
            min_kappa=min_kappa,
        )
    except AgreementError as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    save_agreement(AGREEMENT_PATH, agreements, min_kappa=min_kappa, labelers=(primary, second))
    console.print(f"Acuerdo {primary} vs {second} (kappa mínimo {min_kappa:.2f}):")
    for item in agreements:
        kappa = "indefinido" if item.kappa is None else f"{item.kappa:.3f}"
        verdict = "[green]cumple[/green]" if item.passes else "[red]no cumple[/red]"
        console.print(
            f"  {item.column}: {item.n_agree}/{item.n_items} coinciden, kappa {kappa}, {verdict}"
        )
        if item.disagreements:
            console.print(f"    discrepancias: {', '.join(item.disagreements)}")
    console.print(f"Guardado en {_short(AGREEMENT_PATH)}.")


@judge_app.command("tau-concordance-sheet")
def judge_tau_concordance_sheet(
    force: bool = typer.Option(
        False, "--force", help="Sobrescribe aunque la hoja ya tenga etiquetas."
    ),
) -> None:
    """Crea la hoja ciega de 50 pares para medir el acuerdo juez-persona (ADR 0012).

    Muestra estratificada por tramo de similitud, con semilla fija y orden barajado. La hoja
    solo lleva los dos textos; la similitud, el tramo y el veredicto del juez quedan en el
    archivo de claves, que quien etiqueta no abre. Si la hoja ya tiene etiquetas, no se toca
    salvo con `--force`.
    """
    # Reads only the stored judgments: no model call, so no pinned-environment guard.
    store = JudgmentStore(TAU_CALIBRATION_DIR)
    if not store.judgments_path.is_file():
        console.print(f"[bold red]No existe {_short(store.judgments_path)}.[/bold red]")
        raise typer.Exit(code=1)
    cfg = load_concordance_config()
    try:
        sample = draw_concordance_sample(
            load_stored_judgments(store),
            sample_size=cfg.sample_size,
            per_bin=cfg.per_bin,
            seed=cfg.seed,
        )
        write_concordance_files(
            sample,
            sheet_path=CONCORDANCE_SHEET_PATH,
            key_path=CONCORDANCE_KEY_PATH,
            source_path=store.judgments_path,
            seed=cfg.seed,
            per_bin=cfg.per_bin,
            force=force,
        )
    except ConcordanceSheetLabeledError as exc:
        console.print(
            f"[bold red]{_short(CONCORDANCE_SHEET_PATH)} ya tiene etiquetas; no se sobrescribió "
            "nada.[/bold red] Usa `--force` solo si se quiere descartarlas."
        )
        raise typer.Exit(code=1) from exc
    except (ConcordanceError, CsvFormatError) as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    console.print(
        f"Escrito {_short(CONCORDANCE_SHEET_PATH)} con {len(sample)} pares sin etiquetas y "
        f"{_short(CONCORDANCE_KEY_PATH)} (no abrir hasta terminar). Se llena `same` con si/no. "
        "Luego: `uv run afg judge tau-concordance-score`."
    )


@judge_app.command("tau-concordance-score")
def judge_tau_concordance_score() -> None:
    """Calcula el acuerdo juez-persona de la hoja llena: acuerdo, kappa con IC 95 %, matriz.

    Exige las 50 etiquetas si/no. No define umbral: un acuerdo bajo reabre el ADR 0012. Guarda
    el resultado en `reports/experiment-a/tau-calibration/concordancia.json`.
    """
    for needed in (CONCORDANCE_SHEET_PATH, CONCORDANCE_KEY_PATH):
        if not needed.exists():
            console.print(
                f"[bold red]No existe {_short(needed)}.[/bold red] Créala con "
                "`uv run afg judge tau-concordance-sheet`."
            )
            raise typer.Exit(code=1)
    config = load_experiments_config()
    cfg = load_concordance_config()
    try:
        result = score_concordance(
            CONCORDANCE_SHEET_PATH,
            CONCORDANCE_KEY_PATH,
            tau_split=cfg.tau_split,
            n_resamples=int(config["evaluation"]["bootstrap_resamples"]),
            seed=int(config["shared_budget"]["seed"]),
            level=float(config["evaluation"]["bootstrap_confidence_level"]),
        )
    except (ConcordanceError, CsvFormatError) as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    save_concordance_result(CONCORDANCE_RESULT_PATH, result)
    kappa, ci = result["kappa"], result["kappa_ci"]
    kappa_text = "indefinido" if kappa is None else f"{kappa:.3f}"
    if ci is not None:
        kappa_text += f" (IC {ci['level']:.0%}: {ci['lower']:.3f} a {ci['upper']:.3f})"
    console.print(
        f"Acuerdo juez-persona: {result['n_agree']}/{result['n']} "
        f"({result['observed_agreement']:.1%}), kappa {kappa_text}."
    )
    for name, region in result["yes_rate_by_tau_region"].items():
        judge_rate, person_rate = region["judge_yes_rate"], region["person_yes_rate"]
        if judge_rate is not None and person_rate is not None:
            console.print(
                f"  {name} τ={result['tau_split']:.2f}: «sí» del juez {judge_rate:.0%}, "
                f"de la persona {person_rate:.0%} ({region['n']} pares)."
            )
    console.print(f"Guardado en {_short(CONCORDANCE_RESULT_PATH)}.")


# --- experiment (OE2/OE3) ------------------------------------------------------------------


def make_c1_embedder() -> OllamaEmbedder:
    """The embedder C1 retrieval uses (model from the config, host from the Ollama settings)."""
    return OllamaEmbedder.from_config()


def make_c1_condition() -> DocumentRagCondition:
    """C1 wired from ``config/experiments.toml`` and the local Ollama."""
    return DocumentRagCondition.from_config(TRANSCRIPTS_DIR)


@c1_app.command("ask")
def c1_ask(
    question: Annotated[str, typer.Argument(help="Pregunta a responder.")],
    series: Annotated[str, typer.Option("--series", help="Serie AMI a consultar, p. ej. ES2015.")],
) -> None:
    """Responde una pregunta con C1 como lo haría `openkos query`, con fragmentos de transcripción.

    Recupera K fragmentos de toda la serie (D15), pregunta al modelo si alcanzan para responder
    y, si es así, redacta la respuesta citando los fragmentos usados (ADR 0006). Sirve para
    probar C1 a mano; no guarda nada.
    """
    import time

    quiet_http_logs()
    try:
        model = GenerationSettings.from_config().model
        needed = [model, configured_embedding_model()]
        absent = missing_models(needed, list_installed_models())
    except ValueError as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    except (RuntimeError, ConnectionError, OSError) as exc:
        console.print(
            f"[bold red]No se pudo consultar los modelos instalados en Ollama: {exc}[/bold red] "
            "Comprueba que Ollama esté corriendo."
        )
        raise typer.Exit(code=1) from exc
    if absent:
        for name in absent:
            console.print(
                f"[bold red]Falta el modelo {name} en Ollama:[/bold red] `ollama pull {name}`"
            )
        raise typer.Exit(code=1)

    item = Question(
        id="c1-ask", series_id=series, stratum=QuestionStratum.E1_POINT_FACT, text=question
    )
    started = time.monotonic()
    try:
        condition = make_c1_condition()
        answer, trace = condition.answer_with_trace(item)
    except (ValueError, FileNotFoundError, ChatError, RuntimeError) as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    elapsed = time.monotonic() - started

    console.print(f"[bold]Resultado:[/bold] {trace.outcome}")
    console.print(f"[bold]Respuesta:[/bold] {answer.text}")
    if answer.cited_evidence:
        console.print("[bold]Citas:[/bold]")
        for span in answer.cited_evidence:
            console.print(f"  {span.meeting_id}: {', '.join(span.dialogue_act_ids)}")
    else:
        console.print("[bold]Citas:[/bold] ninguna")
    console.print(
        f"{len(trace.context_blocks)} fragmentos enviados, {len(trace.omitted)} omitidos por "
        f"presupuesto, {sum(b.excerpted for b in trace.context_blocks)} recortados; "
        f"{elapsed:.1f} s."
    )


def _c1_development_inputs() -> tuple[TuningConfig, list[TuningQuestion], list[str]]:
    """Development config, questions and meetings for the C1 retrieval analyses.

    Refuses non-development series (ADR 0005) and checks that the embedding model is
    installed in Ollama; prints the reason and exits with code 1 otherwise.
    """
    quiet_http_logs()
    try:
        config = load_tuning_config()
    except ValueError as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    if not CALIBRATION_PATH.exists():
        console.print(
            f"[bold red]No existe {_short(CALIBRATION_PATH)}.[/bold red] "
            "Las preguntas con evidencia salen de la calibración del juez "
            "(`uv run afg judge calibration-answers`)."
        )
        raise typer.Exit(code=1)
    try:
        questions = load_tuning_questions(CALIBRATION_PATH, config.series)
        meetings = [m for series in config.series for m in series_meetings(series, TRANSCRIPTS_DIR)]
    except (CalibrationSetError, FileNotFoundError) as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    if not questions:
        console.print("[bold red]No hay preguntas respondibles (E1-E3) en la serie.[/bold red]")
        raise typer.Exit(code=1)

    model = configured_embedding_model()
    try:
        absent = missing_models([model], list_installed_models())
    except (RuntimeError, ConnectionError, OSError) as exc:
        console.print(
            f"[bold red]No se pudo consultar los modelos instalados en Ollama: {exc}[/bold red] "
            "Comprueba que Ollama esté corriendo."
        )
        raise typer.Exit(code=1) from exc
    if absent:
        console.print(
            f"[bold red]Falta el modelo de embeddings {model} en Ollama:[/bold red] "
            f"`ollama pull {model}`"
        )
        raise typer.Exit(code=1)
    return config, questions, meetings


@c1_app.command("tune")
def c1_tune() -> None:
    """Mide el recall de evidencia de C1 sobre desarrollo y elige segmentación y K.

    Solo recuperación (sin modelo generativo): C1 segmenta el cuerpo Markdown de la
    transcripción con un divisor de texto genérico. Para cada combinación de `chunk_size` y
    `chunk_overlap` (en caracteres) y K de `[retrieval.tuning]`, mide qué fracción de los
    actos de diálogo de referencia llegan completos al modelo, es decir, sobrevivientes al
    recorte del presupuesto de contexto de OpenKOS (recall entregado, el que decide), y los
    compara con los que caen en los K fragmentos recuperados sin recortar (recall de
    fragmentos completos). Los actos de cada fragmento los asigna el evaluador desde el
    `.jsonl`; C1 no lo lee. Indexa la
    serie completa (D15) y usa las preguntas respondibles (E1-E3) del conjunto de calibración
    del juez. Los resultados quedan en `reports/c1-tuning/resultados.json`.
    """
    from rich.table import Table

    config, questions, meetings = _c1_development_inputs()
    pinned = require_pinned_environment([configured_embedding_model()], needs_openkos=False)

    n_configs = len(config.chunk_size) * len(config.chunk_overlap)
    console.print(
        f"{len(questions)} preguntas, {len(meetings)} reuniones ({', '.join(config.series)}), "
        f"{n_configs} segmentaciones x {len(config.k)} valores de K."
    )

    def report(chunk_size: int, overlap: int, done: int, total: int) -> None:
        console.print(f"  [{done}/{total}] chunk_size={chunk_size}, chunk_overlap={overlap}")

    try:
        results = evaluate_grid(
            questions, meetings, config, make_c1_embedder(), TRANSCRIPTS_DIR, progress=report
        )
        selection = select_winner(results, config.tie_margin)
    except NoEligibleConfigError as exc:
        console.print(
            "[bold red]Ninguna configuración cabe en el presupuesto de contexto "
            f"({config.char_budget} caracteres); no se eligió nada.[/bold red] {exc}"
        )
        raise typer.Exit(code=1) from exc
    except (ValueError, RuntimeError, FileNotFoundError) as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc

    table = Table(title="Recall de evidencia por configuración")
    for column in (
        "chunk_size",
        "overlap",
        "K",
        "recall entregado",
        "recall fragmentos",
        "entregado (car.)",
        "elegible",
    ):
        table.add_column(column, justify="right")
    for r in results:
        table.add_row(
            str(r.chunk_size),
            str(r.chunk_overlap),
            str(r.k),
            f"{r.mean_delivered_recall:.3f}",
            f"{r.mean_recall:.3f}",
            f"{r.mean_delivered_chars:.0f}",
            "sí" if r.eligible else "no",
        )
    console.print(table)
    win = selection.winner
    console.print(
        f"[bold green]Ganador:[/bold green] chunk_size={win.chunk_size}, "
        f"chunk_overlap={win.chunk_overlap}, K={win.k} "
        f"(recall entregado {win.mean_delivered_recall:.3f}). "
        f"{selection.reason}"
    )
    save_tuning_results(
        C1_TUNING_RESULTS_PATH,
        results,
        selection,
        config=config,
        n_questions=len(questions),
        pinned_environment=pinned,
    )
    console.print(f"Resultados guardados en {_short(C1_TUNING_RESULTS_PATH)}.")


@c1_app.command("ablate")
def c1_ablate() -> None:
    """Compara BM25, denso e híbrido (RRF) como recuperador de C1 sobre desarrollo.

    Solo recuperación (sin modelo generativo): con la segmentación y el K fijados en
    `[retrieval.c1]`, mide para cada modo de recuperación las mismas cifras que `afg c1 tune`
    (recall de evidencia, recall entregado tras el recorte del presupuesto de contexto y
    preguntas con algún acierto). Usa las series de desarrollo de `[retrieval.tuning]`
    (ADR 0005) y deja los resultados en `reports/c1-tuning/ablacion-recuperacion.json`.
    """
    from rich.table import Table

    config, questions, meetings = _c1_development_inputs()
    pinned = require_pinned_environment([configured_embedding_model()], needs_openkos=False)
    try:
        params = load_pinned_c1_params()
    except ValueError as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    console.print(
        f"{len(questions)} preguntas, {len(meetings)} reuniones ({', '.join(config.series)}), "
        f"chunk_size={params.chunk_size}, chunk_overlap={params.chunk_overlap}, K={params.k}."
    )
    try:
        results = evaluate_modes(
            questions, meetings, params, config, make_c1_embedder(), TRANSCRIPTS_DIR
        )
    except (ValueError, RuntimeError, FileNotFoundError) as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc

    table = Table(title="Recuperación de C1 por modo")
    for column in ("modo", "recall entregado", "recall fragmentos", "con acierto", "entregado"):
        table.add_column(column, justify="right")
    for r in results:
        table.add_row(
            r.mode,
            f"{r.result.mean_delivered_recall:.3f}",
            f"{r.result.mean_recall:.3f}",
            f"{questions_with_any_hit(r.result)}/{len(questions)}",
            f"{questions_with_any_delivered_hit(r.result)}/{len(questions)}",
        )
    console.print(table)
    save_ablation_results(
        C1_ABLATION_PATH,
        results,
        params=params,
        config=config,
        n_questions=len(questions),
        git_commit=current_git_commit(),
        pinned_environment=pinned,
    )
    console.print(f"Resultados guardados en {_short(C1_ABLATION_PATH)}.")


def make_openkos_adapter(base_dir: Path) -> OpenKosAdapter:
    """The adapter wired to the local ``openkos`` executable, the frozen transcripts and the AMI
    ``meetings.xml`` (event dates, ADR 0008); workspaces are created under ``base_dir``."""
    meetings_xml = AMI_DIR / "corpusResources" / "meetings.xml"
    return OpenKosAdapter(
        runner=SubprocessRunner(),
        settings=openkos_run_settings(),
        base_dir=base_dir,
        transcripts_dir=TRANSCRIPTS_DIR,
        meetings_xml=meetings_xml if meetings_xml.exists() else None,
    )


EXPERIMENT_A_PROVENANCE_KEYS = (
    "generative_model_digest",
    "embedding_model_digest",
    "model_digest_source",
    "ollama_version",
)
"""The :func:`collect_provenance` fields that apply to Experiment A (it has no judge or C1)."""


def _freeze_problems(run_dir: Path, *, check_questions: bool = True) -> list[str]:
    """How a finished run differs from the freeze record; empty without evaluation series.

    Only runs that include evaluation series are checked (ADR 0005): their results enter the
    tables, so they must come from the frozen bank, a clean tree and the frozen code.
    """
    import json

    try:
        manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
    except OSError, ValueError:
        return []  # a missing or malformed manifest is reported by the command's own loader
    partition_of = configured_partition_of()
    if not any(partition_of(s) == "evaluation" for s in manifest_series(manifest)):
        return []
    try:
        record = read_freeze_record(FREEZE_PATH)
    except FreezeError as exc:
        return [f"registro de congelamiento: {exc}"]
    return verify_run_against_freeze(manifest, record, check_questions=check_questions)


def _require_run_frozen(
    run_dir: Path, *, descriptive: bool = False, check_questions: bool = True
) -> list[str]:
    """Exit when an evaluation run does not match the freeze record; else return the problems.

    With ``descriptive`` the differences are printed as a warning and returned (the output is
    not reportable); without it they stop the command.
    """
    problems = _freeze_problems(run_dir, check_questions=check_questions)
    if not problems:
        return []
    listing = "\n".join(f"  - {escape(p)}" for p in problems)
    if descriptive:
        console.print(
            f"[yellow]{_short(run_dir)} no coincide con el congelamiento; la salida no es "
            f"reportable:\n{listing}[/yellow]"
        )
        return problems
    console.print(
        f"[bold red]{_short(run_dir)} no coincide con el congelamiento; no se produce "
        f"un resultado reportable:\n{listing}[/bold red]"
    )
    raise typer.Exit(code=1)


def _require_series_gate(
    series_ids: Sequence[str],
    *,
    questions: Path | None = None,
    allow_mixed: bool = True,
    runs: int | None = None,
    post_freeze: bool = False,
    tolerated: list[str] | None = None,
) -> str:
    """The partition of ``series_ids`` when they may run; otherwise print why and exit.

    The one gate of the commands that read series (``experiment a``, ``a-batch``,
    ``a-relations``, ``experiment b`` and ``c3 build``). Development series run freely.
    Evaluation series run only when the freeze record (``config/freeze.json``, written by
    ``afg freeze write`` when the freeze ADR closes) exists and the config, the reference, the
    question bank and the code still match it; any difference is listed. It runs before the
    first model call. ``questions`` is the question file a command was given. With
    ``allow_mixed`` false a run that mixes development and evaluation series is refused: its
    manifest would claim one partition for both. Evaluation series also refuse ``AFG_*``
    overrides of models, seed and OpenKOS, and a ``--runs`` (``runs``) other than
    ``runs_per_config``. ``post_freeze`` is the narrow exception of the descriptive extension
    runs (ADR 0026, ADR 0027): code changes, references of series not run and a descriptive
    ``[execution_hardware]`` table are tolerated and appended to ``tolerated``.
    """
    try:
        partition = gate_partition(
            series_ids,
            configured_partition_of(),
            freeze_path=FREEZE_PATH,
            sources=FreezeSources(),
            questions_path=questions,
            runs=runs,
            configured_runs=int(load_experiments_config()["shared_budget"]["runs_per_config"]),
            post_freeze=post_freeze,
            tolerated=tolerated,
        )
    except SeriesGateError as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    if partition == "mixed" and not allow_mixed:
        console.print(
            "[bold red]Las series mezclan desarrollo y evaluación "
            f"({', '.join(series_ids)}): se corre cada partición por separado; no se llamó a "
            "ningún modelo.[/bold red]"
        )
        raise typer.Exit(code=1)
    return partition


def _run_provenance() -> dict[str, Any]:
    """Commit, dirty tree and freeze record (``None`` before the record exists) of a run."""
    return {
        "git_commit": current_git_commit(),
        "git_dirty": make_provenance_probe().git_dirty(),
        "freeze": freeze_provenance(FREEZE_PATH),
    }


def _experiment_a_manifest(
    name: str, series: str, partition: str, n_runs: int, pinned: Mapping[str, Any]
) -> dict[str, Any]:
    """The opening manifest of an Experiment A run directory (settings and provenance)."""
    from datetime import UTC, datetime

    run_settings = openkos_run_settings()
    provenance = collect_provenance(
        make_provenance_probe(),
        generative_model=run_settings.generative_model,
        embedding_model=run_settings.embedding_model,
    )
    return {
        "schema_version": 1,
        "run_name": name,
        "created_at": datetime.now(UTC).isoformat(),
        "git_commit": current_git_commit(),
        "series": series,
        "partition": partition,
        "runs": n_runs,
        "openkos": {
            "executable": run_settings.executable,
            "generative_model": run_settings.generative_model,
            "embedding_model": run_settings.embedding_model,
            "seed": run_settings.base_seed,
            "temperature": run_settings.temperature,
            "versions": [],
            **{key: provenance[key] for key in EXPERIMENT_A_PROVENANCE_KEYS},
        },
        "git_dirty": provenance["git_dirty"],
        "freeze": freeze_provenance(FREEZE_PATH),
        **pinned,
        "status": "running",
        "completed_runs": [],
        "error": None,
    }


@experiment_app.command("a")
def experiment_a(
    series: Annotated[
        str,
        typer.Option(
            "--series",
            help="Serie a extraer, por ejemplo ES2015. Las de evaluación exigen el registro de "
            "congelamiento.",
        ),
    ],
    runs: Annotated[
        int | None,
        typer.Option("--runs", min=1, help="Corridas (por defecto runs_per_config)."),
    ] = None,
    run_name: Annotated[
        str | None,
        typer.Option(
            "--run-name",
            help="Nombre de la carpeta en reports/experiment-a/. Un nombre ya usado se rechaza.",
        ),
    ] = None,
) -> None:
    """Experimento A: extracción de decisiones con OpenKOS sobre una serie (OE2).

    Por cada corrida crea un espacio de trabajo nuevo de OpenKOS en `data/interim/openkos/`,
    ingesta las cuatro reuniones de la serie en orden, lee las decisiones compiladas y agrega
    una línea a `extracciones.jsonl` en `reports/experiment-a/<run-name>/`, junto con
    `manifest.json`. Las series de desarrollo corren siempre; las de evaluación solo con el
    registro de congelamiento (`config/freeze.json`) y si lo actual coincide con él
    (`afg freeze write`). La semilla de la corrida r es `seed + r`.
    """
    import json
    from datetime import UTC, datetime

    partition = _require_series_gate([series], runs=runs)
    pinned = require_pinned_environment(_openkos_models(), needs_openkos=True)

    budget = load_experiments_config()["shared_budget"]
    n_runs = runs if runs is not None else int(budget["runs_per_config"])
    name = run_name or datetime.now(UTC).strftime("a-%Y%m%d-%H%M%S")
    run_dir = EXPERIMENT_A_DIR / name
    if run_dir.exists():
        console.print(
            f"[bold red]Ya existe {_short(run_dir)}. Usa otro --run-name: una corrida no se "
            "sobrescribe ni se reanuda.[/bold red]"
        )
        raise typer.Exit(code=1)

    manifest = _experiment_a_manifest(name, series, partition, n_runs, pinned)
    manifest_path = run_dir / "manifest.json"
    records_path = run_dir / "extracciones.jsonl"

    def save_manifest() -> None:
        manifest["updated_at"] = datetime.now(UTC).isoformat()
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    run_dir.mkdir(parents=True)
    save_manifest()
    adapter = make_openkos_adapter(OPENKOS_WORKSPACES_DIR / name)
    console.print(f"{series}: {n_runs} corrida(s) -> {_short(run_dir)}")
    for run in range(n_runs):
        try:
            extraction = adapter.extract_series(series, run)
        except (OpenKosError, FileNotFoundError) as exc:
            manifest["status"] = "failed"
            manifest["error"] = f"corrida {run}: {type(exc).__name__}: {exc}"
            save_manifest()
            console.print(f"[bold red]Corrida {run} fallida: {exc}[/bold red]")
            raise typer.Exit(code=1) from exc
        with records_path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(extraction.to_record(), ensure_ascii=False) + "\n")
        manifest["completed_runs"].append(run)
        if extraction.openkos_version not in manifest["openkos"]["versions"]:
            manifest["openkos"]["versions"].append(extraction.openkos_version)
        save_manifest()
        quotes = extraction.quotes
        console.print(
            f"  corrida {run}: {len(extraction.result.decisions)} decisiones, "
            f"{len(extraction.unmapped)} sin evidencia, "
            f"{quotes.not_found} de {quotes.total} citas no encontradas "
            f"(OpenKOS {extraction.openkos_version})."
        )
    manifest["status"] = "ok"
    save_manifest()
    console.print(f"Listo. Manifiesto en {_short(manifest_path)}.")


def _batch_series(series: str | None, partition: str | None) -> list[str]:
    """The series of an ``a-batch`` request: ``--series`` xor ``--partition``."""
    if (series is None) == (partition is None):
        console.print("[bold red]Indica --series o --partition, pero no ambos.[/bold red]")
        raise typer.Exit(code=2)
    if series is not None:
        ids = list(dict.fromkeys(s.strip() for s in series.split(",") if s.strip()))
        if not ids:
            console.print("[bold red]--series no tiene ninguna serie.[/bold red]")
            raise typer.Exit(code=2)
        return ids
    if partition not in ("development", "evaluation"):
        console.print("[bold red]--partition es development o evaluation.[/bold red]")
        raise typer.Exit(code=2)
    return list(load_corpus_config()["oe1"][f"{partition}_series"])


@experiment_app.command("a-batch")
def experiment_a_batch(
    series: Annotated[
        str | None,
        typer.Option(
            "--series",
            help="Series separadas por comas (las de evaluación exigen el registro de "
            "congelamiento).",
        ),
    ] = None,
    partition: Annotated[
        str | None,
        typer.Option(
            "--partition",
            help="Todas las series de una partición (development o evaluation; la de evaluación "
            "exige el registro de congelamiento).",
        ),
    ] = None,
    runs: Annotated[
        int | None,
        typer.Option("--runs", min=1, help="Corridas por serie (por defecto runs_per_config)."),
    ] = None,
    run_name: Annotated[
        str | None,
        typer.Option(
            "--run-name",
            help="Carpeta en reports/experiment-a/. Si ya es un lote, se reanuda: se omiten "
            "las corridas completas y se rehacen las demás.",
        ),
    ] = None,
) -> None:
    """Experimento A en lote: varias series y corridas sin supervisión, bajo un solo nombre.

    Corre cada par (serie, corrida) como `afg experiment a` y los guarda juntos en
    `reports/experiment-a/<run-name>/` (cada registro conserva su serie) y en
    `data/interim/openkos/<run-name>/`, donde C2 los busca. Un par fallido se registra y el
    lote sigue; el código de salida es distinto de cero si alguno falló. Al final imprime un
    resumen de integridad, sin puntajes. Repetir `--run-name` reanuda el lote. Las series de
    desarrollo corren siempre; las de evaluación solo con el registro de congelamiento.
    """
    import time
    from datetime import UTC, datetime

    from afg.experiments.extraction_batch import (
        BatchConflictError,
        batch_summary_lines,
        run_batch,
    )

    series_ids = _batch_series(series, partition)
    batch_partition = _require_series_gate(series_ids, allow_mixed=False, runs=runs)
    pinned = require_pinned_environment(_openkos_models(), needs_openkos=True)
    budget = load_experiments_config()["shared_budget"]
    n_runs = runs if runs is not None else int(budget["runs_per_config"])
    name = run_name or datetime.now(UTC).strftime("a-%Y%m%d-%H%M%S")
    base_manifest = _experiment_a_manifest(
        name, ",".join(series_ids), batch_partition, n_runs, pinned
    )
    base_manifest.pop("completed_runs")
    base_manifest.pop("error")
    run_dir = EXPERIMENT_A_DIR / name
    console.print(f"{', '.join(series_ids)}: {n_runs} corrida(s) por serie -> {_short(run_dir)}")
    started = time.monotonic()
    try:
        manifest = run_batch(
            make_openkos_adapter(OPENKOS_WORKSPACES_DIR / name),
            run_dir=run_dir,
            workspace_root=OPENKOS_WORKSPACES_DIR / name,
            series_ids=series_ids,
            runs=n_runs,
            base_manifest=base_manifest,
            report=lambda line: console.print(escape(line)),
        )
    except BatchConflictError as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    for line in batch_summary_lines(manifest, elapsed_seconds=time.monotonic() - started):
        console.print(escape(line))
    console.print(f"Manifiesto en {_short(run_dir / 'manifest.json')}.")
    if manifest["status"] != "ok":
        raise typer.Exit(code=1)


def make_hosted_runner() -> SubprocessRunner:
    """The process runner of the hosted-extraction preflight (a seam for tests)."""
    return SubprocessRunner()


def _executable_exists(path: str) -> bool:
    import shutil

    return shutil.which(path) is not None


def make_hosted_adapter(base_dir: Path, settings: OpenKosRunSettings) -> OpenKosAdapter:
    """The adapter of a hosted run: the hosted-extension ``settings``, not the frozen ones."""
    meetings_xml = AMI_DIR / "corpusResources" / "meetings.xml"
    return OpenKosAdapter(
        runner=SubprocessRunner(),
        settings=settings,
        base_dir=base_dir,
        transcripts_dir=TRANSCRIPTS_DIR,
        meetings_xml=meetings_xml if meetings_xml.exists() else None,
    )


@experiment_app.command("a-hosted")
def experiment_a_hosted(
    model: Annotated[
        str | None,
        typer.Option(
            "--model",
            help="Etiqueta del modelo de pago de config/hosted_extraction.toml (por ejemplo "
            "openai-small).",
        ),
    ] = None,
    bridge: Annotated[
        bool,
        typer.Option(
            "--bridge",
            help="Puente de continuidad (histórico, OpenKOS 0.7.2): ya no se vuelve a correr.",
        ),
    ] = False,
    local_baseline: Annotated[
        bool,
        typer.Option(
            "--local-baseline",
            help="Segunda línea base: qwen3:8b con OpenKOS 0.7.3 en el Ollama local, "
            "con los ajustes del puente, sobre las once series de evaluación.",
        ),
    ] = False,
    series: Annotated[
        list[str] | None,
        typer.Option("--series", help="Serie de evaluación; se repite para varias."),
    ] = None,
    runs: Annotated[
        int | None,
        typer.Option("--runs", min=1, help="Corridas por serie (por defecto, las de la config)."),
    ] = None,
    pilot: Annotated[
        bool,
        typer.Option("--pilot", help="Piloto: una serie (ES2002) y una repetición por defecto."),
    ] = False,
) -> None:
    """Extensión del Experimento A con modelos de pago (ADR 0026): extracción de C2.

    Corre `a-batch` con OpenKOS 0.7.3 y el *backend* `openai-compatible` sobre las series de
    evaluación, en `reports/experiment-a/experimento-a-hosted-<etiqueta>/` (piloto:
    `experimento-a-piloto-<etiqueta>`; segunda línea base local: `experimento-a-base-0-7-3`; el
    puente `experimento-a-puente-0-7-2` es evidencia histórica). La clave del proveedor se lee de
    `OPENKOS_OPENAI_API_KEY`, nunca se escribe. Es descriptivo: no toca `config/experiments.toml`
    ni `config/freeze.json`, y su informe se pide con
    `afg experiment a-report --c2-extraction <carpeta> --descriptive`. Repetir el comando
    reanuda la corrida.
    """
    import os
    import time

    from afg.experiments.extraction_batch import (
        BatchConflictError,
        batch_summary_lines,
        run_batch,
    )
    from afg.experiments.hosted_extraction import (
        HostedConfigError,
        HostedPreflightError,
        bridge_run_settings,
        hosted_manifest,
        hosted_run_name,
        hosted_run_settings,
        load_hosted_config,
        preflight,
        resolve_executable,
    )

    def refuse(message: str, code: int) -> typer.Exit:
        console.print(f"[bold red]{escape(message)}[/bold red]")
        return typer.Exit(code=code)

    config = load_hosted_config()
    if (model is not None) + bridge + local_baseline != 1:
        raise refuse("Indica exactamente uno: --model <etiqueta>, --bridge o --local-baseline.", 2)
    if model is not None and model not in config.models:
        raise refuse(f"Etiqueta desconocida {model!r}; válidas: {', '.join(config.models)}.", 2)
    local_mode = bridge or local_baseline
    if local_mode and (series or runs is not None or pilot):
        raise refuse(
            "--bridge y --local-baseline usan las series y las corridas de la config; "
            "no admiten otras.",
            2,
        )

    if bridge and config.bridge.openkos_version != config.required_version:
        raise refuse(
            f"El puente se hizo con OpenKOS {config.bridge.openkos_version} y es evidencia "
            f"histórica: el ejecutable actual es {config.required_version}, no se vuelve a correr.",
            2,
        )
    executable = resolve_executable(config, os.environ)
    if local_mode:
        if local_baseline:
            run_name = config.local_baseline.run_name
            series_ids = _evaluation_series()
            n_runs = config.local_baseline.runs
        else:
            run_name = config.bridge.run_name
            series_ids = list(config.bridge.series)
            n_runs = config.bridge.runs
        settings = bridge_run_settings(openkos_run_settings(), executable=executable)
    else:
        assert model is not None
        run_name = hosted_run_name(model, pilot=pilot)
        series_ids = list(
            dict.fromkeys(series or ([config.bridge.series[0]] if pilot else _evaluation_series()))
        )
        n_runs = runs if runs is not None else (1 if pilot else config.runs_per_model)
        settings = hosted_run_settings(config, model, executable=executable)

    partition_of = configured_partition_of()
    not_evaluation = [s for s in series_ids if partition_of(s) != "evaluation"]
    if not_evaluation:
        raise refuse(
            f"Esta extensión corre solo las series de evaluación; no lo son: "
            f"{', '.join(not_evaluation)}. No se llamó a ningún modelo.",
            1,
        )
    probe = make_provenance_probe()
    try:
        preflight(
            config,
            label=None if local_mode else model,
            executable=executable,
            runner=make_hosted_runner(),
            env=os.environ,
            ollama_models=probe.model_digests,
            ollama_version=probe.ollama_version,
            executable_exists=_executable_exists,
            bridge_model=settings.generative_model if local_mode else None,
        )
    except (HostedPreflightError, HostedConfigError) as exc:
        raise refuse(str(exc), 1) from exc

    digests = probe.model_digests() or {}
    local_models = [settings.embedding_model, *([settings.generative_model] if local_mode else [])]
    base_manifest = hosted_manifest(
        config,
        run_name=run_name,
        label=None if local_mode else model,
        series_ids=series_ids,
        n_runs=n_runs,
        settings=settings,
        pilot=pilot,
        local_baseline=local_baseline,
        git_commit=current_git_commit(),
        git_dirty=probe.git_dirty(),
        ollama_version=probe.ollama_version(),
        local_model_digests={
            name: digest
            for name, digest in digests.items()
            if name.removesuffix(":latest") in {m.removesuffix(":latest") for m in local_models}
        },
    )
    run_dir = EXPERIMENT_A_DIR / run_name
    console.print(
        f"{run_name}: {', '.join(series_ids)}, {n_runs} corrida(s) por serie -> {_short(run_dir)}"
    )
    started = time.monotonic()
    try:
        manifest = run_batch(
            make_hosted_adapter(OPENKOS_WORKSPACES_DIR / run_name, settings),
            run_dir=run_dir,
            workspace_root=OPENKOS_WORKSPACES_DIR / run_name,
            series_ids=series_ids,
            runs=n_runs,
            base_manifest=base_manifest,
            report=lambda line: console.print(escape(line)),
        )
    except BatchConflictError as exc:
        raise refuse(str(exc), 1) from exc
    for line in batch_summary_lines(manifest, elapsed_seconds=time.monotonic() - started):
        console.print(escape(line))
    console.print(f"Manifiesto en {_short(run_dir / 'manifest.json')}.")
    if manifest["status"] != "ok":
        raise typer.Exit(code=1)


@experiment_app.command("a-hosted-compare")
def experiment_a_hosted_compare(
    models: Annotated[
        list[str] | None,
        typer.Option("--models", help="Etiqueta a comparar; se repite. Por defecto, todas."),
    ] = None,
    include_bridge: Annotated[
        bool,
        typer.Option("--include-bridge", help="Agrega la verificación del puente de continuidad."),
    ] = False,
    pilot: Annotated[
        bool,
        typer.Option("--pilot", help="Compara las corridas piloto en vez de las completas."),
    ] = False,
    baseline: Annotated[
        str,
        typer.Option(
            "--baseline",
            help="Línea base: formal (corrida congelada), local (qwen3:8b con OpenKOS 0.7.3) "
            "o both (ambas).",
        ),
    ] = "both",
) -> None:
    """Compara cada modelo de pago con la línea base `qwen3:8b` (ADR 0026, decisiones 7 y 8).

    Hay dos líneas base: la formal (principal) y la local, `qwen3:8b` con OpenKOS 0.7.3
    (secundaria, enmienda del ADR). Con la local presente se agrega el efecto de versión
    (local contra formal), que no cuenta en el nivel Bonferroni.

    Bootstrap pareado por reunión de la diferencia (modelo - línea base) en precision, recall y
    F1, con nivel Bonferroni por los modelos de la config, solo sobre las series que cubre cada
    corrida. Agrega tiempo por reunión, extracciones completas, decisiones por reunión y costo.
    Escribe `comparacion.json` y `comparacion.csv` en `reports/experiment-a/hosted-comparison/`;
    las etiquetas sin carpeta se informan como «sin corrida». Es descriptivo.
    """
    from rich.table import Table

    from afg.experiments.hosted_comparison import (
        BASELINE_CHOICES,
        build_comparison,
        write_comparison,
    )
    from afg.experiments.hosted_extraction import load_hosted_config

    config = load_hosted_config()
    if baseline not in BASELINE_CHOICES:
        console.print(
            f"[bold red]--baseline debe ser uno de: {escape(', '.join(BASELINE_CHOICES))}."
            "[/bold red]"
        )
        raise typer.Exit(code=2)
    labels = list(dict.fromkeys(models)) if models else list(config.models)
    unknown = [label for label in labels if label not in config.models]
    if unknown:
        console.print(
            f"[bold red]Etiqueta(s) desconocida(s): {escape(', '.join(unknown))}; "
            f"válidas: {escape(', '.join(config.models))}.[/bold red]"
        )
        raise typer.Exit(code=2)

    def reference_of(series_id: str) -> Sequence[ReferenceDecision]:
        return load_series_reference(series_id, language="en").decisions

    try:
        payload = build_comparison(
            config=config,
            labels=labels,
            include_bridge=include_bridge,
            pilot=pilot,
            baseline=baseline,
            runs_root=EXPERIMENT_A_DIR,
            workspaces_root=OPENKOS_WORKSPACES_DIR,
            reference_of=reference_of,
            similarity=make_alignment_similarity(),
        )
    except (FileNotFoundError, NotAdjudicatedError, TranslationError) as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc

    table = Table(title="Extensión con modelos de pago: modelo - línea base (τ principal)")
    for column in (
        "Modelo", "Línea base", "Series", "Δ Precision", "Δ Recall", "Δ F1", "Veredicto", "Tiempo",
    ):  # fmt: skip
        table.add_column(column)
    primary = f"{float(payload['primary_tau']):.2f}"

    def add_row(label: str, base: str, block: dict[str, Any]) -> None:
        if block["status"] != "ok":
            table.add_row(label, base, "-", "-", "-", "-", block["status"], "-")
            return
        diff = block["taus"][primary]["diff"]

        def cell(name: str) -> str:
            low, high = diff[name]["interval"]
            return escape(f"{diff[name]['estimate']:+.3f} [{low:+.3f}, {high:+.3f}]")

        table.add_row(
            label,
            base,
            str(block["n_series"]),
            cell("precision"),
            cell("recall"),
            cell("f1"),
            block["verdict"],
            block["operation"]["time"]["verdict"],
        )

    for item in payload["candidates"]:
        if item["status"] != "ok":
            table.add_row(item["label"], "-", "-", "-", "-", "-", item["status"], "-")
            continue
        for name in ("formal", "local"):
            if f"vs_{name}" in item:
                add_row(item["label"], name, item[f"vs_{name}"])
    effect = payload["version_effect"]
    if effect is not None:
        add_row(f"{effect.get('label', 'qwen3:8b@0.7.3')} (efecto de versión)", "formal", effect)
    console.print(table)
    bridge = payload["bridge"]
    if bridge is not None:
        if bridge["status"] != "ok":
            console.print(f"Puente: {bridge['status']}.")
        else:
            console.print(
                "Puente de continuidad: "
                + (
                    "dentro del rango formal."
                    if bridge["all_inside"]
                    else "FUERA del rango formal."
                )
            )
    json_path, csv_path = write_comparison(payload, EXPERIMENT_A_DIR / "hosted-comparison")
    console.print(f"Escrito: {_short(json_path)} y {_short(csv_path)}.")


def _evaluation_series() -> list[str]:
    return list(load_corpus_config()["oe1"]["evaluation_series"])


def make_alignment_similarity() -> SimilarityFn:
    """Cosine similarity over the alignment embeddings (model from the config, cached per text)."""
    from afg.evaluation.alignment_analysis import embedding_similarity

    embedder = OllamaEmbedder.from_config()
    cache: dict[str, list[float]] = {}

    def embed(texts: Sequence[str]) -> list[list[float]]:
        missing = [t for t in dict.fromkeys(texts) if t not in cache]
        if missing:
            cache.update(zip(missing, embedder.embed(missing), strict=True))
        return [cache[t] for t in texts]

    return embedding_similarity(embed)


def _relations_series(run_root: Path, series: str | None) -> list[str]:
    """``--series`` as a list, or every series folder of the extraction run."""
    if series is not None:
        return list(dict.fromkeys(s.strip() for s in series.split(",") if s.strip()))
    return sorted(path.name for path in run_root.iterdir() if path.is_dir())


def _relations_summary_lines(report: dict[str, Any]) -> list[str]:
    def rate(proportion: dict[str, Any]) -> str:
        value = proportion["rate"]
        text = "n/d" if value is None else f"{value:.2f}"
        return f"{text} ({proportion['successes']}/{proportion['trials']})"

    pooled = report["pooled"]
    lines = [
        f"Series: {', '.join(report['series'])}; espacios puntuados: "
        f"{len(report['entries']) - report['n_errors']} de {len(report['entries'])}.",
        f"Relaciones de oro: {pooled['n_gold_links']} "
        f"(alineadas: {pooled['n_gold_links_aligned']}); "
        f"relaciones de la máquina: {pooled['n_machine_links']}.",
    ]
    for scope in ("end_to_end", "conditional"):
        existence = pooled[f"existence_{scope}"]
        label = "extremo a extremo" if scope == "end_to_end" else "condicionado a la alineación"
        lines.append(
            f"  Existencia ({label}): precisión {rate(existence['precision'])}, "
            f"recall {rate(existence['recall'])}."
        )
    lines.append(
        f"  Tipo (principal, extremo a extremo): {rate(pooled['type_principal']['end_to_end'])}; "
        f"dirección (principal, extremo a extremo): "
        f"{rate(pooled['direction_principal']['end_to_end'])}; "
        f"dirección desconocida: {rate(pooled['unknown_direction'])}."
    )
    return lines


@experiment_app.command("a-relations")
def experiment_a_relations(
    c2_extraction: Annotated[
        str,
        typer.Option(
            "--c2-extraction",
            help="`--run-name` de la corrida de `afg experiment a-batch` cuyos espacios de "
            "trabajo se puntúan (`data/interim/openkos/<corrida>/<SERIE>/run-<r>`).",
        ),
    ],
    series: Annotated[
        str | None,
        typer.Option(
            "--series",
            help="Series separadas por comas; por defecto, todas las de la corrida.",
        ),
    ] = None,
    run_revisions: Annotated[
        bool,
        typer.Option(
            "--run-revisions",
            help="Corre `openkos revisions --auto --all` en cada espacio antes de leerlo "
            "(gasta llamadas al modelo); sin esta opción solo lee lo ya calculado.",
        ),
    ] = False,
    tau: Annotated[
        float,
        typer.Option("--tau", min=0.0, max=1.0, help="Umbral de la alineación (ADR 0012)."),
    ] = TAU_PRINCIPAL,
) -> None:
    """Puntúa las relaciones temporales de OpenKOS contra las de oro (OE2, H2 y H3; ADR 0016).

    Por cada espacio de trabajo `run-r` lee las decisiones, las alinea con las de oro, lee los
    hallazgos de `openkos revisions` (`.openkos/findings.db`, solo lectura) y puntúa existencia,
    tipo y dirección en las variantes principal y de sensibilidad. Escribe
    `reports/experiment-a/<corrida>/relaciones.json`, que anota por serie qué referencia se usó
    (`adjudicated` o `single:<iniciales>`). Las series de evaluación exigen el registro de
    congelamiento.
    """
    import json
    import time

    from afg.experiments.relations_report import score_workspaces

    run_root = OPENKOS_WORKSPACES_DIR / c2_extraction
    if not run_root.is_dir():
        console.print(
            f"[bold red]No hay espacios de trabajo en {_short(run_root)}. Corre antes "
            f"`afg experiment a-batch --run-name {escape(c2_extraction)}`.[/bold red]"
        )
        raise typer.Exit(code=1)
    started = time.monotonic()
    series_ids = _relations_series(run_root, series)
    partition = _require_series_gate(series_ids)
    pinned = (
        require_pinned_environment(_openkos_models(), needs_openkos=True)
        if run_revisions
        else require_pinned_environment([configured_embedding_model()], needs_openkos=False)
    )
    reference_kinds: dict[str, str] = {}

    def _reference_of(series_id: str) -> Sequence[ReferenceDecision]:
        reference = load_series_reference(series_id, language="en")
        reference_kinds[series_id] = reference.source_kind
        return reference.decisions

    try:
        report = score_workspaces(
            run_name=c2_extraction,
            workspace_root=run_root,
            series_ids=series_ids,
            reference_of=_reference_of,
            gold_of=load_gold_pairs,
            reference_kind_of=reference_kinds.__getitem__,
            gold_kind_of=lambda s: gold_source(s).kind,
            similarity=make_alignment_similarity(),
            tau=tau,
            transcripts_dir=TRANSCRIPTS_DIR,
            runner=SubprocessRunner(),
            executable=openkos_run_settings().executable,
            run_revisions_first=run_revisions,
            report=lambda line: console.print(escape(line)),
            partition=partition,
        )
    except (FileNotFoundError, NotAdjudicatedError, TranslationError) as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    report.update(pinned)
    report.update(_run_provenance(), seconds=round(time.monotonic() - started, 3))
    out_path = EXPERIMENT_A_DIR / c2_extraction / "relaciones.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for entry in report["entries"]:
        if "error" in entry:
            console.print(
                f"[bold red]{entry['series']} run-{entry['run']}: "
                f"{escape(entry['error'])}[/bold red]"
            )
    for line in _relations_summary_lines(report):
        console.print(escape(line))
    console.print(f"Escrito: {_short(out_path)}.")
    if report["n_errors"]:
        raise typer.Exit(code=1)


def _is_hosted_extension(run_dir: Path) -> bool:
    """Whether the run's manifest marks it as the paid-model extension of ADR 0026."""
    import json

    try:
        manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
    except OSError, ValueError:
        return False
    return manifest.get("extension") == "hosted"


def _interval_cell(figures: dict[str, Any], metric: str) -> str:
    low, high = figures["intervals"][metric]
    return escape(f"{figures[metric]:.2f} [{low:.2f}, {high:.2f}]")


@experiment_app.command("a-report")
def experiment_a_report(
    c2_extraction: Annotated[
        str,
        typer.Option(
            "--c2-extraction",
            help="Carpeta de la corrida en `reports/experiment-a/` (`extracciones.jsonl` y "
            "`manifest.json` de `afg experiment a` o `a-batch`).",
        ),
    ],
    descriptive: Annotated[
        bool,
        typer.Option(
            "--descriptive",
            help="Vista descriptiva de una corrida de desarrollo, mixta o de evaluación que no "
            "coincide con el congelamiento: se guarda aparte (`informe-descriptivo.json`) y "
            "no es reportable.",
        ),
    ] = False,
) -> None:
    """Informe del Experimento A sobre una corrida guardada: precision, recall y F1 (OE2).

    Puntúa cada corrida contra la referencia en inglés y agrupa con intervalos por conglomerado
    de reunión (ADR 0011). Informa la curva completa sobre `tau_grid`, τ = 0,70 como principal
    y 0,75 y 0,80 como sensibilidades (ADR 0012), el ámbito de la misma reunión con la serie
    completa al lado, el rol mayoritario con cada rol al lado, el desglose por serie y por
    corrida, y las relaciones de `relaciones.json` si existe (`afg experiment a-relations`).
    Se niega a producir un informe reportable con series de desarrollo.
    """
    import json

    from rich.table import Table

    from afg.evaluation.scoring import DevelopmentResultError, interval_settings_from_config
    from afg.experiments.extraction_report import build_extraction_report
    from afg.experiments.extraction_runs import (
        MANIFEST_FILENAME,
        RECORDS_FILENAME,
        load_extraction_runs,
    )

    run_dir = EXPERIMENT_A_DIR / c2_extraction
    if not (run_dir / RECORDS_FILENAME).is_file() or not (run_dir / MANIFEST_FILENAME).is_file():
        console.print(
            f"[bold red]No hay una corrida guardada en {_short(run_dir)} "
            f"({RECORDS_FILENAME} y {MANIFEST_FILENAME}). Corre antes "
            f"`afg experiment a-batch --run-name {escape(c2_extraction)}`.[/bold red]"
        )
        raise typer.Exit(code=1)
    extension = _is_hosted_extension(run_dir)
    if extension and not descriptive:
        console.print(
            f"[bold red]{_short(run_dir)} es una extensión con modelos de pago (ADR 0026): "
            "solo tiene informe descriptivo. Usa --descriptive.[/bold red]"
        )
        raise typer.Exit(code=1)
    if not extension:
        _require_run_frozen(run_dir, descriptive=descriptive, check_questions=False)
    runs = load_extraction_runs([run_dir])
    relations_path = run_dir / "relaciones.json"
    relations = (
        json.loads(relations_path.read_text(encoding="utf-8")) if relations_path.is_file() else None
    )
    reference_kinds: dict[str, str] = {}

    def _reference_of(series_id: str) -> Sequence[ReferenceDecision]:
        reference = load_series_reference(series_id, language="en")
        reference_kinds[series_id] = reference.source_kind
        return reference.decisions

    try:
        report = build_extraction_report(
            run_name=c2_extraction,
            runs=runs,
            reference_of=_reference_of,
            similarity=make_alignment_similarity(),
            settings=interval_settings_from_config(),
            tau_grid=[float(t) for t in load_experiments_config()["alignment"]["tau_grid"]],
            tau_principal=TAU_PRINCIPAL,
            tau_sensitivity=TAU_SENSIBILIDAD,
            partition_of=configured_partition_of(),
            descriptive=descriptive,
            transcripts_dir=TRANSCRIPTS_DIR,
            reference_kinds=reference_kinds,
            relations=relations,
        )
    except DevelopmentResultError as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        console.print("Para explorar sin reportar, usar la opción --descriptive.")
        raise typer.Exit(code=1) from exc
    except (FileNotFoundError, NotAdjudicatedError, TranslationError) as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    report["reference_kinds"] = dict(reference_kinds)
    if extension:
        report["reportable"] = False  # descriptive extension: never replaces informe.json
        report["extension"] = "hosted"

    label = (
        "reportable" if report["reportable"] else f"DESCRIPTIVO, partición {report['partition']}"
    )
    table = Table(title=f"Experimento A, {c2_extraction} ({label}); misma reunión, IC por reunión")
    for column in ("τ", "Lectura", "Precision", "Recall", "F1", "F1, serie completa", "Piso nulo"):
        table.add_column(column)
    names = {"principal": "principal", "sensitivity": "sensibilidad", None: ""}
    for entry in report["curve"]:
        primary = entry["origin_meetings"]["pooled"]
        wide = entry["series"]["pooled"]
        floor = entry["null_coverage"]
        table.add_row(
            f"{entry['tau']:.2f}",
            names[entry["role"]],
            _interval_cell(primary, "precision"),
            _interval_cell(primary, "recall"),
            _interval_cell(primary, "f1"),
            _interval_cell(wide, "f1"),
            "-" if floor is None else f"{floor:.3f}",
        )
    console.print(table)
    console.print(
        f"Series: {', '.join(report['series'])}; corridas: {len(report['runs'])}; "
        f"IC del {report['interval']['confidence_level']:.0%} por conglomerado de reunión."
    )
    for warning in report["warnings"]:
        console.print(f"[yellow]{escape(warning)}[/yellow]")
    if report["relations"] is None:
        console.print(
            "[dim]Sin relaciones: no hay relaciones.json; se genera con "
            f"`afg experiment a-relations --c2-extraction {escape(c2_extraction)}`.[/dim]"
        )
    else:
        console.print(
            f"Relaciones incluidas de relaciones.json (τ = {report['relations']['tau']})."
        )
        gap = report["hypotheses"]["extraction_gap_relations_vs_decisions"]
        h3 = report["hypotheses"]["h3"]
        console.print(
            f"Brecha de extracción, relaciones frente a decisiones (complementaria, no es H2): "
            f"{gap['verdict']}; H3 (la dirección como modo de falla dominante): {h3['verdict']}."
        )

    target = run_dir / ("informe.json" if report["reportable"] else "informe-descriptivo.json")
    target.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    console.print(f"Escrito: {_short(target)}.")


@c3_app.command("build")
def c3_build(
    c2_extraction: Annotated[
        str,
        typer.Option(
            "--c2-extraction",
            help="`--run-name` de la corrida de `afg experiment a` de la que deriva la base: se "
            "copia el espacio `run-r` de cada serie y solo cambian las decisiones.",
        ),
    ],
    series: Annotated[
        str,
        typer.Option(
            "--series",
            help="Series separadas por comas (las de evaluación exigen el registro de "
            "congelamiento).",
        ),
    ],
    runs: Annotated[
        int | None,
        typer.Option("--runs", min=1, help="Corridas por serie (por defecto runs_per_config)."),
    ] = None,
    overwrite: Annotated[
        bool,
        typer.Option("--overwrite", help="Reemplaza los espacios C3 que ya existan."),
    ] = False,
) -> None:
    """Construye las bases de C3: la corrida de C2 con las decisiones de la anotación de oro.

    Por cada par (serie, corrida r) copia el espacio de trabajo `run-r` de la corrida de
    `afg experiment a` sin sus decisiones ni sus índices, escribe en `bundle/decisions/` las
    decisiones de la referencia adjudicada (en inglés, con las relaciones aceptadas como enlaces)
    y reindexa con `openkos reindex`. El resultado queda en
    `data/interim/openkos-c3/<corrida>/<serie>/run-<r>/`, con un `c3-manifest.json` que lista las
    decisiones escritas y las descartadas por no tener evidencia localizable (ADR 0013). No
    corre ningún modelo de extracción. Las series de evaluación exigen el registro de
    congelamiento.
    """
    series_ids = _batch_series(series, None)
    _require_series_gate(series_ids, runs=runs)
    pinned = require_pinned_environment([configured_embedding_model()], needs_openkos=True)
    budget = load_experiments_config()["shared_budget"]
    n_runs = runs if runs is not None else int(budget["runs_per_config"])

    pairs = [(s, r) for s in series_ids for r in range(n_runs)]
    for series_id, run in pairs:
        c2_workspace = OPENKOS_WORKSPACES_DIR / c2_extraction / series_id / f"run-{run}"
        if not (c2_workspace / "bundle").is_dir():
            console.print(
                f"[bold red]No hay espacio de trabajo de C2 para {series_id} run-{run} en "
                f"{_short(c2_workspace)}. Corre antes `afg experiment a-batch --run-name "
                f"{c2_extraction}` con al menos {n_runs} corrida(s).[/bold red]"
            )
            raise typer.Exit(code=1)
        target = OPENKOS_C3_WORKSPACES_DIR / c2_extraction / series_id / f"run-{run}"
        if target.exists() and not overwrite:
            console.print(
                f"[bold red]Ya existe {_short(target)}. Usa `--overwrite` para reemplazarlo."
                "[/bold red]"
            )
            raise typer.Exit(code=1)

    runner = SubprocessRunner()
    executable = openkos_run_settings().executable
    provenance = _run_provenance()
    failed = False
    for series_id in series_ids:
        try:
            reference = load_series_reference(series_id, language="en")
        except (FileNotFoundError, NotAdjudicatedError, TranslationError) as exc:
            console.print(f"[bold red]{escape(str(exc))}[/bold red]")
            raise typer.Exit(code=1) from exc
        try:
            relations = load_gold_relations(series_id)
            relations_kind = gold_relations_kind(series_id)
        except NotAdjudicatedError as exc:
            console.print(f"[bold red]{escape(str(exc))}[/bold red]")
            raise typer.Exit(code=1) from exc
        for run in range(n_runs):
            try:
                result = build_gold_workspace(
                    series_id=series_id,
                    c2_run=c2_extraction,
                    run=run,
                    c2_workspace=OPENKOS_WORKSPACES_DIR / c2_extraction / series_id / f"run-{run}",
                    target=OPENKOS_C3_WORKSPACES_DIR / c2_extraction / series_id / f"run-{run}",
                    reference=reference,
                    relations=relations,
                    relations_kind=relations_kind,
                    runner=runner,
                    executable=executable,
                    transcripts_dir=TRANSCRIPTS_DIR,
                    overwrite=overwrite,
                    pinned_environment=pinned,
                    provenance=provenance,
                )
            except (GoldWorkspaceExistsError, OpenKosError, FileNotFoundError, OSError) as exc:
                console.print(f"[bold red]{series_id} run-{run}: {escape(str(exc))}[/bold red]")
                failed = True
                continue
            noun = "decisión" if result.decisions_written == 1 else "decisiones"
            console.print(
                f"{series_id} run-{run}: {result.decisions_written} {noun} de oro, "
                f"{result.relations_written} relación(es) -> {_short(result.workspace)}"
            )
            for dropped in result.dropped:
                console.print(
                    f"  descartada {dropped.decision_id}: {dropped.reason} (ver manifiesto)"
                )
            if result.evidence_partial:
                console.print(
                    f"  evidencia parcial en {len(result.evidence_partial)} decisión(es): "
                    f"{', '.join(result.evidence_partial)}"
                )
    if failed:
        raise typer.Exit(code=1)


def make_provenance_probe(openkos_executable: str | None = None) -> ProvenanceProbe:
    """The probe that reads model digests and versions from the local machine.

    ``openkos_executable`` is the OpenKOS to ask for its version; omitted, the configured one
    (``AFG_OPENKOS_EXECUTABLE``, the pinned install).
    """
    return LiveProbe(openkos_executable=openkos_executable or get_settings().openkos_executable)


def require_pinned_environment(
    models: Sequence[str], *, needs_openkos: bool, ollama_version: str | None = None
) -> dict[str, Any]:
    """Stop the command (exit code 1) unless the installed environment is the pinned one.

    Call it before the first model call. ``models`` are the models the command uses and
    ``needs_openkos`` whether it runs OpenKOS. The returned record (``pinned_environment_ok`` and
    the pins) goes into the manifest of the run. There is no bypass: fix the environment or, as a
    reviewed decision, the pins in ``[pinned_environment]`` of ``config/experiments.toml``.

    ``ollama_version`` is only given by the extension environment (ADR 0026, fourth amendment):
    it replaces the pinned Ollama version, never the model digests.
    """
    try:
        return check_pinned_environment(
            make_provenance_probe(),
            models=models,
            needs_openkos=needs_openkos,
            ollama_version=ollama_version,
        )
    except (PinnedEnvironmentError, ValueError) as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc


def _openkos_models() -> list[str]:
    """Every model an OpenKOS workspace command may route to (extraction, revisions, embeddings)."""
    budget = load_experiments_config()["shared_budget"]
    return [
        str(budget["generative_model"]),
        str(budget["sufficiency_model"]),
        configured_embedding_model(),
    ]


JUDGE_ORDER: PresentationOrder = "reference_first"
JUDGE_TEMPERATURE = 0.0
"""The judge configuration of the calibration's primary run (reference first, temperature 0)."""

FORMAL_B_RUN_PREFIX = "experimento-b-formal"
"""Run names of the frozen formal Experiment B; the extension environment never writes to them."""

C2_EXTRACTION_REQUIRED = (
    "Las condiciones C2 y C3 necesitan `--c2-extraction <nombre>`: el `--run-name` de la corrida "
    "de `afg experiment a` cuyos espacios de trabajo de OpenKOS consultan (C3, los que derivó "
    "`afg c3 build`)."
)

EXPERIMENT_B_CONDITIONS: tuple[str, ...] = ("c0", "c1", "c2", "c3")
"""Condition ids ``--conditions`` knows; C0 (closed-book, no retrieval) joined the formal run by
ADR 0019 and is the reference without retrieval, not one of the three conditions of the main
comparison."""


def experiment_b_settings(runs: int | None) -> RunSettings:
    """Run settings of Experiment B from ``[shared_budget]``; ``runs`` defaults to the config."""
    budget = load_experiments_config()["shared_budget"]
    return RunSettings(
        generative_model=str(budget["generative_model"]),
        temperature=float(budget["temperature"]),
        base_seed=int(budget["seed"]),
        runs=runs if runs is not None else int(budget["runs_per_config"]),
        judge_model=get_settings().judge_model,
        judge_order=JUDGE_ORDER,
        judge_seed=int(budget["seed"]),
        judge_temperature=JUDGE_TEMPERATURE,
    )


def make_judge_backend() -> OllamaJudgeBackend:
    """The production judge backend, with the reasoning setting of ``[judge.calibration.think]``."""
    return OllamaJudgeBackend(think=load_think_settings())


def make_c2_condition(extraction_run: str) -> CompiledAutoCondition:
    """C2 wired to the workspaces of the ``afg experiment a`` run ``extraction_run``.

    Raises:
        ValueError: that run has no workspaces under ``data/interim/openkos/``.
    """
    base_dir = OPENKOS_WORKSPACES_DIR
    if not (base_dir / extraction_run).is_dir():
        raise ValueError(
            f"No hay espacios de trabajo de OpenKOS de la corrida {extraction_run!r} en "
            f"{_short(base_dir)}. Genéralos antes con `afg experiment a --run-name "
            f"{extraction_run}`."
        )
    return CompiledAutoCondition(
        runner=SubprocessRunner(),
        settings=openkos_run_settings(),
        extraction_run=extraction_run,
        base_dir=base_dir,
        transcripts_dir=TRANSCRIPTS_DIR,
    )


def _load_derivation(derived_run: str, source_kind: str) -> DerivedManifest:
    """The derivation ``derived_run`` of the given kind, checked against the run's base seed.

    Raises:
        ValueError: it does not exist, it is of the other kind (a C2 derivation is never queried
            as C3 and the other way round) or it was made with another base seed.
    """
    try:
        derived = load_derived_manifest(OPENKOS_QUERY_WORKSPACES_DIR / derived_run)
    except FileNotFoundError as exc:
        flag = " --source-kind c3" if source_kind == SOURCE_KIND_C3 else ""
        raise ValueError(
            f"No hay espacios de trabajo derivados {derived_run!r} en "
            f"{_short(OPENKOS_QUERY_WORKSPACES_DIR)}. Derívalos antes con `afg experiment "
            f"b-derive --source <corrida-de-extraccion>{flag} --name {derived_run}`."
        ) from exc
    if derived.source_kind != source_kind:
        wanted, found = source_kind.upper(), derived.source_kind.upper()
        flag = "--c3-derived" if derived.source_kind == SOURCE_KIND_C3 else "--c2-derived"
        raise ValueError(
            f"La derivación {derived_run!r} es de {found} y se pidió como {wanted}: "
            f"consúltala con `{flag}`."
        )
    base_seed = openkos_run_settings().base_seed
    if derived.settings.get("base_seed") != base_seed:
        raise ValueError(
            f"La derivación {derived_run!r} usa la semilla base {derived.settings.get('base_seed')}"
            f" y [shared_budget] fija {base_seed}: el seed de cada espacio no coincidiría "
            "con el de la corrida. Deriva de nuevo con `--overwrite`."
        )
    return derived


def make_c2_derived_condition(derived_run: str) -> CompiledAutoCondition:
    """C2 wired to the query workspaces ``afg experiment b-derive`` derived (ADR 0026, am. 3).

    The condition queries with the OpenKOS executable recorded in the derivation, the version
    that compiled the workspaces.

    Raises:
        ValueError: the derivation does not exist, is not a C2 derivation or was made with
            another base seed.
    """
    derived = _load_derivation(derived_run, SOURCE_KIND_C2)
    return CompiledAutoCondition(
        runner=SubprocessRunner(),
        settings=replace(openkos_run_settings(), executable=derived.executable),
        extraction_run=derived_run,
        base_dir=OPENKOS_QUERY_WORKSPACES_DIR,
        transcripts_dir=TRANSCRIPTS_DIR,
    )


def make_c3_derived_condition(derived_run: str) -> CompiledGoldCondition:
    """C3 wired to the C3 bases ``afg experiment b-derive --source-kind c3`` derived (ADR 0027).

    The condition queries with the OpenKOS executable recorded in the derivation, the version
    that compiled the bases, and requires the ``c3-manifest.json`` the derivation kept.

    Raises:
        ValueError: the derivation does not exist, is not a C3 derivation or was made with
            another base seed.
    """
    derived = _load_derivation(derived_run, SOURCE_KIND_C3)
    return CompiledGoldCondition(
        runner=SubprocessRunner(),
        settings=replace(openkos_run_settings(), executable=derived.executable),
        extraction_run=derived_run,
        base_dir=OPENKOS_QUERY_WORKSPACES_DIR,
        transcripts_dir=TRANSCRIPTS_DIR,
    )


def make_c3_condition(extraction_run: str) -> CompiledGoldCondition:
    """C3 wired to the workspaces ``afg c3 build`` derived from the run ``extraction_run``.

    Raises:
        ValueError: that run has no C3 workspaces under ``data/interim/openkos-c3/``.
    """
    base_dir = OPENKOS_C3_WORKSPACES_DIR
    if not (base_dir / extraction_run).is_dir():
        raise ValueError(
            f"No hay espacios de trabajo de C3 derivados de la corrida {extraction_run!r} en "
            f"{_short(base_dir)}. Constrúyelos antes con `afg c3 build --c2-extraction "
            f"{extraction_run} --series <SERIE>`."
        )
    unfinished = sorted(
        workspace.relative_to(base_dir / extraction_run).as_posix()
        for workspace in (base_dir / extraction_run).glob("*/run-*")
        if not (workspace / C3_MANIFEST_NAME).is_file()
    )
    if unfinished:
        raise ValueError(
            f"Los espacios de trabajo de C3 {', '.join(unfinished)} no tienen {C3_MANIFEST_NAME}: "
            "`afg c3 build` no terminó de escribirlos. Reconstrúyelos con `afg c3 build "
            f"--c2-extraction {extraction_run} --series <SERIE> --overwrite`."
        )
    return CompiledGoldCondition(
        runner=SubprocessRunner(),
        settings=openkos_run_settings(),
        extraction_run=extraction_run,
        base_dir=base_dir,
        transcripts_dir=TRANSCRIPTS_DIR,
    )


def make_experiment_b_condition(
    condition_id: str, *, c2_extraction: str | None = None
) -> Condition:
    """The condition ``condition_id`` wired from the config (C0, C1, C2 and C3).

    ``c2_extraction`` is the ``--run-name`` of the ``afg experiment a`` run C2 queries and the
    one the C3 workspaces derive from.
    """
    if condition_id == "c0":
        return make_closed_book_condition()
    if condition_id == "c1":
        return make_c1_condition()
    if condition_id == "c2":
        if c2_extraction is None:
            raise ValueError(C2_EXTRACTION_REQUIRED)
        return make_c2_condition(c2_extraction)
    if condition_id == "c3":
        if c2_extraction is None:
            raise ValueError(C2_EXTRACTION_REQUIRED)
        return make_c3_condition(c2_extraction)
    raise ValueError(f"La condición {condition_id.upper()} no está disponible.")


@freeze_app.command("write")
def freeze_write(
    adr: Annotated[
        str, typer.Option("--adr", help="Número del ADR de congelamiento, por ejemplo 0023.")
    ],
    commit: Annotated[
        str | None,
        typer.Option("--commit", help="Hash completo del código congelado (por defecto, HEAD)."),
    ] = None,
    series: Annotated[
        str | None,
        typer.Option(
            "--series",
            help="Series a congelar, separadas por coma (por defecto, las 14 de [oe1]).",
        ),
    ] = None,
    output: Annotated[
        Path, typer.Option("--output", help="Dónde escribir el registro.")
    ] = FREEZE_PATH,
) -> None:
    """Escribe el registro de congelamiento que habilita las series de evaluación.

    Guarda el ADR, el commit del código, la huella SHA-256 de `config/experiments.toml`, del
    banco de preguntas, de `config/corpus.toml` y `config/annotation.toml`, el manifiesto de las
    transcripciones congeladas (número de archivos y huella única) y, por serie, de la referencia
    de decisiones, la de relaciones y la traducción `<SERIE>.reference-en.csv`, más los valores
    de `[pinned_environment]`. Lo usa el
    mantenedor al cerrar el ADR de congelamiento; no sobrescribe un registro existente (cambiarlo
    exige un ADR nuevo). No llama a ningún modelo.
    """
    oe1 = load_corpus_config()["oe1"]
    chosen = (
        [s.strip() for s in series.split(",") if s.strip()]
        if series
        else [*oe1["development_series"], *oe1["evaluation_series"]]
    )
    frozen_commit = commit or current_git_commit()
    if frozen_commit is None:
        console.print("[bold red]No se pudo leer HEAD; indica --commit.[/bold red]")
        raise typer.Exit(code=1)
    try:
        write_freeze_record(output, FreezeSources(), series=chosen, adr=adr, commit=frozen_commit)
    except FreezeError as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    console.print(
        f"Registro de congelamiento (ADR {escape(adr)}, {len(chosen)} series) escrito en "
        f"{_short(output)}. Revísalo y súbelo junto con el ADR."
    )


def _validation_inputs(run_name: str, series: str | None) -> tuple[Path, list[str]]:
    """The run directory and the series pooled in the manual validation.

    Default: every evaluation series of the run's manifest, or its single series for a
    development run. ``series`` is a comma list that overrides it.
    """
    import json

    from afg.experiments.freeze import manifest_series

    run_dir = EXPERIMENT_A_DIR / run_name
    if not (run_dir / "manifest.json").is_file():
        console.print(f"[bold red]No existe la corrida {_short(run_dir)}.[/bold red]")
        raise typer.Exit(code=1)
    if series is not None:
        chosen = [s.strip() for s in series.split(",") if s.strip()]
    else:
        listed = manifest_series(json.loads((run_dir / "manifest.json").read_text("utf-8")))
        partition_of = configured_partition_of()
        chosen = [s for s in listed if partition_of(s) == "evaluation"]
        if not chosen and len(listed) == 1:
            chosen = listed
    if not chosen or len(set(chosen)) != len(chosen):
        console.print(
            "[bold red]No se pudo decidir las series de la validación: indica `--series` "
            "(lista separada por comas, sin repetir).[/bold red]"
        )
        raise typer.Exit(code=1)
    _require_series_gate(chosen, allow_mixed=False)
    return run_dir, chosen


def _validation_paths(run_name: str, hoja: Path | None, clave: Path | None) -> tuple[Path, Path]:
    """Sheet (``data/processed``) and key (``data/interim``, gitignored: the validator never
    sees it) of a run's manual validation."""
    return (
        hoja or VALIDATION_DIR / f"{run_name}.manual.csv",
        clave or VALIDATION_KEY_DIR / f"{run_name}.clave.json",
    )


@experiment_app.command("a-validacion-hoja")
def experiment_a_validacion_hoja(
    run_name: Annotated[
        str, typer.Option("--run-name", help="Corrida guardada en reports/experiment-a/.")
    ],
    series: Annotated[
        str | None,
        typer.Option(
            "--series",
            help="Series de la muestra, separadas por comas (por defecto, las series de "
            "evaluación del manifiesto, o la única serie de una corrida de desarrollo).",
        ),
    ] = None,
    corrida: Annotated[int, typer.Option("--corrida", min=0, help="Repetición de la corrida.")] = 0,
    tau: Annotated[
        float,
        typer.Option("--tau", min=0.0, max=1.0, help="Umbral de la alineación automática."),
    ] = TAU_PRINCIPAL,
    hoja: Annotated[
        Path | None, typer.Option("--hoja", help="Dónde escribir la hoja ciega.")
    ] = None,
    clave: Annotated[Path | None, typer.Option("--clave", help="Dónde escribir la clave.")] = None,
    force: Annotated[
        bool, typer.Option("--force", help="Sobrescribe aunque la hoja ya tenga etiquetas.")
    ] = False,
) -> None:
    """Crea la hoja ciega de validación manual de la alineación (paso 3 del protocolo, issue #240).

    Toma una corrida guardada del Experimento A y la referencia en inglés de la serie, alinea
    con τ (0,70 por defecto) y arma una muestra de pares (decisión extraída, decisión de
    referencia) de la misma reunión: la mitad son pares que la alineación automática empareja y
    la otra mitad, pares cercanos que descarta. Tamaño, semilla y reparto salen de
    `config/experiments.toml`. La hoja no muestra similitud ni qué decidió la alineación; eso queda
    en la clave. Con varias series los pares se juntan en un solo conjunto y la muestra sale de
    él; cada fila indica su serie. Si el conjunto tiene menos pares que la muestra, se niega.
    La clave queda en `data/interim/alignment-validation/` (fuera del repositorio) para que
    quien valida no la vea. Calcula embeddings, no llama al modelo generativo.
    """

    run_dir, series_ids = _validation_inputs(run_name, series)
    sheet_path, key_path = _validation_paths(run_name, hoja, clave)
    cfg = load_validation_config()
    try:
        require_pinned_environment([configured_embedding_model()], needs_openkos=False)
        similarity = make_alignment_similarity()
        pairs = []
        for serie in series_ids:
            predicted = load_run_decisions(run_dir, series=serie, run=corrida)
            reference = load_series_reference(serie, language="en").decisions
            pairs += [
                replace(p, serie=serie)
                for p in candidate_pairs(
                    reference, predicted, similarity, tau=tau, floor=cfg.similarity_floor
                )
            ]
        sample = draw_validation_sample(
            pairs, sample_size=cfg.sample_size, matched_share=cfg.matched_share, seed=cfg.seed
        )
        records = run_dir / "extracciones.jsonl"
        write_validation_files(
            sample,
            sheet_path=sheet_path,
            key_path=key_path,
            source={
                "run_name": run_name,
                "series": series_ids,
                "run": corrida,
                "records": records.name,
                "sha256": source_sha256(records),
                "n_candidate_pairs": len(pairs),
                "n_automatic_matches": sum(p.auto_match for p in pairs),
            },
            tau=tau,
            seed=cfg.seed,
            force=force,
        )
    except ManualValidationSheetLabeledError as exc:
        console.print(
            f"[bold red]{_short(sheet_path)} ya tiene etiquetas; no se sobrescribió nada."
            "[/bold red] Usa `--force` solo si se quiere descartarlas."
        )
        raise typer.Exit(code=1) from exc
    except (
        ManualValidationError,
        NotAdjudicatedError,
        TranslationError,
        CsvFormatError,
        FileNotFoundError,
    ) as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    console.print(
        f"Escrito {_short(sheet_path)} con {len(sample)} pares sin etiquetas y "
        f"{_short(key_path)} (no abrir hasta terminar). Se llena `same` con si/no. Luego: "
        f"`uv run afg experiment a-validacion-puntaje --run-name {escape(run_name)}`."
    )


@experiment_app.command("a-validacion-puntaje")
def experiment_a_validacion_puntaje(
    run_name: Annotated[
        str | None, typer.Option("--run-name", help="Corrida guardada en reports/experiment-a/.")
    ] = None,
    hoja: Annotated[Path | None, typer.Option("--hoja", help="Hoja llena.")] = None,
    clave: Annotated[Path | None, typer.Option("--clave", help="Clave de la hoja.")] = None,
    salida: Annotated[
        Path | None, typer.Option("--salida", help="Dónde guardar el resultado (JSON).")
    ] = None,
) -> None:
    """Calcula la concordancia entre la alineación automática y la manual (paso 3, issue #240).

    Exige todas las etiquetas si/no. Reporta la concordancia del protocolo
    (`alignment.concordance`: pares coincidentes entre las dos alineaciones sobre su unión), el
    acuerdo observado, la matriz de confusión y cuántos pares confirmó la persona en cada
    grupo. No define umbral de aprobación. Lee la clave de `data/interim/alignment-validation/`
    y la copia en el resultado, que queda en `reports/experiment-a/<corrida>/`.
    """
    import json

    if run_name is None and (hoja is None or clave is None or salida is None):
        console.print(
            "[bold red]Indica `--run-name`, o bien `--hoja`, `--clave` y `--salida`.[/bold red]"
        )
        raise typer.Exit(code=1)
    sheet_path, key_path, out_path = hoja, clave, salida
    if run_name is not None:
        if not (EXPERIMENT_A_DIR / run_name / "manifest.json").is_file():
            console.print(
                f"[bold red]No existe la corrida {_short(EXPERIMENT_A_DIR / run_name)}.[/bold red]"
            )
            raise typer.Exit(code=1)
        sheet_path, key_path = _validation_paths(run_name, hoja, clave)
        out_path = salida or EXPERIMENT_A_DIR / run_name / "validacion-manual.json"
    assert sheet_path is not None and key_path is not None and out_path is not None
    for needed in (sheet_path, key_path):
        if not needed.exists():
            console.print(
                f"[bold red]No existe {_short(needed)}.[/bold red] Créala con "
                "`uv run afg experiment a-validacion-hoja`."
            )
            raise typer.Exit(code=1)
    try:
        result = score_validation(sheet_path, key_path)
    except (ManualValidationError, CsvFormatError) as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    confirmed, missed = result["automatic_confirmed"], result["automatic_missed"]
    console.print(
        f"Concordancia automática-manual (τ = {result['tau']}): {result['concordance']:.3f} "
        f"sobre {result['n']} pares; acuerdo {result['n_agree']}/{result['n']} "
        f"({result['observed_agreement']:.1%})."
    )
    console.print(
        f"  Emparejados por la alineación: {confirmed['n_manual_yes']}/{confirmed['n']} "
        f"confirmados a mano. No emparejados: {missed['n_manual_yes']}/{missed['n']} "
        "que la persona sí empareja."
    )
    console.print(f"Guardado en {_short(out_path)}.")


@experiment_app.command("b-hosted-compare")
def experiment_b_hosted_compare(
    models: Annotated[
        list[str] | None,
        typer.Option("--models", help="Etiqueta a comparar; se repite. Por defecto, todas."),
    ] = None,
    formal_run: Annotated[
        str,
        typer.Option("--formal-run", help="Corrida formal del Experimento B (C1 y C2 formales)."),
    ] = "experimento-b-formal",
    c1_run: Annotated[
        str,
        typer.Option(
            "--c1-run",
            help="C1 de control con la infraestructura de la extensión (Ollama 0.40.16): "
            "referencia de la comparación principal (ADR 0026, enmienda 4).",
        ),
    ] = "experimento-b-c1-ollama-0-40-16",
    base_run: Annotated[
        str,
        typer.Option(
            "--base-run", help="Corrida de C2 sobre la línea base `qwen3:8b` con OpenKOS 0.7.3."
        ),
    ] = "experimento-b-base-0-7-3",
) -> None:
    """Compara las respuestas de C2 con cada extractor de pago frente a C1 (ADR 0026, enm. 3 y 4).

    Para cada modelo toma `reports/experiment-b/experimento-b-hosted-<etiqueta>/` y calcula, con
    el bootstrap pareado del criterio D16 y nivel Bonferroni `1 - alpha/6`, la diferencia de
    corrección en E3 de «C2 con ese extractor - C1 actual» (`--c1-run`, Ollama 0.40.16):
    «supera a C1», «no se distingue de C1» o «queda bajo C1». Agrega la misma diferencia frente a
    C1 formal, a C2 formal y a C2 de la línea base 0.7.3, el efecto de infraestructura («C1 actual
    - C1 formal», por estrato y en E3 al 95 % nominal, fuera del Bonferroni) y, por estrato,
    corrección, abstención, `evidence_supported`, `citation_correct`, H4 y tiempo de respuesta.
    Las corridas que no existen se informan como «pendiente». Escribe
    `respuestas-comparacion.json` y `.csv` en
    `reports/experiment-b/hosted-comparison/`. Es descriptivo y no llama a ningún modelo.
    """
    from rich.table import Table

    from afg.evaluation.scoring import DevelopmentResultError, interval_settings_from_config
    from afg.experiments.hosted_answers import (
        AnswerComparisonSpec,
        answer_run_name,
        build_answer_comparison,
        write_answer_comparison,
    )
    from afg.experiments.hosted_extraction import load_hosted_config
    from afg.experiments.runner import RECORDS_FILE, load_records

    config = load_hosted_config()
    labels = list(dict.fromkeys(models)) if models else list(config.models)
    unknown = [label for label in labels if label not in config.models]
    if unknown:
        console.print(
            f"[bold red]Etiqueta(s) desconocida(s): {escape(', '.join(unknown))}; "
            f"válidas: {escape(', '.join(config.models))}.[/bold red]"
        )
        raise typer.Exit(code=2)
    spec = AnswerComparisonSpec(
        models=tuple(config.models),
        family_alpha=config.comparison.family_alpha,
        interval=interval_settings_from_config(),
        min_questions=configured_minimums(
            int(load_experiments_config()["question_bank"]["min_questions"])
        ),
        formal_run=formal_run,
        base_run=base_run,
        c1_run=c1_run,
    )
    runs = {formal_run, base_run, c1_run, *(answer_run_name(label) for label in labels)}
    records = {
        name: load_records(EXPERIMENT_B_DIR / name / RECORDS_FILE, latest_only=True) or None
        for name in runs
    }
    try:
        payload = build_answer_comparison(records, spec, only=labels)
    except DevelopmentResultError as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    json_path, csv_path = write_answer_comparison(payload, EXPERIMENT_B_DIR / "hosted-comparison")

    table = Table(
        title=f"C2 con cada extractor frente a C1 actual, E3 (nivel {spec.level:.4f}, descriptivo)"
    )
    for column in ("Modelo", "Corrida", "Diferencia", "IC", "Veredicto"):
        table.add_column(column)
    entries = {**payload["models"], "línea base 0.7.3": payload["baseline_0_7_3"]}
    for label, entry in entries.items():
        primary = entry.get("primary", {})
        if entry["status"] != "ok" or primary.get("status") != "ok":
            reason = entry.get("reason") or primary.get("reason", "")
            table.add_row(label, entry["run"], "pendiente", "", escape(str(reason)))
            continue
        table.add_row(
            label,
            entry["run"],
            f"{primary['difference']:+.3f}",
            f"[{primary['lower']:+.3f}, {primary['upper']:+.3f}]",
            primary["verdict"],
        )
    console.print(table)
    effect = payload["infrastructure_effect"]
    if effect["status"] == "ok":
        found = effect["comparison"]
        console.print(
            f"Efecto de infraestructura (C1 actual - C1 formal, E3, nivel "
            f"{effect['level']:.2f}): {found['difference']:+.3f} "
            f"[{found['lower']:+.3f}, {found['upper']:+.3f}]"
        )
    else:
        console.print(f"Efecto de infraestructura: pendiente ({escape(effect['reason'])}).")
    for label, entry in entries.items():
        for warning in entry.get("warnings", []):
            console.print(f"[yellow]{escape(label)}: {escape(warning)}[/yellow]")
    console.print(f"Guardado en {_short(json_path)} y {_short(csv_path)}.")


@experiment_app.command("b-sufficiency-compare")
def experiment_b_sufficiency_compare(
    c2_relaxed: Annotated[
        str, typer.Option("--c2-relaxed", help="Corrida de C2 con el chequeo relajado.")
    ],
    c2_strict: Annotated[
        str, typer.Option("--c2-strict", help="Corrida de C2 con el chequeo activo.")
    ],
    c3_relaxed: Annotated[
        str, typer.Option("--c3-relaxed", help="Corrida de C3 con el chequeo relajado.")
    ],
    c3_strict: Annotated[
        str, typer.Option("--c3-strict", help="Corrida de C3 con el chequeo activo.")
    ],
    c1_run: Annotated[
        str,
        typer.Option("--c1", help="C1 con la infraestructura actual (Ollama 0.40.16)."),
    ] = "experimento-b-c1-ollama-0-40-16",
    c2_formal: Annotated[
        str, typer.Option("--c2-formal", help="Corrida formal con C2 estricto (Ollama 0.32.9).")
    ] = "experimento-b-formal",
    c3_formal: Annotated[
        str, typer.Option("--c3-formal", help="Corrida formal con C3 estricto (Ollama 0.32.9).")
    ] = "experimento-b-formal",
) -> None:
    """Compara C2 y C3 con el chequeo de suficiencia relajado frente al activo (ADR 0027).

    Lee `reports/experiment-b/<corrida>/` de cada corrida y valida que el `sufficiency_check`
    de su manifiesto corresponda a su rol, que las preguntas coincidan y que C1 y las cuatro
    corridas compartan entorno y versión de Ollama. La comparación principal es «relajado -
    estricto» por condición en E1-E3 juntos (bootstrap por preguntas del criterio D16, nivel
    97,5 %), con dos diferencias, la corrección y la tasa de respuestas sin respaldo, y el
    veredicto «mejora», «cambia abstenciones por respuestas sin respaldo», «empeora» o «sin
    diferencia demostrada». Agrega, al 95 %, el descriptivo por estrato (E4 aparte) y las
    diferencias frente a C1, frente a la corrida formal estricta y «C3 relajado - C2 relajado».
    Escribe `comparacion.json` y `.csv` en `reports/experiment-b/sensibilidad-suficiencia/`.
    Es descriptivo y no llama a ningún modelo.
    """
    import json

    from rich.table import Table

    from afg.evaluation.scoring import DevelopmentResultError, interval_settings_from_config
    from afg.experiments.runner import MANIFEST_FILE, RECORDS_FILE, load_records
    from afg.experiments.sufficiency_sensitivity import (
        SensitivityPairingError,
        SensitivityRun,
        SensitivitySpec,
        build_sensitivity,
        write_sensitivity,
    )

    names = {
        "c2_relaxed": c2_relaxed,
        "c2_strict": c2_strict,
        "c3_relaxed": c3_relaxed,
        "c3_strict": c3_strict,
        "c1": c1_run,
        "c2_formal": c2_formal,
        "c3_formal": c3_formal,
    }
    runs: dict[str, SensitivityRun] = {}
    for role, name in names.items():
        folder = EXPERIMENT_B_DIR / name
        records = load_records(folder / RECORDS_FILE, latest_only=True)
        if not records:
            console.print(
                f"[bold red]{role}: no hay registros en {escape(_short(folder))}.[/bold red]"
            )
            raise typer.Exit(code=1)
        manifest_path = folder / MANIFEST_FILE
        manifest = (
            json.loads(manifest_path.read_text(encoding="utf-8"))
            if manifest_path.is_file()
            else None
        )
        runs[role] = SensitivityRun(name=name, records=records, manifest=manifest)
    spec = SensitivitySpec(interval=interval_settings_from_config())
    try:
        payload = build_sensitivity(runs, spec)
    except (SensitivityPairingError, DevelopmentResultError) as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    json_path, csv_path = write_sensitivity(payload, EXPERIMENT_B_DIR / "sensibilidad-suficiencia")

    level = payload["principal"]["level"]
    table = Table(title=f"Chequeo de suficiencia: relajado - estricto, E1-E3 (nivel {level:.3f})")
    for column in ("Condición", "Δ corrección", "Δ sin respaldo", "Veredicto"):
        table.add_column(column)
    for condition, entry in payload["principal"]["conditions"].items():
        correct, unsupported = entry["correct"], entry["unsupported_answer_rate"]
        table.add_row(
            condition,
            f"{correct['difference']:+.3f} [{correct['lower']:+.3f}, {correct['upper']:+.3f}]",
            f"{unsupported['difference']:+.3f} "
            f"[{unsupported['lower']:+.3f}, {unsupported['upper']:+.3f}]",
            entry["verdict"],
        )
    console.print(table)
    console.print(f"Guardado en {_short(json_path)} y {_short(csv_path)}.")


@experiment_app.command("b-derive")
def experiment_b_derive(
    source: Annotated[
        str,
        typer.Option(
            "--source",
            help="`--run-name` de la corrida de extracción cuyos espacios de trabajo se derivan "
            "(en `data/interim/openkos/`): un modelo de pago, la línea base 0.7.3 o la formal. "
            "Con `--source-kind c3`, la corrida de la que `afg c3 build` compiló las bases "
            "(en `data/interim/openkos-c3/`).",
        ),
    ],
    source_kind: Annotated[
        str,
        typer.Option(
            "--source-kind",
            help="`c2` (por defecto): espacios de `afg experiment a`. `c3`: bases de `afg c3 "
            "build` (issue #337, ADR 0027); se consultan con `afg experiment b --conditions c3 "
            "--c3-derived`.",
        ),
    ] = SOURCE_KIND_C2,
    name: Annotated[
        str | None,
        typer.Option(
            "--name",
            help="Nombre de la carpeta derivada en `data/interim/openkos-query/` (por defecto "
            "`<corrida>-consulta`, o `<corrida>-consulta-sin-suficiencia`; con `--source-kind "
            "c3`, `<corrida>-c3-consulta` y `<corrida>-c3-consulta-sin-suficiencia`).",
        ),
    ] = None,
    sufficiency_check: Annotated[
        bool,
        typer.Option(
            "--sufficiency-check/--no-sufficiency-check",
            help="Deja activo (por defecto) o relaja el chequeo de suficiencia de `openkos query` "
            "en los espacios derivados.",
        ),
    ] = True,
    openkos_executable: Annotated[
        str | None,
        typer.Option(
            "--openkos-executable",
            help="Ejecutable de la versión de OpenKOS que compiló la corrida. Por defecto se "
            "elige por la versión de sus manifiestos: la fijada (formal) o la de la extensión "
            "(0.7.3, `AFG_HOSTED_OPENKOS_EXECUTABLE`).",
        ),
    ] = None,
    context_window: Annotated[
        int | None,
        typer.Option(
            "--context-window",
            min=1,
            help="`context_window` de la consulta (por defecto `[shared_budget] "
            "context_window_tokens`, el de la corrida formal).",
        ),
    ] = None,
    series: Annotated[
        list[str] | None,
        typer.Option("--series", help="Solo esta serie; se repite. Por defecto, todas."),
    ] = None,
    overwrite: Annotated[
        bool, typer.Option("--overwrite", help="Reemplaza una carpeta derivada que ya existe.")
    ] = False,
) -> None:
    """Deriva espacios de trabajo de consulta desde una corrida de extracción (ADR 0026, enm. 3).

    Copia los espacios de la corrida a `data/interim/openkos-query/<nombre>/` sin tocar el
    original y cambia solo la configuración de consulta de cada `openkos.yaml`: backend
    `ollama` (sin `base_url`, `embedding_base_url` ni `reasoning_effort`, así no se llama a
    ningún proveedor), `qwen3:8b`, la temperatura y la semilla `seed + r` de la corrida formal y
    el `context_window` de C2 formal. Los objetos extraídos y los índices no cambian. Con
    `--no-sufficiency-check` además relaja el chequeo de suficiencia (issue #337). Registra en
    `derived-manifest.json` el ejecutable y la versión de OpenKOS con que debe consultarse, que
    `afg experiment b --c2-derived` lee de ahí. No llama a ningún modelo.

    Con `--source-kind c3` deriva las bases de C3 que compiló `afg c3 build` (se reconocen por su
    `c3-manifest.json`, que la copia conserva) y registra en `derived-manifest.json` que son de
    C3: `afg experiment b --c3-derived` las consulta y `--c2-derived` las rechaza.
    """
    import os

    from afg.experiments.hosted_extraction import load_hosted_config, resolve_executable
    from afg.experiments.pinned_environment import load_pinned_environment

    if source_kind not in SOURCE_KINDS:
        console.print(
            f"[bold red]Tipo de origen desconocido: {escape(source_kind)}. Opciones: "
            f"{', '.join(SOURCE_KINDS)}.[/bold red]"
        )
        raise typer.Exit(code=1)
    is_c3 = source_kind == SOURCE_KIND_C3
    source_root = (OPENKOS_C3_WORKSPACES_DIR if is_c3 else OPENKOS_WORKSPACES_DIR) / source
    target_name = name or f"{source}{'-c3' if is_c3 else ''}-consulta" + (
        "" if sufficiency_check else "-sin-suficiencia"
    )
    try:
        executable = openkos_executable
        if executable is None:
            hosted = load_hosted_config()
            executable = executable_for_version(
                source_openkos_version(source_root, series, source_kind),
                pinned_version=load_pinned_environment().openkos_version,
                pinned_executable=get_settings().openkos_executable,
                hosted_version=hosted.required_version,
                hosted_executable=resolve_executable(hosted, os.environ),
            )
        base = openkos_run_settings()
        assert base.base_seed is not None and base.temperature is not None
        window = (
            context_window
            if context_window is not None
            else int(load_experiments_config()["shared_budget"]["context_window_tokens"])
        )
        result = derive_query_workspaces(
            source_root=source_root,
            target_root=OPENKOS_QUERY_WORKSPACES_DIR / target_name,
            settings=QuerySideSettings(
                generative_model=base.generative_model,
                base_seed=base.base_seed,
                temperature=base.temperature,
                context_window=window,
                sufficiency_check=sufficiency_check,
            ),
            executable=executable,
            runner=SubprocessRunner(),
            series=tuple(series) if series else None,
            overwrite=overwrite,
            source_kind=source_kind,
        )
    except (
        FileNotFoundError,
        DerivedWorkspaceExistsError,
        ExecutableVersionError,
        OpenKosError,
    ) as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    console.print(
        f"{len(result.pairs)} espacios de trabajo derivados de {escape(source)} "
        f"(OpenKOS {result.openkos_version}, "
        f"chequeo de suficiencia {'activo' if sufficiency_check else 'relajado'}) -> "
        f"{_short(result.target_root)}."
    )
    if result.skipped:
        console.print(
            f"[yellow]Sin terminar en la corrida de origen y omitidos: "
            f"{escape(', '.join(result.skipped))}.[/yellow]"
        )
    options = "c3 --c3-derived" if is_c3 else "c2 --c2-derived"
    console.print(
        f"Úsalos con `afg experiment b --conditions {options} {escape(target_name)}"
        f"{'' if sufficiency_check else ' --no-sufficiency-check'}`."
    )


@experiment_app.command("b")
def experiment_b(
    questions: Annotated[
        Path,
        typer.Option(
            "--questions",
            help="CSV de preguntas: el banco `banco-preguntas.csv` (corre solo las filas "
            "validadas y se niega si hay errores bloqueantes, con las mismas verificaciones de "
            "`afg gold questions-check`; la corrida formal sobre series de evaluación usa el "
            "banco congelado, sin cambios), la hoja `ES2015.preguntas.csv` "
            "o el CSV de preguntas de calibración.",
        ),
    ],
    conditions: Annotated[
        str,
        typer.Option(
            "--conditions",
            help="Condiciones separadas por coma: `c0` (sin recuperación), `c1`, `c2` y `c3` "
            "(C3 consulta las bases que construye `afg c3 build`).",
        ),
    ] = "c1",
    c2_extraction: Annotated[
        str | None,
        typer.Option(
            "--c2-extraction",
            help="Obligatorio con `c2` y `c3`: `--run-name` de la corrida de `afg experiment a` "
            "cuyos espacios de trabajo consulta C2 y de la que derivan los de C3. La corrida r "
            "usa `run-r` de cada serie.",
        ),
    ] = None,
    c2_derived: Annotated[
        str | None,
        typer.Option(
            "--c2-derived",
            help="Solo con `--conditions c2`: carpeta derivada por `afg experiment b-derive` "
            "(ADR 0026, enmienda 3) cuyos espacios consulta C2, en vez de `--c2-extraction`. "
            "Consulta con el ejecutable de OpenKOS registrado en la derivación.",
        ),
    ] = None,
    c3_derived: Annotated[
        str | None,
        typer.Option(
            "--c3-derived",
            help="Solo con `--conditions c3`: carpeta que `afg experiment b-derive --source-kind "
            "c3` derivó de las bases de C3 (issue #337, ADR 0027), en vez de `--c2-extraction`. "
            "Consulta con el ejecutable de OpenKOS registrado en la derivación.",
        ),
    ] = None,
    sufficiency_check: Annotated[
        bool,
        typer.Option(
            "--sufficiency-check/--no-sufficiency-check",
            help="Debe coincidir con la derivación (`--c2-derived` o `--c3-derived`): con "
            "`--no-sufficiency-check` los espacios se derivaron sin el chequeo de suficiencia "
            "y el modelo de suficiencia deja de ser necesario. Se registra en el manifiesto.",
        ),
    ] = True,
    runs: Annotated[
        int | None,
        typer.Option("--runs", min=1, help="Corridas por pregunta (por defecto runs_per_config)."),
    ] = None,
    run_name: Annotated[
        str | None,
        typer.Option(
            "--run-name",
            help="Nombre de la carpeta en reports/experiment-b/. Repetir un nombre reanuda.",
        ),
    ] = None,
    limit_questions: Annotated[
        int | None, typer.Option("--limit-questions", min=1, help="Solo las N primeras preguntas.")
    ] = None,
    environment: Annotated[
        str | None,
        typer.Option(
            "--environment",
            help="`formal` (por defecto): la versión de Ollama fijada en `[pinned_environment]`. "
            "`hosted`: la de la extensión (`[ollama]` de config/hosted_extraction.toml, ADR 0026, "
            "enmienda 4); las huellas de los modelos se siguen verificando contra "
            "`[pinned_environment]`. `--c2-derived` lo implica y no admite `formal`. Se niega "
            f"con las corridas `{FORMAL_B_RUN_PREFIX}*`; reanudar con otro entorno se rechaza.",
        ),
    ] = None,
) -> None:
    """Experimento B: preguntas x condiciones x corridas, con juicio y citación (OE3).

    Por cada combinación obtiene la respuesta, la juzga con el modelo de `\\[judge]`, calcula la
    corrección de las citas y agrega un registro a `respuestas.jsonl`. Si se interrumpe, al
    repetir el comando con el mismo `--run-name` continúa donde quedó; los registros con error
    se reintentan. La semilla de generación de la corrida r es `seed + r`. C2 responde con
    `openkos query` sobre el espacio de trabajo `run-r` que `afg experiment a` compiló para la
    serie de la pregunta y rechaza el espacio cuya semilla no sea `seed + r`. C3 consulta del
    mismo modo la base que `afg c3 build` derivó de esa corrida, con las decisiones de oro. C0
    responde sin ningún contexto recuperado, con el mismo generador, ajustes, semillas y juez
    (ADR 0019): es la referencia sin recuperación y no necesita `--c2-extraction`.

    Con `--c2-derived` C2 consulta los espacios que derivó `afg experiment b-derive` (la medición
    de respuestas de la tercera enmienda del ADR 0026): solo se admite C2, se consulta con el
    ejecutable de OpenKOS de la derivación y la corrida registra la derivación, su origen, el
    ejecutable y `sufficiency_check`; reanudar con otros valores se rechaza. `--c3-derived` hace
    lo mismo para C3 sobre las bases que derivó `afg experiment b-derive --source-kind c3`
    (issue #337): solo se admite C3 y cada opción rechaza la derivación del otro tipo.

    Con `--environment hosted` (implícito con `--c2-derived`) la versión de Ollama se verifica
    contra la de la extensión y la corrida registra `environment: hosted`; sirve también para el
    C1 de control `experimento-b-c1-ollama-0-40-16` (cuarta enmienda del ADR 0026).
    """
    from datetime import UTC, datetime

    quiet_http_logs()
    if environment not in (None, "formal", "hosted"):
        console.print(
            f"[bold red]Entorno desconocido: {escape(environment)}. Opciones: formal, hosted."
            "[/bold red]"
        )
        raise typer.Exit(code=1)
    if c2_derived is not None:
        if environment == "formal":
            console.print(
                "[bold red]`--c2-derived` se consulta en el entorno de la extensión: no "
                "admite `--environment formal`.[/bold red]"
            )
            raise typer.Exit(code=1)
        environment = "hosted"
    if c3_derived is not None:
        if environment == "formal":
            console.print(
                "[bold red]`--c3-derived` se consulta en el entorno de la extensión: no "
                "admite `--environment formal`.[/bold red]"
            )
            raise typer.Exit(code=1)
        environment = "hosted"
    extension_environment = environment == "hosted"
    if extension_environment and run_name is not None and run_name.startswith(FORMAL_B_RUN_PREFIX):
        console.print(
            f"[bold red]`--environment hosted` no se admite con la corrida formal "
            f"{escape(run_name)!r}: la corrida formal no se mezcla con la infraestructura de la "
            "extensión.[/bold red]"
        )
        raise typer.Exit(code=1)
    wanted = [c.strip().lower() for c in conditions.split(",") if c.strip()]
    unknown = [c for c in wanted if c not in EXPERIMENT_B_CONDITIONS]
    if not wanted or unknown:
        console.print(
            f"[bold red]Condición desconocida: {', '.join(unknown) or '(vacía)'}. "
            f"Opciones: {', '.join(EXPERIMENT_B_CONDITIONS)}.[/bold red]"
        )
        raise typer.Exit(code=1)
    if c2_extraction is not None and not {"c2", "c3"} & set(wanted):
        console.print(
            "[bold red]`--c2-extraction` solo tiene sentido con las condiciones c2 o c3: "
            "agrégalas a `--conditions` o quita la opción.[/bold red]"
        )
        raise typer.Exit(code=1)
    derived = None
    derived_name = c2_derived if c2_derived is not None else c3_derived
    derived_kind = SOURCE_KIND_C2 if c2_derived is not None else SOURCE_KIND_C3
    if c2_derived is not None and c3_derived is not None:
        console.print(
            "[bold red]`--c2-derived` y `--c3-derived` son alternativas: una corrida consulta "
            "una sola derivación.[/bold red]"
        )
        raise typer.Exit(code=1)
    if derived_name is not None:
        option = f"--{derived_kind}-derived"
        condition = derived_kind
        if c2_extraction is not None or set(wanted) != {condition}:
            others = "C1 y C3" if derived_kind == SOURCE_KIND_C2 else "C1 y C2"
            console.print(
                f"[bold red]`{option}` es una alternativa a `--c2-extraction` y solo se "
                f"admite con `--conditions {condition}`: {others} no consultan los espacios "
                "derivados.[/bold red]"
            )
            raise typer.Exit(code=1)
        flag_kind = " --source-kind c3" if derived_kind == SOURCE_KIND_C3 else ""
        try:
            derived = load_derived_manifest(OPENKOS_QUERY_WORKSPACES_DIR / derived_name)
        except FileNotFoundError:
            console.print(
                f"[bold red]No hay espacios de trabajo derivados {escape(derived_name)!r} en "
                f"{escape(_short(OPENKOS_QUERY_WORKSPACES_DIR))}. Derívalos antes con `afg "
                f"experiment b-derive --source <corrida-de-extraccion>{flag_kind} --name "
                f"{escape(derived_name)}`.[/bold red]"
            )
            raise typer.Exit(code=1) from None
        if derived.source_kind != derived_kind:
            other = "--c3-derived" if derived.source_kind == SOURCE_KIND_C3 else "--c2-derived"
            console.print(
                f"[bold red]La derivación {escape(derived_name)!r} es de "
                f"{derived.source_kind.upper()}, no de {derived_kind.upper()}: consúltala con "
                f"`{other}`.[/bold red]"
            )
            raise typer.Exit(code=1)
        if derived.sufficiency_check != sufficiency_check:
            state = "sin" if not derived.sufficiency_check else "con"
            flag = "--sufficiency-check" if derived.sufficiency_check else "--no-sufficiency-check"
            console.print(
                f"[bold red]La derivación {escape(derived_name)!r} se hizo {state} el chequeo de "
                f"suficiencia y la corrida pide lo contrario: usa "
                f"`{flag}` o deriva otra vez.[/bold red]"
            )
            raise typer.Exit(code=1)
    elif not sufficiency_check:
        console.print(
            "[bold red]`--no-sufficiency-check` solo se admite con `--c2-derived` o "
            "`--c3-derived`: el chequeo se relaja en la configuración de los espacios, que solo "
            "`afg experiment b-derive` escribe sin tocar la corrida formal.[/bold red]"
        )
        raise typer.Exit(code=1)
    try:
        built = (
            {"C2": make_c2_derived_condition(c2_derived)}
            if c2_derived is not None
            else {"C3": make_c3_derived_condition(c3_derived)}
            if c3_derived is not None
            else {
                c.upper(): make_experiment_b_condition(c, c2_extraction=c2_extraction)
                for c in dict.fromkeys(wanted)
            }
        )
        if questions.exists() and is_question_bank(questions):
            bank_report = load_configured_question_bank(questions, strict=True)
            if not bank_report.has_errors:
                _print_question_bank_report(bank_report)
        bank = load_experiment_questions(questions, limit=limit_questions)
    except (QuestionBankError, ValueError, FileNotFoundError, CalibrationSetError) as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    post_freeze_differences: list[str] = []
    gate = _require_series_gate(
        sorted({q.series_id for q in bank}),
        questions=questions,
        allow_mixed=False,
        runs=runs,
        # Extension runs are descriptive and post-freeze (ADR 0026, ADR 0027); formal runs are not.
        post_freeze=extension_environment,
        tolerated=post_freeze_differences,
    )
    # Only a run that involved evaluation series is post-freeze; development-only runs never were
    # under the freeze, so they carry neither the notice nor the manifest keys.
    post_freeze_run = extension_environment and gate != "development"
    if post_freeze_run:
        console.print(
            f"Corrida posterior al congelamiento (extensión): "
            f"{len(post_freeze_differences)} diferencia(s) tolerada(s) y registradas en el "
            "manifiesto."
        )
    if limit_questions is not None and gate != "development":
        console.print(
            "[bold red]`--limit-questions` solo se admite con series de desarrollo: una corrida "
            "de evaluación recorta el banco congelado y no es reportable; no se llamó a ningún "
            "modelo.[/bold red]"
        )
        raise typer.Exit(code=1)

    config = load_experiments_config()
    settings = experiment_b_settings(runs)
    sufficiency_model = str(config["shared_budget"]["sufficiency_model"])
    # The sufficiency model is only called by C2 and C3, and only while the check is on.
    uses_sufficiency = bool({"c2", "c3"} & set(wanted)) and sufficiency_check
    try:
        needed = [
            settings.generative_model,
            settings.judge_model,
            *([sufficiency_model] if uses_sufficiency else []),
            configured_embedding_model(),
        ]
        absent = missing_models(needed, list_installed_models())
    except (RuntimeError, ConnectionError, OSError) as exc:
        console.print(
            f"[bold red]No se pudo consultar los modelos instalados en Ollama: {exc}[/bold red] "
            "Comprueba que Ollama esté corriendo."
        )
        raise typer.Exit(code=1) from exc
    if absent:
        for name in absent:
            console.print(
                f"[bold red]Falta el modelo {name} en Ollama:[/bold red] `ollama pull {name}`"
            )
        raise typer.Exit(code=1)

    # OpenKOS is checked for every condition: C1 also records its version and copies its context
    # budget (ADR 0007), so a different OpenKOS invalidates C1 runs too. The sufficiency model
    # is only called by C2 and C3.
    # Derived workspaces are queried with the executable that compiled them (0.7.3 for the hosted
    # runs), not the pinned one on PATH: the pin guard then checks the models and Ollama only, and
    # the version the derived executable reports must be the one the derivation recorded.
    probe = make_provenance_probe(derived.executable) if derived is not None else None
    # Formal default: the call keeps its original arguments. The extension environment adds only
    # the Ollama version of config/hosted_extraction.toml; digests still come from the formal pins.
    pin_overrides: dict[str, str] = {}
    if extension_environment:
        from afg.experiments.hosted_extraction import load_hosted_config

        pin_overrides["ollama_version"] = load_hosted_config().ollama_version
    pinned = require_pinned_environment(
        [
            settings.generative_model,
            settings.judge_model,
            *([sufficiency_model] if uses_sufficiency else []),
            configured_embedding_model(),
        ],
        needs_openkos=derived is None,
        **pin_overrides,
    )
    if (
        derived is not None
        and probe is not None
        and probe.openkos_version() != derived.openkos_version
    ):
        console.print(
            f"[bold red]{escape(derived.executable)} reporta OpenKOS "
            f"{escape(str(probe.openkos_version()))} y la derivación se hizo para la versión "
            f"{escape(derived.openkos_version)}; no se llamó a ningún modelo.[/bold red]"
        )
        raise typer.Exit(code=1)
    name = run_name or datetime.now(UTC).strftime("b-%Y%m%d-%H%M%S")
    run_dir = EXPERIMENT_B_DIR / name
    provenance = collect_provenance(
        probe or make_provenance_probe(),
        generative_model=settings.generative_model,
        judge_model=settings.judge_model,
        # A relaxed run never calls the sufficiency model: record none, as the pin check does.
        sufficiency_model=sufficiency_model if sufficiency_check else None,
        embedding_model=configured_embedding_model(),
        c1_params=config["retrieval"]["c1"],
        questions_path=questions,
        c2_extraction=derived_name if derived_name is not None else c2_extraction,
        # The directory C3 really queries: the derived one for `--c3-derived`.
        c3_workspaces=(
            _short(
                OPENKOS_QUERY_WORKSPACES_DIR
                if c3_derived is not None
                else OPENKOS_C3_WORKSPACES_DIR
            )
            if "c3" in wanted
            else None
        ),
    )
    provenance.update(pinned)
    if extension_environment:
        provenance["environment"] = "hosted"  # absent in formal runs, so their manifests are intact
    if post_freeze_run:
        provenance["post_freeze"] = True
        provenance["post_freeze_differences"] = post_freeze_differences
    if derived is not None:
        # Written only for derived runs, so the manifests of the formal setup keep their shape.
        # C2 keeps its original keys; C3 gets its own, so the two can never be confused on resume.
        provenance.update(
            {
                f"{derived_kind}_derived_from": derived.source_run,
                f"{derived_kind}_openkos_executable": derived.executable,
                "sufficiency_check": derived.sufficiency_check,
            }
        )
        if derived_kind == SOURCE_KIND_C2:
            provenance["c2_workspaces_dir"] = _short(OPENKOS_QUERY_WORKSPACES_DIR)
    provenance["freeze"] = freeze_provenance(FREEZE_PATH)

    def report(done: int, total: int) -> None:
        step = max(total // 10, 1)
        if done == total or done % step == 0:
            console.print(f"  {done}/{total} registros")

    console.print(
        f"{len(bank)} preguntas x {len(built)} condición(es) x {settings.runs} corridas "
        f"-> {_short(run_dir)}"
    )
    try:
        summary = run_experiment_b(
            bank,
            built,
            settings=settings,
            judge_backend=make_judge_backend(),
            run_dir=run_dir,
            partition_of=configured_partition_of(),
            excerpt_for=default_excerpt_for,
            git_commit=current_git_commit(),
            provenance=provenance,
            progress=report,
        )
    except (JudgeConfigurationError, ManifestMismatchError, RunAbortedError, ValueError) as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    console.print(
        f"{summary.written} registros nuevos, {summary.skipped} ya hechos, "
        f"{summary.errors} con error. Manifiesto en {_short(run_dir / 'manifest.json')}."
    )


CLOSED_BOOK_RUN_NAME = "diagnostico-sin-contexto-es2015"


def make_closed_book_condition() -> ClosedBookCondition:
    """C0 wired to the shared generation settings and the local Ollama (no retrieval)."""
    return ClosedBookCondition(chat=OllamaChatBackend(), settings=GenerationSettings.from_config())


@experiment_app.command("b-closed-book")
def experiment_b_closed_book(
    questions: Annotated[
        Path,
        typer.Option(
            "--questions",
            help="CSV de preguntas de calibración (hoja `ES2015.preguntas.csv`).",
        ),
    ] = WORKSHEET_PATH,
    runs: Annotated[
        int | None,
        typer.Option("--runs", min=1, help="Corridas por pregunta (por defecto runs_per_config)."),
    ] = None,
    run_name: Annotated[
        str,
        typer.Option(
            "--run-name",
            help="Nombre de la carpeta en reports/experiment-b/. Repetir un nombre reanuda.",
        ),
    ] = CLOSED_BOOK_RUN_NAME,
) -> None:
    """Atajo de desarrollo: C0 (el modelo de C1 sin ningún contexto recuperado) sobre ES2015.

    Mide el punto de partida más simple y cuánto del escenario AMI ya conoce el modelo. La corrida
    formal de C0 es `afg experiment b --conditions c0` (ADR 0019); este comando se conserva como
    atajo de desarrollo: solo corre sobre series de desarrollo (ADR 0005), no pide OpenKOS ni el
    modelo de suficiencia, y usa el mismo modelo, ajustes, semillas (`seed + r`) y juez, con el
    mismo formato en `reports/experiment-b/<run-name>/`. Repetir el nombre reanuda.
    """
    quiet_http_logs()
    try:
        bank = load_experiment_questions(questions)
        require_development_series(bank, development_series())
    except (QuestionBankError, EvaluationSeriesError, ValueError, FileNotFoundError) as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc

    settings = experiment_b_settings(runs)
    try:
        absent = missing_models(
            [settings.generative_model, settings.judge_model], list_installed_models()
        )
    except (RuntimeError, ConnectionError, OSError) as exc:
        console.print(
            f"[bold red]No se pudo consultar los modelos instalados en Ollama: {exc}[/bold red] "
            "Comprueba que Ollama esté corriendo."
        )
        raise typer.Exit(code=1) from exc
    if absent:
        for name in absent:
            console.print(
                f"[bold red]Falta el modelo {name} en Ollama:[/bold red] `ollama pull {name}`"
            )
        raise typer.Exit(code=1)

    pinned = require_pinned_environment(
        [settings.generative_model, settings.judge_model], needs_openkos=False
    )
    run_dir = EXPERIMENT_B_DIR / run_name
    provenance = collect_provenance(
        make_provenance_probe(),
        generative_model=settings.generative_model,
        judge_model=settings.judge_model,
        embedding_model=configured_embedding_model(),
        questions_path=questions,
    )
    provenance.update(pinned)

    def report(done: int, total: int) -> None:
        step = max(total // 10, 1)
        if done == total or done % step == 0:
            console.print(f"  {done}/{total} registros")

    console.print(
        f"{len(bank)} preguntas sin contexto x {settings.runs} corridas -> {_short(run_dir)}"
    )
    try:
        summary = run_experiment_b(
            bank,
            {"C0": make_closed_book_condition()},
            settings=settings,
            judge_backend=make_judge_backend(),
            run_dir=run_dir,
            partition_of=configured_partition_of(),
            excerpt_for=default_excerpt_for,
            git_commit=current_git_commit(),
            provenance=provenance,
            progress=report,
        )
    except (JudgeConfigurationError, ManifestMismatchError, RunAbortedError, ValueError) as exc:
        console.print(f"[bold red]{exc}[/bold red]")
        raise typer.Exit(code=1) from exc
    console.print(
        f"{summary.written} registros nuevos, {summary.skipped} ya hechos, "
        f"{summary.errors} con error. Manifiesto en {_short(run_dir / 'manifest.json')}."
    )


def _load_run_records(run_name: str) -> tuple[Path, list[dict[str, Any]]]:
    """The run folder and the latest record of each key; exits with a message when absent."""
    from afg.experiments.runner import RECORDS_FILE, load_records

    run_dir = EXPERIMENT_B_DIR / run_name
    records = load_records(run_dir / RECORDS_FILE, latest_only=True)
    if not records:
        console.print(f"[bold red]No hay registros en {_short(run_dir / RECORDS_FILE)}.[/bold red]")
        raise typer.Exit(code=1)
    return run_dir, records


def _width_cells(width: Any) -> tuple[str, str, str]:
    """The three width columns of ``b-report``; ``-`` where a figure is unknown, never zero."""
    if width is None:
        return "-", "-", "-"
    sources = "-" if width.source_citations is None else str(width.source_citations)
    if width.answered == 0:
        return "-", "-", sources
    return (
        f"{width.cited_acts_median:g} ({width.cited_acts_min}-{width.cited_acts_max})",
        f"{width.mean_act_coverage:.2f}",
        sources,
    )


def _print_h4(report: Any) -> None:
    """H4 lines of ``b-report``: outdated answers among the answered E3 questions (ADR 0017)."""
    from afg.experiments.analysis import (
        H4_METRIC,
        H4_NOTE,
        H4_UPPER_BOUND_METRIC,
        verdict_label,
    )

    heads = {H4_METRIC: "H4", H4_UPPER_BOUND_METRIC: "Cota superior de H4"}
    kinds = {H4_METRIC: "desactualizadas", H4_UPPER_BOUND_METRIC: "incorrectas"}
    for cell in report.cells:
        for metric, head in heads.items():
            est = cell.metrics.get(metric)
            if est is not None:
                console.print(
                    f"[bold]{head}[/bold] {cell.condition} en E3: {kinds[metric]} entre las "
                    f"respondidas {est.point:.2f} [{est.lower:.2f}, {est.upper:.2f}] "
                    f"({est.n_questions} preguntas)."
                )
    for cmp in report.comparisons:
        if cmp.metric in heads:
            console.print(
                f"[bold]{heads[cmp.metric]}[/bold] {cmp.condition_a} frente a {cmp.condition_b}: "
                f"diferencia {cmp.difference:+.2f} [{cmp.difference_lower:+.2f}, "
                f"{cmp.difference_upper:+.2f}] sobre {cmp.n_pairs} preguntas respondidas por "
                f"ambas: {verdict_label(cmp.criterion)}."
            )
    console.print(f"[dim]{H4_NOTE}[/dim]")


def _print_closed_book(report: Any) -> None:
    """Descriptive comparisons against C0 (ADR 0019): secondary, never the D16 verdict."""
    from afg.experiments.analysis import ALL_STRATA, DESCRIPTIVE_NOTE

    shown = [c for c in report.comparisons if c.descriptive]
    for cmp in shown:
        where = "el total" if cmp.stratum == ALL_STRATA else cmp.stratum
        console.print(
            f"[bold]Secundaria descriptiva (ADR 0019)[/bold] {cmp.condition_a} frente a "
            f"{cmp.condition_b} en {where}: diferencia {cmp.difference:+.2f} "
            f"[{cmp.difference_lower:+.2f}, {cmp.difference_upper:+.2f}] sobre {cmp.n_pairs} "
            "preguntas."
        )
    if shown:
        console.print(f"[dim]{DESCRIPTIVE_NOTE}[/dim]")


def _print_h2(report: Any) -> None:
    """H2 line of ``b-report``: the C3 - C2 gap on E3 minus the one on E1 (ADR 0018)."""
    from afg.experiments.analysis import H2_NOTE, verdict_label

    h2 = report.h2
    if h2.difference is None:
        console.print(f"[bold]H2[/bold]: no calculable. {escape(h2.reason or '')}")
    else:
        console.print(
            f"[bold]H2[/bold] brecha C3 - C2 en E3 ({h2.gap_e3:+.2f}, {h2.n_e3} preguntas) menos "
            f"la de E1 ({h2.gap_e1:+.2f}, {h2.n_e1} preguntas): {h2.difference:+.2f} "
            f"[{h2.difference_lower:+.2f}, {h2.difference_upper:+.2f}]: "
            f"{verdict_label(h2.verdict)}."
        )
        if h2.reason:
            console.print(f"[yellow]{escape(h2.reason)}[/yellow]")
    console.print(f"[dim]{H2_NOTE}[/dim]")


@experiment_app.command("b-report")
def experiment_b_report(
    run_name: Annotated[
        str, typer.Option("--run-name", help="Carpeta de la corrida en reports/experiment-b/.")
    ],
    descriptive: Annotated[
        bool,
        typer.Option(
            "--descriptive",
            help="Vista descriptiva de registros de desarrollo, mixtos o de evaluación que no "
            "coinciden con el congelamiento: se guarda aparte y no es reportable.",
        ),
    ] = False,
    questions: Annotated[
        Path | None,
        typer.Option(
            "--questions",
            help="CSV de preguntas de la corrida, con la evidencia de referencia. Es obligatorio: "
            "la tabla informa junto a la cita la anchura de las citas, la cobertura por acto y "
            "las citas a fuentes completas (ADR 0009, enmienda).",
        ),
    ] = None,
) -> None:
    """Análisis del Experimento B: tasas, intervalos bootstrap y comparación D16 (OE3).

    Agrega por condición y estrato con intervalos que remuestrean preguntas, y compara C2 con
    C1 en E3 (criterio principal D16) y C2 con C3 (secundario). Si la corrida incluye C0 (sin
    recuperación), la agrega y suma las comparaciones descriptivas C1 y C2 frente a C0 (ADR 0019),
    que no deciden ninguna hipótesis. Se niega a producir tablas reportables con registros de
    desarrollo o mixtos.
    """
    import json

    from rich.table import Table

    from afg.evaluation.scoring import DevelopmentResultError, interval_settings_from_config
    from afg.experiments.analysis import (
        CRITERION_NOTE,
        analyze_runs,
        report_to_dict,
        verdict_label,
    )

    if questions is None:
        console.print(
            "[bold red]Falta --questions: la tabla de citación necesita el CSV de preguntas para "
            "informar la anchura de las citas y la cobertura por acto (ADR 0009, "
            "enmienda).[/bold red]"
        )
        raise typer.Exit(code=1)
    run_dir, records = _load_run_records(run_name)
    unfrozen = _require_run_frozen(run_dir, descriptive=descriptive)
    config = load_experiments_config()
    try:
        bank = {q.id: q for q in load_experiment_questions(questions)}
    except (QuestionBankError, ValueError, FileNotFoundError, CalibrationSetError) as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    try:
        report = analyze_runs(
            records,
            settings=interval_settings_from_config(),
            min_questions=configured_minimums(int(config["question_bank"]["min_questions"])),
            min_runs=int(config["shared_budget"]["runs_per_config"]),
            allow_development=descriptive,
            questions=bank,
        )
    except KeyError as exc:
        console.print(
            f"[bold red]La pregunta {escape(str(exc))} de los registros no está en "
            f"{_short(questions)}.[/bold red]"
        )
        raise typer.Exit(code=1) from exc
    except DevelopmentResultError as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        console.print("Para explorar sin reportar, usar la opción --descriptive.")
        raise typer.Exit(code=1) from exc

    label = "reportable" if report.reportable else f"DESCRIPTIVO, partición {report.partition}"
    if unfrozen:
        label = "DESCRIPTIVO, no coincide con el congelamiento"
    table = Table(title=f"Experimento B, {run_name} ({label})")
    columns = (
        "Condición",
        "Estrato",
        "Preguntas",
        "Correcta",
        "Soportada",
        "Cita",
        "Actos citados, mediana (mín-máx)",
        "Cobertura por acto",
        "Citas a fuentes completas",
        "Fallas",
    )
    for column in columns:
        table.add_column(column)

    def fmt(estimate: Any) -> str:
        if estimate is None:
            return "-"
        return f"{estimate.point:.2f} [{estimate.lower:.2f}, {estimate.upper:.2f}]"

    for cell in report.cells:
        table.add_row(
            cell.condition,
            cell.stratum,
            str(cell.questions),
            fmt(cell.metrics.get("correct")),
            fmt(cell.metrics.get("evidence_supported")),
            fmt(cell.metrics.get("citation_correct")),
            *_width_cells(cell.citation_width),
            f"juez {cell.judge_failures}, error {cell.errors}",
        )
    console.print(table)
    for comparison in report.comparisons:
        if comparison.primary:
            console.print(
                f"[bold]Principal (D16)[/bold] C2 frente a C1 en E3: diferencia "
                f"{comparison.difference:+.2f} [{comparison.difference_lower:+.2f}, "
                f"{comparison.difference_upper:+.2f}] sobre {comparison.n_pairs} preguntas: "
                f"{verdict_label(comparison.criterion)}. Robustez (intervalos independientes "
                f"{'solapados' if comparison.intervals_overlap else 'disjuntos'}): "
                f"{verdict_label(comparison.nonoverlap_criterion)}."
            )
    console.print(f"[dim]{CRITERION_NOTE}[/dim]")
    _print_closed_book(report)
    _print_h4(report)
    _print_h2(report)
    for warning in report.warnings:
        console.print(f"[yellow]{escape(warning)}[/yellow]")

    target = run_dir / ("analisis.json" if report.reportable else "analisis-descriptivo.json")
    target.write_text(
        json.dumps(report_to_dict(report), indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    console.print(f"Guardado en {_short(target)}.")


@experiment_app.command("final-tables")
def experiment_final_tables(
    name: Annotated[
        str, typer.Option("--name", help="Nombre del conjunto: prefijo de los archivos escritos.")
    ],
    b_runs: Annotated[
        list[str],
        typer.Option("--b-run", help="Corrida en reports/experiment-b/ (repetible)."),
    ],
    a_run: Annotated[
        str | None,
        typer.Option("--a-run", help="Corrida en reports/experiment-a/ (informe del A)."),
    ] = None,
    descriptive: Annotated[
        bool,
        typer.Option(
            "--descriptive",
            help="Admite corridas de desarrollo, mixtas o de evaluación que no coinciden con el "
            "congelamiento; cada tabla y figura lleva 'desarrollo — no reportable'.",
        ),
    ] = False,
    out_dir: Annotated[
        Path | None,
        typer.Option(
            "--out-dir", help="Carpeta única para tablas y figuras (por defecto reports/)."
        ),
    ] = None,
) -> None:
    """Tablas y figuras finales del informe, solo desde resultados guardados.

    Lee `informe.json` (A), `analisis.json` y los registros (B) y `oe4-resumen.json`; escribe CSV
    y Markdown en `reports/tables/` y PNG en `reports/figures/` con el prefijo `--name`. No
    calcula estadística nueva ni llama a ningún modelo. Falta un informe: corre `a-report` o
    `b-report` antes.
    """
    from afg.evaluation.scoring import DevelopmentResultError
    from afg.experiments.final_tables import (
        build_final_tables,
        load_final_inputs,
        write_final_tables,
    )

    for b_name in b_runs:
        _require_run_frozen(EXPERIMENT_B_DIR / b_name, descriptive=descriptive)
    if a_run is not None:
        _require_run_frozen(
            EXPERIMENT_A_DIR / a_run, descriptive=descriptive, check_questions=False
        )
    try:
        inputs = load_final_inputs(
            a_run=a_run,
            b_runs=b_runs,
            a_dir=EXPERIMENT_A_DIR,
            b_dir=EXPERIMENT_B_DIR,
            descriptive=descriptive,
            questions={
                q.id: q for q in load_experiment_questions(QUESTIONS_DIR / "banco-preguntas.csv")
            },
        )
        final = build_final_tables(inputs, descriptive=descriptive)
    except DevelopmentResultError as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        console.print("Para explorar sin reportar, usar la opción --descriptive.")
        raise typer.Exit(code=1) from exc
    except (FileNotFoundError, ValueError) as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    files = write_final_tables(
        final,
        name,
        tables_dir=out_dir or TABLES_DIR,
        figures_dir=out_dir or FIGURES_DIR,
    )
    for path in files:
        console.print(f"Escrito: {_short(path)}.")
    if final.stamped:
        console.print("[yellow]Desarrollo — no reportable: cada archivo lleva la marca.[/yellow]")


HUMAN_SHEET_FILE = "muestra-juez.csv"
HUMAN_KEY_FILE = "muestra-juez.clave.csv"
HUMAN_CHECK_FILE = "juez-humano.json"


@experiment_app.command("b-sample")
def experiment_b_sample(
    run_name: Annotated[
        str, typer.Option("--run-name", help="Carpeta de la corrida en reports/experiment-b/.")
    ],
    questions: Annotated[
        Path,
        typer.Option(
            "--questions",
            help="CSV de preguntas de la corrida: aporta la respuesta de referencia y el pasaje "
            "de transcripción que vio el juez. Es obligatorio.",
        ),
    ],
    force: Annotated[
        bool, typer.Option("--force", help="Sobrescribir una hoja que ya tiene etiquetas.")
    ] = False,
) -> None:
    """Muestra para la verificación humana: una corrida sorteada por pregunta y condición.

    El tamaño por condición y estrato es el 20 % de las respuestas juzgadas (con tope en los
    pares pregunta-condición disponibles). Escribe la hoja ciega (sin condición ni veredicto del
    juez) y, aparte, la clave con la condición y el veredicto del juez. La semilla es
    `\\[shared_budget].seed`.
    """
    from afg.evaluation.judge_human_check import (
        question_context_for,
        select_human_sample,
        write_human_sample,
    )

    run_dir, records = _load_run_records(run_name)
    _require_run_frozen(run_dir)
    config = load_experiments_config()
    try:
        bank = load_experiment_questions(questions)
        context_for = question_context_for(bank)
    except (QuestionBankError, ValueError, FileNotFoundError, CalibrationSetError) as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    try:
        sample = select_human_sample(
            records,
            fraction=float(config["evaluation"]["human_validation_fraction"]),
            seed=int(config["shared_budget"]["seed"]),
            reference_answers={q.id: q.reference_answer or "" for q in bank},
            context_for=context_for,
            superseded_answers={q.id: q.superseded_answer or "" for q in bank},
            question_texts={q.id: q.text for q in bank},
        )
        write_human_sample(
            run_dir / HUMAN_SHEET_FILE, run_dir / HUMAN_KEY_FILE, sample, force=force
        )
    except (ValueError, FileNotFoundError, SecondSheetLabeledError) as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    for (condition, stratum), (judged, taken) in sample.per_cell.items():
        pairs = sample.pairs_per_cell[(condition, stratum)]
        console.print(
            f"  {condition} {stratum}: {taken} de {pairs} pares pregunta-condición "
            f"({judged} respuestas juzgadas)"
        )
    console.print(
        f"{len(sample.sheet_rows)} filas. Hoja para la persona: "
        f"{_short(run_dir / HUMAN_SHEET_FILE)}; clave (no compartir): "
        f"{_short(run_dir / HUMAN_KEY_FILE)}."
    )


@experiment_app.command("b-sufficiency-sample")
def experiment_b_sufficiency_sample(
    c2_relaxed: Annotated[
        str, typer.Option("--c2-relaxed", help="Corrida de C2 con el chequeo relajado.")
    ],
    c2_strict: Annotated[
        str, typer.Option("--c2-strict", help="Corrida de C2 con el chequeo activo.")
    ],
    c3_relaxed: Annotated[
        str, typer.Option("--c3-relaxed", help="Corrida de C3 con el chequeo relajado.")
    ],
    c3_strict: Annotated[
        str, typer.Option("--c3-strict", help="Corrida de C3 con el chequeo activo.")
    ],
    questions: Annotated[
        Path,
        typer.Option(
            "--questions",
            help="CSV de preguntas de la corrida: aporta la respuesta de referencia y el pasaje "
            "de transcripción que vio el juez. Es obligatorio.",
        ),
    ],
    force: Annotated[
        bool, typer.Option("--force", help="Sobrescribir una hoja que ya tiene etiquetas.")
    ] = False,
) -> None:
    """Muestra humana del juez sobre las respuestas que el chequeo relajado desbloqueó (ADR 0027).

    Toma las respuestas de las corridas relajadas de C2 y C3 cuya corrida estricta pareada
    (misma pregunta, condición y repetición) se abstuvo, y sortea el 20 %
    (`\\[evaluation].human_validation_fraction`) estratificado por estrato, con todo E4 si cabe
    en esa fracción. La semilla es `\\[shared_budget].seed`. Escribe la hoja ciega y, aparte, la
    clave en `reports/experiment-b/sensibilidad-suficiencia/`, con los mismos nombres que
    `b-sample`, de modo que `b-human-check --run-name sensibilidad-suficiencia` calcula el
    acuerdo. Exige que las corridas estén completas. No llama a ningún modelo.
    """
    from afg.evaluation.judge_human_check import question_context_for, write_human_sample
    from afg.experiments.sufficiency_sample import select_relaxed_sample

    pairs = ((c2_relaxed, c3_relaxed), (c2_strict, c3_strict))
    relaxed_records = [r for name in pairs[0] for r in _load_run_records(name)[1]]
    strict_records = [r for name in pairs[1] for r in _load_run_records(name)[1]]
    config = load_experiments_config()
    try:
        bank = load_experiment_questions(questions)
        context_for = question_context_for(bank)
    except (QuestionBankError, ValueError, FileNotFoundError, CalibrationSetError) as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    out_dir = EXPERIMENT_B_DIR / "sensibilidad-suficiencia"
    try:
        sample = select_relaxed_sample(
            relaxed_records,
            strict_records,
            fraction=float(config["evaluation"]["human_validation_fraction"]),
            seed=int(config["shared_budget"]["seed"]),
            reference_answers={q.id: q.reference_answer or "" for q in bank},
            context_for=context_for,
            superseded_answers={q.id: q.superseded_answer or "" for q in bank},
            question_texts={q.id: q.text for q in bank},
        )
        write_human_sample(
            out_dir / HUMAN_SHEET_FILE, out_dir / HUMAN_KEY_FILE, sample, force=force
        )
    except (ValueError, FileNotFoundError, SecondSheetLabeledError) as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    for (condition, stratum), (answers, taken) in sorted(sample.per_cell.items()):
        pairs_here = sample.pairs_per_cell[(condition, stratum)]
        console.print(
            f"  {condition} {stratum}: {taken} de {pairs_here} pares pregunta-condición "
            f"({answers} respuestas relajadas tras una abstención estricta)"
        )
    console.print(
        f"{len(sample.sheet_rows)} filas. Hoja para la persona: "
        f"{_short(out_dir / HUMAN_SHEET_FILE)}; clave (no compartir): "
        f"{_short(out_dir / HUMAN_KEY_FILE)}."
    )


@experiment_app.command("b-human-check")
def experiment_b_human_check(
    run_name: Annotated[
        str, typer.Option("--run-name", help="Carpeta de la corrida en reports/experiment-b/.")
    ],
) -> None:
    """Acuerdo juez-humano (kappa de Cohen) por etiqueta, con el umbral prerregistrado.

    `correct` decide el juicio automático de la métrica principal: si su kappa no alcanza
    `\\[judge.calibration].min_kappa_correct`, la corrección se reporta solo con evaluación
    humana. `evidence_supported` tiene su propio indicador de confiable o no confiable. Siempre
    se informan el acuerdo observado y la prevalencia junto al kappa.
    """
    from afg.evaluation.judge_human_check import (
        check_judge_against_humans,
        read_csv_rows,
        save_judge_human_check,
    )

    run_dir = EXPERIMENT_B_DIR / run_name
    sheet, key = run_dir / HUMAN_SHEET_FILE, run_dir / HUMAN_KEY_FILE
    for needed in (sheet, key):
        if not needed.exists():
            console.print(
                f"[bold red]No existe {_short(needed)}.[/bold red] "
                "Crearla con `uv run afg experiment b-sample`."
            )
            raise typer.Exit(code=1)
    min_kappa = load_thresholds().min_kappa_correct
    try:
        check = check_judge_against_humans(
            read_csv_rows(key), read_csv_rows(sheet), min_kappa=min_kappa
        )
    except (AgreementError, CalibrationSetError) as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    save_judge_human_check(run_dir / HUMAN_CHECK_FILE, check)
    console.print(
        f"Acuerdo juez-humano sobre {check.n_items} respuestas (kappa mínimo {min_kappa:.2f}):"
    )
    for column in check.columns:
        kappa = "indefinido" if column.kappa is None else f"{column.kappa:.3f}"
        verdict = "[green]cumple[/green]" if column.passes else "[red]no cumple[/red]"
        console.print(
            f"  {column.column}: acuerdo observado {column.n_agree}/{column.n_items} "
            f"({column.observed_agreement:.0%}), kappa {kappa}, {verdict}; "
            f"prevalencia de «sí»: juez {column.judge_positive_rate:.0%}, "
            f"personas {column.human_positive_rate:.0%}"
        )
    console.print(f"[bold]{check.decision}[/bold]")
    console.print(f"[bold]{check.evidence_decision}[/bold]")
    if check.outdated is not None:
        kappa = "indefinido" if check.outdated.kappa is None else f"{check.outdated.kappa:.3f}"
        console.print(
            f"  outdated (H4, filas E3 que el juez marcó): acuerdo observado "
            f"{check.outdated.n_agree}/{check.outdated.n_items} "
            f"({check.outdated.observed_agreement:.0%}), kappa {kappa}; prevalencia de «sí»: "
            f"juez {check.outdated.judge_positive_rate:.0%}, "
            f"personas {check.outdated.human_positive_rate:.0%}"
        )
        console.print(f"[bold]{check.outdated_decision}[/bold]")
    console.print(f"Guardado en {_short(run_dir / HUMAN_CHECK_FILE)}.")


OE4_SHEET_FILE = "oe4-etapa-e1.csv"


@experiment_app.command("b-oe4-sheet")
def experiment_b_oe4_sheet(
    run_name: Annotated[
        str, typer.Option("--run-name", help="Carpeta de la corrida C2 en reports/experiment-b/.")
    ],
    questions: Annotated[
        Path,
        typer.Option(
            "--questions",
            help="CSV de preguntas de la corrida (referencia). Es obligatorio y debe ser el "
            "archivo con el que se corrió (su huella se compara con la del manifiesto).",
        ),
    ],
    force: Annotated[
        bool, typer.Option("--force", help="Sobrescribir una hoja que ya tiene etiquetas.")
    ] = False,
    all_failures: Annotated[
        bool,
        typer.Option(
            "--all-failures",
            help="Incluir también las fallas que la regla atribuye a síntesis, para que la "
            "persona etiquete todas.",
        ),
    ] = False,
) -> None:
    """Hoja de evidencia OE4: fallas E1 de C2 que la traza no puede atribuir, con la base compilada.

    La base se ubica con `c2_extraction` del manifiesto de la corrida. Para cada falla se listan
    los objetos de la base con más términos de la referencia (y si se recuperaron) y la mejor
    transcripción en bruto. La columna `etapa_humana` queda vacía: la etiqueta la pone una
    persona (CONTRIBUTING §7.6).
    """
    import json

    from afg.experiments.c2_base_evidence import (
        bundle_resolver,
        oe4_worksheet_rows,
        write_oe4_worksheet,
    )

    run_dir, records = _load_run_records(run_name)
    _require_run_frozen(run_dir)
    try:
        manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
        recorded = manifest.get("questions_sha256")
        actual = file_sha256(questions)
        if recorded is not None and actual != recorded:
            raise ValueError(
                f"{_short(questions)} no es el archivo de preguntas de la corrida: huella "
                f"{actual}, questions_sha256 del manifiesto {recorded}."
            )
        bundles = bundle_resolver(manifest)
        bank = {q.id: q for q in load_experiment_questions(questions)}
        rows = oe4_worksheet_rows(records, bank, bundles, include_rule_attributed=all_failures)
        write_oe4_worksheet(run_dir / OE4_SHEET_FILE, rows, force=force)
    except (ValueError, KeyError, FileNotFoundError, QuestionBankError, CalibrationSetError) as exc:
        console.print(f"[bold red]{escape(str(exc))}[/bold red]")
        raise typer.Exit(code=1) from exc
    console.print(
        f"{len(rows)} filas desde las bases de {manifest['c2_extraction']}. "
        f"Hoja para la persona: {_short(run_dir / OE4_SHEET_FILE)}."
    )


@experiment_app.command("b-oe4-summary")
def experiment_b_oe4_summary(
    run_names: Annotated[
        list[str],
        typer.Option(
            "--run-name", help="Carpeta de la corrida en reports/experiment-b/ (repetible)."
        ),
    ],
) -> None:
    """Resume las etiquetas humanas de etapa (OE4) por condición y etapa.

    Lee `oe4-etapa-e1.csv` de cada corrida, valida `etapa_humana` (recuperacion, extraccion,
    sintesis; una hoja a medio etiquetar se rechaza) y cuenta cada etapa con su desacuerdo frente
    a la etapa que sugiere la pista automática. Guarda `oe4-resumen.json` en la corrida.
    """
    import json

    from rich.table import Table

    from afg.experiments.c2_base_evidence import read_worksheet_rows
    from afg.experiments.oe4_summary import OE4_SUMMARY_FILE, summarize_oe4_sheet

    table = Table(title="OE4: etapa de las fallas según la persona")
    for header in ("Corrida", "Condición", "Etapa", "Fallas", "Parte", "Contra la regla"):
        table.add_column(header)
    for run_name in run_names:
        run_dir = EXPERIMENT_B_DIR / run_name
        try:
            manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
            conditions = manifest.get("conditions") or []
            if "C2" not in conditions:
                raise ValueError(
                    f"{run_name}: la hoja OE4 es de C2 y la corrida tiene {conditions}."
                )
            rows = read_worksheet_rows(run_dir / OE4_SHEET_FILE)
            summary = summarize_oe4_sheet(rows, condition="C2")
        except (ValueError, KeyError, FileNotFoundError, CsvFormatError) as exc:
            console.print(f"[bold red]{escape(str(exc))}[/bold red]")
            raise typer.Exit(code=1) from exc
        record = summary.to_record(run_name=run_name, sheet=OE4_SHEET_FILE)
        out_path = run_dir / OE4_SUMMARY_FILE
        out_path.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", "utf-8")
        for stage, cell in record["stages"].items():
            against = [d for d in record["disagreements"] if d["human_stage"] == stage]
            table.add_row(
                run_name,
                summary.condition,
                stage,
                str(cell["cases"]),
                f"{cell['share']:.0%}",
                str(len(against)),
            )
        agreement = record["rule_agreement"]
        console.print(
            f"{run_name}: {summary.n_failures} fallas; "
            f"con sugerencia {agreement['with_suggestion']}, "
            f"de acuerdo {agreement['agree']}, en desacuerdo {agreement['disagree']}. "
            f"Guardado en {_short(out_path)}."
        )
    console.print(table)


# --- informe ----------------------------------------------------------------------------


_UC_WORD_TEMPLATE = SKILLS_DIR / "deck-uc" / "assets" / "word-uc-sin-texto.docx"
_EXPORT_DIR = PROJECT_ROOT / "exportados"


@informe_app.command("docx")
def informe_docx(
    source: Annotated[
        Path, typer.Argument(exists=True, dir_okay=False, help="Informe en markdown.")
    ],
    out: Annotated[
        Path | None,
        typer.Option(
            "--out", help="Archivo de salida; por defecto exportados/<nombre>-v<versión>.docx."
        ),
    ] = None,
    template: Annotated[
        Path,
        typer.Option("--template", help="Plantilla Word UC; por defecto la de la skill deck-uc."),
    ] = _UC_WORD_TEMPLATE,
    short_title: Annotated[
        str | None,
        typer.Option(
            "--short-title",
            help="Texto del encabezado corrido; por defecto, el título hasta los dos puntos.",
        ),
    ] = None,
    no_template: Annotated[
        bool,
        typer.Option("--no-template", help="Documento genérico sin la marca UC (para pruebas)."),
    ] = False,
) -> None:
    """Genera la versión Word del informe, con la marca UC, desde su markdown.

    El Word es un derivado: se regenera desde el markdown y no se versiona (exportados/ está
    en .gitignore). Necesita los archivos de la skill deck-uc (`make skill-assets`) y el
    grupo de dependencias `deck` (`uv sync --group deck`).
    """
    try:
        from afg.reports.docx_export import export_docx
        from afg.reports.metadata import default_output_path, parse_metadata
    except ImportError as error:
        console.print(
            "[red]Faltan las dependencias del grupo deck.[/red] Ejecuta `uv sync --group deck`."
        )
        raise typer.Exit(code=1) from error
    if not no_template and not template.is_file():
        console.print(
            f"[red]No se encontró la plantilla {escape(str(template))}.[/red] "
            "Ejecuta `make skill-assets` para instalarla."
        )
        raise typer.Exit(code=1)
    try:
        meta = parse_metadata(source.read_text(encoding="utf-8"))
        target = out or default_output_path(source, meta, _EXPORT_DIR)
        written = export_docx(
            source, target, template=None if no_template else template, short_title=short_title
        )
    except (ValueError, FileNotFoundError) as error:
        console.print(f"[bold red]{escape(str(error))}[/bold red]")
        raise typer.Exit(code=1) from error
    console.print(f"Versión {meta.version} escrita en {_short(written)}.")


# --- report ---------------------------------------------------------------------------------


@app.command("report", rich_help_panel=_PANEL_MAINTENANCE)
def report() -> None:
    """Regenera solo reports/tables/bibliography_audit.csv (mantenedor).

    Las tablas que dependen del corpus se regeneran aparte: `afg corpus inventory` y
    `afg corpus participants`.
    """
    console.print("Regenerando la auditoría bibliográfica...")
    biblio_audit()
    console.print(
        "El inventario del corpus y los informes de experimentos necesitan el corpus AMI; "
        "ejecuta `afg corpus inventory` aparte cuando esté descargado."
    )


if __name__ == "__main__":
    app()
