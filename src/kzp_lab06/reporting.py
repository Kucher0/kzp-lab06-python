"""Форматування та запис текстового звіту."""

from pathlib import Path

NO_DATA = "немає даних"


def format_report(summary: dict[str, object]) -> str:
    """Перетворює підсумок на текст зі стабільним порядком рядків."""
    average = summary["average_rating"]
    longest = summary["longest"]
    average_text = NO_DATA if average is None else f"{average:.2f}"
    longest_text = (
        NO_DATA
        if longest is None
        else f"{longest['title']} ({longest['year']}), {longest['duration']} хв"
    )
    lines = [
        f"Відібрано фільмів: {summary['count']}",
        f"Середня оцінка: {average_text}",
        f"Найдовший фільм: {longest_text}",
        f"Режисерів: {len(summary['directors'])}",
        "Фільмів за режисерами:",
    ]
    counts = summary["count_by_director"]
    lines += [f"  {director}: {counts[director]}" for director in sorted(counts)] or [
        f"  {NO_DATA}"
    ]
    return "\n".join(lines) + "\n"


def write_report(path: Path, text: str) -> None:
    """Створює каталог і записує звіт у UTF-8."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as target:
        target.write(text)
