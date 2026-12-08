from pathlib import Path

from kzp_lab06.analysis import make_summary
from kzp_lab06.cli import main
from kzp_lab06.reporting import format_report, write_report

ROOT = Path(__file__).resolve().parents[1]


def test_empty_report() -> None:
    assert format_report(make_summary([])) == (
        "Відібрано фільмів: 0\n"
        "Середня оцінка: немає даних\n"
        "Найдовший фільм: немає даних\n"
        "Режисерів: 0\n"
        "Фільмів за режисерами:\n"
        "  немає даних\n"
    )


def test_write_report_creates_directory(tmp_path: Path) -> None:
    output = tmp_path / "nested" / "report.txt"

    write_report(output, "Готово\n")

    assert output.read_bytes() == "Готово\n".encode()


def test_cli_success_matches_expected_report(tmp_path: Path) -> None:
    source = ROOT / "data" / "movies.csv"
    before = source.read_bytes()
    output = tmp_path / "summary.txt"

    assert main([str(source), str(output)]) == 0

    expected = ROOT / "docs" / "expected_summary_lab06.txt"
    assert output.read_text(encoding="utf-8") == expected.read_text(encoding="utf-8")
    assert source.read_bytes() == before


def test_cli_data_error(tmp_path: Path, capsys) -> None:
    output = tmp_path / "summary.txt"

    assert main([str(ROOT / "data" / "movies_broken.csv"), str(output)]) == 2
    assert "Рядок 2" in capsys.readouterr().err
    assert not output.exists()


def test_cli_rejects_same_file(tmp_path: Path) -> None:
    source = tmp_path / "movies.csv"
    source.write_text("title,director,year,duration,rating\n", encoding="utf-8")

    assert main([str(source), str(source)]) == 2
    assert source.read_text(encoding="utf-8") == "title,director,year,duration,rating\n"


def test_cli_write_error(tmp_path: Path) -> None:
    assert main([str(ROOT / "data" / "movies.csv"), str(tmp_path)]) == 2
