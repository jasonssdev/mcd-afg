"""The post-freeze mode of the series gate: the narrow exception of the extension runs."""

from __future__ import annotations

from pathlib import Path

import pytest

from afg.experiments.freeze import (
    DESCRIPTIVE_CONFIG_TABLES,
    FreezeError,
    FreezeSources,
    SeriesGateError,
    gate_partition,
    write_freeze_record,
)
from tests.freeze_fixtures import COMMIT, CONFIG_TEXT, SERIES, make_sources

HARDWARE = '\n[execution_hardware]\nmachine = "a laptop"\nmemory_gb = 48\n'


def partition_of(series: str) -> str:
    if series in ("ES2015", "IS1004"):
        return "development"
    if series in SERIES or series == "IS1003":
        return "evaluation"
    return "unassigned"


@pytest.fixture
def sources(tmp_path: Path) -> FreezeSources:
    return make_sources(tmp_path, series=(*SERIES, "IS1003"))


@pytest.fixture
def record_path(sources: FreezeSources) -> Path:
    path = sources.root / "config" / "freeze.json"
    write_freeze_record(path, sources, series=(*SERIES, "IS1003"), adr="0017", commit=COMMIT)
    return path


def frozen_config(commit: str, path: str, root: Path) -> str:
    return CONFIG_TEXT


def no_code(commit: str) -> list[str]:
    return []


def run(
    sources: FreezeSources,
    path: Path,
    series: list[str],
    *,
    post_freeze: bool,
    tolerated: list[str] | None = None,
    code: object = no_code,
    **kwargs: object,
) -> str:
    return gate_partition(
        series,
        partition_of,
        freeze_path=path,
        sources=sources,
        code_changes=code,  # type: ignore[arg-type]
        post_freeze=post_freeze,
        tolerated=tolerated,
        read_frozen=frozen_config,
        **kwargs,  # type: ignore[arg-type]
    )


def test_the_descriptive_allow_list_is_the_hardware_table_only() -> None:
    assert frozenset({"execution_hardware"}) == DESCRIPTIVE_CONFIG_TABLES


# --- tolerated ------------------------------------------------------------------------------


def test_a_matching_tree_passes_with_nothing_tolerated(
    sources: FreezeSources, record_path: Path
) -> None:
    tolerated: list[str] = []
    assert run(sources, record_path, ["ES2002"], post_freeze=True, tolerated=tolerated) == (
        "evaluation"
    )
    assert tolerated == []


def test_code_changes_are_tolerated_and_listed(sources: FreezeSources, record_path: Path) -> None:
    tolerated: list[str] = []
    gate = run(
        sources,
        record_path,
        ["ES2002"],
        post_freeze=True,
        tolerated=tolerated,
        code=lambda commit: ["src/afg/new.py"],
    )
    assert gate == "evaluation"
    assert len(tolerated) == 1 and "src/afg/new.py" in tolerated[0]


def test_a_descriptive_hardware_table_in_the_config_is_tolerated(
    sources: FreezeSources, record_path: Path
) -> None:
    sources.config_path.write_text(CONFIG_TEXT + HARDWARE, encoding="utf-8")
    tolerated: list[str] = []
    assert run(sources, record_path, ["ES2002"], post_freeze=True, tolerated=tolerated) == (
        "evaluation"
    )
    assert len(tolerated) == 1
    assert "config/experiments.toml" in tolerated[0] and "execution_hardware" in tolerated[0]


def test_a_reference_change_of_a_series_not_run_is_tolerated(
    sources: FreezeSources, record_path: Path
) -> None:
    (sources.decisions_dir / "ES2008.decisions.adjudicated.csv").write_text("changed\n")
    tolerated: list[str] = []
    assert run(sources, record_path, ["ES2002"], post_freeze=True, tolerated=tolerated) == (
        "evaluation"
    )
    assert len(tolerated) == 1 and "ES2008 decisions" in tolerated[0]


# --- still refused --------------------------------------------------------------------------


def test_a_non_hardware_config_change_is_refused(sources: FreezeSources, record_path: Path) -> None:
    sources.config_path.write_text(
        CONFIG_TEXT.replace("0.7.0", "0.7.9") + HARDWARE, encoding="utf-8"
    )
    with pytest.raises(SeriesGateError, match=r"config/experiments\.toml"):
        run(sources, record_path, ["ES2002"], post_freeze=True)


