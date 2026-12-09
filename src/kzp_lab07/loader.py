"""Завантаження CSV та створення об'єктів Movie."""

import csv
import math
from pathlib import Path

from .errors import DataError
from .models import Documentary, FeatureFilm, Movie

FIELDS = ("title", "director", "year", "duration", "rating")

# У вихідному CSV немає окремої колонки типу. Щоб не змінювати його схему,
# для навчального прикладу використовується явне правило за тривалістю:
# від 120 хвилин — FeatureFilm, менше 120 хвилин — Documentary.
FEATURE_FILM_MIN_DURATION = 120


def _required_text(row: dict[str, str], field: str, line: int) -> str:
    value = (row.get(field) or "").strip()
    if not value:
        raise DataError(f"Рядок {line}: поле {field} порожнє або відсутнє")
    return value


def _number(row: dict[str, str], field: str, line: int, converter: type) -> int | float:
    value = _required_text(row, field, line)
    try:
        result = converter(value)
    except (TypeError, ValueError) as error:
        raise DataError(f"Рядок {line}: поле {field} має бути числом") from error
    if isinstance(result, float) and not math.isfinite(result):
        raise DataError(f"Рядок {line}: поле {field} має бути скінченним числом")
    return result


def build_movie(row: dict[str, str], line: int = 2) -> Movie:
    """Перетворює один CSV-рядок на FeatureFilm або Documentary."""
    if None in row:
        raise DataError(f"Рядок {line}: зайві значення")

    try:
        title = _required_text(row, "title", line)
        director = _required_text(row, "director", line)
        year = int(_number(row, "year", line, int))
        duration = int(_number(row, "duration", line, int))
        rating = float(_number(row, "rating", line, float))
        if duration >= FEATURE_FILM_MIN_DURATION:
            return FeatureFilm(title, director, year, duration, rating)
        return Documentary(title, director, year, duration, rating)
    except KeyError as error:
        raise DataError(f"Рядок {line}: відсутнє поле {error.args[0]}") from error
    except ValueError as error:
        if isinstance(error, DataError):
            raise
        raise DataError(f"Рядок {line}: {error}") from error


def load_movies(path: Path) -> list[Movie]:
    """Читає CSV у UTF-8; файл лише із заголовком дає порожній список."""
    try:
        with path.open("r", encoding="utf-8", newline="") as source:
            reader = csv.DictReader(source, strict=True)
            if reader.fieldnames is None or sorted(reader.fieldnames) != sorted(FIELDS):
                raise DataError(f"Некоректний заголовок CSV, очікується: {','.join(FIELDS)}")
            movies: list[Movie] = []
            for row in reader:
                movies.append(build_movie(row, reader.line_num))
            return movies
    except DataError:
        raise
    except (OSError, UnicodeDecodeError, csv.Error) as error:
        raise DataError(f"Не вдалося прочитати файл: {path}") from error
