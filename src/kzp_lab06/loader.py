"""Читання CSV та перетворення рядків на типізовані записи."""

import csv
from pathlib import Path

from .errors import DataError

FIELDS = ("title", "director", "year", "duration", "rating")


def _text(row: dict, field: str, line: int) -> str:
    """Повертає непорожнє текстове поле без зайвих пробілів."""
    value = (row[field] or "").strip()
    if not value:
        raise DataError(f"Рядок {line}: поле {field} порожнє або відсутнє")
    return value


def _number(row: dict, field: str, line: int, convert: type) -> int | float:
    """Перетворює поле на число, зберігаючи першопричину помилки."""
    value = _text(row, field, line)
    try:
        return convert(value)
    except ValueError as error:
        raise DataError(f"Рядок {line}: поле {field} має бути числом") from error


def parse_row(row: dict, line: int) -> dict[str, object]:
    """Перетворює один рядок CSV та перевіряє обмеження значень."""
    # DictReader складає зайві значення під ключем None.
    if None in row:
        raise DataError(f"Рядок {line}: зайві значення")

    record = {
        "title": _text(row, "title", line),
        "director": _text(row, "director", line),
        "year": _number(row, "year", line, int),
        "duration": _number(row, "duration", line, int),
        "rating": _number(row, "rating", line, float),
    }
    for field in ("year", "duration"):
        if record[field] <= 0:
            raise DataError(f"Рядок {line}: поле {field} має бути додатним")
    # Ланцюжкове порівняння також відхиляє nan та inf.
    if not 0 <= record["rating"] <= 10:
        raise DataError(f"Рядок {line}: поле rating має бути в межах 0..10")
    return record


def load_records(path: Path) -> list[dict[str, object]]:
    """Читає CSV у UTF-8 і повертає список записів.

    Файл лише із заголовком дає порожній список.
    Файл без заголовка вважається помилкою.
    """
    try:
        with path.open("r", encoding="utf-8", newline="") as source:
            # strict=True перетворює пошкоджені лапки на csv.Error.
            reader = csv.DictReader(source, strict=True)
            header = reader.fieldnames
            if header is None or sorted(header) != sorted(FIELDS):
                raise DataError(f"Некоректний заголовок CSV, очікується: {','.join(FIELDS)}")
            try:
                return [parse_row(row, reader.line_num) for row in reader]
            except csv.Error as error:
                line = reader.reader.line_num
                raise DataError(f"Рядок {line}: пошкоджений CSV") from error
    except (OSError, UnicodeDecodeError, csv.Error) as error:
        raise DataError(f"Не вдалося прочитати файл: {path}") from error
