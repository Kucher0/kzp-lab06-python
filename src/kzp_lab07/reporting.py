"""Форматування та запис сумісного звіту каталогу фільмів."""

from pathlib import Path

from .analysis import top_directors, top_rated_movies
from .models import Movie, ReportSummary

NO_DATA = "немає даних"


def format_report(movies: list[Movie], summary: ReportSummary) -> str:
    """Зберігає основні рядки звіту ЛР6 і додає рейтинг режисерів."""
    selected = top_rated_movies(movies)
    average_text = (
        NO_DATA if summary.average_rating is None else f"{summary.average_rating:.2f}"
    )
    longest_year = next(
        (movie.year for movie in selected if movie.title == summary.longest_title),
        None,
    )
    longest_text = (
        NO_DATA
        if summary.longest_title is None
        else f"{summary.longest_title} ({longest_year}), {summary.longest_duration} хв"
    )

    counts: dict[str, int] = {}
    for movie in selected:
        counts[movie.director] = counts.get(movie.director, 0) + 1

    lines = [
        f"Відібрано фільмів: {summary.selected_movies}",
        f"Середня оцінка: {average_text}",
        f"Найдовший фільм: {longest_text}",
        f"Режисерів: {summary.director_count}",
        "Фільмів за режисерами:",
    ]
    lines.extend(
        f"  {director}: {counts[director]}" for director in sorted(counts)
    ) if counts else lines.append(f"  {NO_DATA}")

    lines.extend(["", "Топ режисерів за recommendation_score:"])
    ranking = top_directors(selected)
    if ranking:
        lines.extend(
            f"  {index}. {director}: {score:.2f}"
            for index, (director, score) in enumerate(ranking, start=1)
        )
    else:
        lines.append(f"  {NO_DATA}")
    return "\n".join(lines) + "\n"


def write_report(path: Path, content: str) -> None:
    """Записує звіт у UTF-8, створюючи батьківський каталог."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as target:
        target.write(content)