def test_a_config_change_outside_the_allow_list_is_refused(
    sources: FreezeSources, record_path: Path
) -> None:
    sources.config_path.write_text(CONFIG_TEXT + "\n[other]\nx = 1\n", encoding="utf-8")
    with pytest.raises(SeriesGateError, match=r"config/experiments\.toml"):
        run(sources, record_path, ["ES2002"], post_freeze=True)


def test_an_unreadable_frozen_config_refuses(sources: FreezeSources, record_path: Path) -> None:
    sources.config_path.write_text(CONFIG_TEXT + HARDWARE, encoding="utf-8")

    def broken(commit: str, path: str, root: Path) -> str:
        raise FreezeError("no git")

    with pytest.raises(SeriesGateError, match=r"config/experiments\.toml"):
        gate_partition(
            ["ES2002"],
            partition_of,
            freeze_path=record_path,
            sources=sources,
            code_changes=no_code,
            post_freeze=True,
            read_frozen=broken,
        )


def test_a_changed_question_bank_is_refused(
    sources: FreezeSources, record_path: Path, tmp_path: Path
) -> None:
    other = tmp_path / "other.csv"
    other.write_text("not the bank\n", encoding="utf-8")
    with pytest.raises(SeriesGateError, match="question_bank"):
        run(sources, record_path, ["ES2002"], post_freeze=True, questions_path=other)


def test_changed_transcripts_are_refused(sources: FreezeSources, record_path: Path) -> None:
    (sources.transcripts_dir / "ES2002a.md").write_text("edited\n", encoding="utf-8")
    with pytest.raises(SeriesGateError, match="transcripciones"):
        run(sources, record_path, ["ES2002"], post_freeze=True)


def test_a_reference_change_of_a_series_being_run_is_refused(
    sources: FreezeSources, record_path: Path
) -> None:
    (sources.decisions_dir / "ES2002.decisions.adjudicated.csv").write_text("changed\n")
    with pytest.raises(SeriesGateError, match="ES2002 decisions"):
        run(sources, record_path, ["ES2002"], post_freeze=True)


@pytest.mark.parametrize("name", ["corpus_config_path", "annotation_config_path"])
def test_corpus_and_annotation_configs_are_refused(
    sources: FreezeSources, record_path: Path, name: str
) -> None:
    getattr(sources, name).write_text("changed = 1\n", encoding="utf-8")
    with pytest.raises(SeriesGateError, match=r"config/(corpus|annotation)\.toml"):
        run(sources, record_path, ["ES2002"], post_freeze=True)


def test_changed_pins_are_refused(sources: FreezeSources, record_path: Path) -> None:
    sources.config_path.write_text(CONFIG_TEXT.replace('"aaa"', '"zzz"'), encoding="utf-8")
    with pytest.raises(SeriesGateError, match="pinned_environment"):
        run(sources, record_path, ["ES2002"], post_freeze=True)


def test_a_missing_record_is_refused(sources: FreezeSources, tmp_path: Path) -> None:
    with pytest.raises(SeriesGateError, match="congelamiento"):
        run(sources, tmp_path / "absent.json", ["ES2002"], post_freeze=True)


def test_a_series_missing_from_the_record_is_refused(
    sources: FreezeSources, record_path: Path
) -> None:
    def other(series: str) -> str:
        return "evaluation"

    with pytest.raises(SeriesGateError, match="ES2014"):
        gate_partition(
            ["ES2014"],
            other,
            freeze_path=record_path,
            sources=sources,
            code_changes=no_code,
            post_freeze=True,
        )


def test_overrides_and_runs_are_refused(sources: FreezeSources, record_path: Path) -> None:
    with pytest.raises(SeriesGateError, match="AFG_SEED"):
        run(sources, record_path, ["ES2002"], post_freeze=True, environ={"AFG_SEED": "1"})
    with pytest.raises(SeriesGateError, match="--runs"):
        run(sources, record_path, ["ES2002"], post_freeze=True, runs=2, configured_runs=3)


# --- the formal mode is unchanged ---------------------------------------------------------------


