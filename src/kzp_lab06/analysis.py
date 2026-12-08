"""Обчислення над записами. Модуль не працює з файлами."""

MINIMUM_RATING = 8.0
NUMERIC_FIELDS = ("year", "duration", "rating")

Record = dict[str, object]


def select_top_rated(records: list[Record], minimum_rating: float = MINIMUM_RATING) -> list[Record]:
    """Повертає фільми з оцінкою не нижче порога (межа включається)."""
    return [record for record in records if record["rating"] >= minimum_rating]


def unique_directors(records: list[Record]) -> set[str]:
    """Повертає множину режисерів."""
    return {record["director"] for record in records}


def count_by_director(records: list[Record]) -> dict[str, int]:
    """Рахує фільми кожного режисера; ключі впорядковані за кодами символів."""
    counts: dict[str, int] = {}
    for record in records:
        director = record["director"]
        counts[director] = counts.get(director, 0) + 1
    return {director: counts[director] for director in sorted(counts)}


def average_rating(records: list[Record]) -> float | None:
    """Повертає середню оцінку або None для порожнього набору."""
    if not records:
        return None
    return sum(record["rating"] for record in records) / len(records)


def longest_movie(records: list[Record]) -> Record | None:
    """Повертає найдовший фільм; за однакової тривалості - перший за назвою."""
    return min(records, key=lambda r: (-r["duration"], r["title"], r["year"]), default=None)


def make_summary(
    records: list[Record],
    *metrics: str,
    minimum_rating: float = MINIMUM_RATING,
    **labels: str,
) -> dict[str, object]:
    """Формує підсумок відібраних фільмів.

    metrics - числові поля, за якими додатково рахується сума;
    labels - назви цих сум у результаті, наприклад duration="Хвилини".
    """
    unknown = [name for name in (*metrics, *labels) if name not in NUMERIC_FIELDS]
    if unknown:
        raise ValueError(f"Невідома метрика: {unknown[0]}")

    selected = select_top_rated(records, minimum_rating)
    summary: dict[str, object] = {
        "count": len(selected),
        "directors": unique_directors(selected),
        "count_by_director": count_by_director(selected),
        "average_rating": average_rating(selected),
        "longest": longest_movie(selected),
    }
    for metric in metrics:
        summary[labels.get(metric, metric)] = float(sum(record[metric] for record in selected))
    return summary
