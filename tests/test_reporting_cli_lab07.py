from kzp_lab07.analysis import build_summary
from kzp_lab07.cli import main
from kzp_lab07.reporting import format_report


def test_report_keeps_lab06_main_lines_and_adds_director_ranking() -> None:
    movies = [
        # 120 хвилин — FeatureFilm за правилом класифікації ЛР7.
        load_movies_from_row("A,Director,2000,120,9.0"),
    ]
    report = format_report(movies, build_summary(movies))
    assert "Відібрано фільмів: 1" in report
    assert "Середня оцінка: 9.00" in report
    assert "Топ режисерів за recommendation_score:" in report


def load_movies_from_row(row: str):
    from kzp_lab07.loader import build_movie

    title, director, year, duration, rating = row.split(",")
    return build_movie(
        {
            "title": title,
            "director": director,
            "year": year,
            "duration": duration,
            "rating": rating,
        }
    )


def test_cli_success_and_error(tmp_path) -> None:
    source = tmp_path / "movies.csv"
    output = tmp_path / "report.txt"
    source.write_text(
        "title,director,year,duration,rating\nA,Director,2000,120,9.0\n",
        encoding="utf-8",
    )
    assert main([str(source), str(output)]) == 0
    assert output.exists()
    assert "Топ режисерів" in output.read_text(encoding="utf-8")

    assert main([str(tmp_path / "missing.csv"), str(output)]) == 2