def test_formal_mode_refuses_the_same_differences(
    sources: FreezeSources, record_path: Path
) -> None:
    sources.config_path.write_text(CONFIG_TEXT + HARDWARE, encoding="utf-8")
    (sources.decisions_dir / "ES2008.decisions.adjudicated.csv").write_text("changed\n")
    with pytest.raises(SeriesGateError) as raised:
        run(
            sources,
            record_path,
            ["ES2002"],
            post_freeze=False,
            code=lambda commit: ["src/afg/new.py"],
        )
    message = str(raised.value)
    assert "config/experiments.toml" in message
    assert "ES2008 decisions" in message
    assert "código" in message and "src/afg/new.py" in message


def test_formal_mode_leaves_the_tolerated_list_empty(
    sources: FreezeSources, record_path: Path
) -> None:
    tolerated: list[str] = []
    with pytest.raises(SeriesGateError):
        run(
            sources,
            record_path,
            ["ES2002"],
            post_freeze=False,
            tolerated=tolerated,
            code=lambda commit: ["src/afg/new.py"],
        )
    assert tolerated == []


# --- review corrections ---------------------------------------------------------------------------


def _git(root: Path, *args: str) -> str:
    import subprocess

    done = subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@t", *args],
        cwd=root,
        capture_output=True,
        text=True,
        check=True,
    )
    return done.stdout.strip()


def test_git_show_file_reads_a_file_at_a_commit(tmp_path: Path) -> None:
    from afg.experiments.freeze import git_show_file

    _git(tmp_path, "init", "-q")
    (tmp_path / "a.toml").write_text("x = 1\n", encoding="utf-8")
    _git(tmp_path, "add", "a.toml")
    _git(tmp_path, "commit", "-q", "-m", "one")
    commit = _git(tmp_path, "rev-parse", "HEAD")
    (tmp_path / "a.toml").write_text("x = 2\n", encoding="utf-8")

    assert git_show_file(commit, "a.toml", tmp_path) == "x = 1\n"
    assert git_show_file(commit[:7], "a.toml", tmp_path) == "x = 1\n"


@pytest.mark.parametrize("commit", ["HEAD", "--output=leak", "ABCDEF1", "abc12", "g" * 40, ""])
def test_git_show_file_refuses_anything_but_a_hex_commit(tmp_path: Path, commit: str) -> None:
    from afg.experiments.freeze import git_show_file

    _git(tmp_path, "init", "-q")
    (tmp_path / "a.toml").write_text("x = 1\n", encoding="utf-8")
    _git(tmp_path, "add", "a.toml")
    _git(tmp_path, "commit", "-q", "-m", "one")
    with pytest.raises(FreezeError):
        git_show_file(commit, "a.toml", tmp_path)
    assert not (tmp_path / "leak").exists()


def test_a_frozen_text_that_is_not_the_recorded_file_gives_no_tolerance(
    sources: FreezeSources, record_path: Path
) -> None:
    sources.config_path.write_text(CONFIG_TEXT + HARDWARE, encoding="utf-8")

    def other_baseline(commit: str, path: str, root: Path) -> str:
        return CONFIG_TEXT + "\n"  # parses the same, but is not the frozen file

    with pytest.raises(SeriesGateError, match=r"config/experiments\.toml"):
        gate_partition(
            ["ES2002"],
            partition_of,
            freeze_path=record_path,
            sources=sources,
            code_changes=no_code,
            post_freeze=True,
            read_frozen=other_baseline,
        )


@pytest.mark.parametrize(("before", "after"), [("1", "true"), ("1", "1.0"), ("0", "false")])
def test_a_type_change_outside_the_hardware_table_is_refused(
    tmp_path: Path, before: str, after: str
) -> None:
    sources = make_sources(tmp_path)
    frozen = CONFIG_TEXT + f"\n[other]\nvalue = {before}\n"
    sources.config_path.write_text(frozen, encoding="utf-8")
    path = tmp_path / "config" / "freeze.json"
    write_freeze_record(path, sources, series=SERIES, adr="0017", commit=COMMIT)
    sources.config_path.write_text(CONFIG_TEXT + f"\n[other]\nvalue = {after}\n", encoding="utf-8")

    with pytest.raises(SeriesGateError, match=r"config/experiments\.toml"):
        gate_partition(
            ["ES2002"],
            partition_of,
            freeze_path=path,
            sources=sources,
            code_changes=no_code,
            post_freeze=True,
            read_frozen=lambda commit, rel, root: frozen,
        )
