"""Командний рядок лабораторної роботи № 7."""

import argparse
import sys
from pathlib import Path

from .analysis import build_summary
from .errors import DataError
from .loader import load_movies
from .reporting import format_report, write_report


def main(argv: list[str] | None = None) -> int:
    """Створює звіт; повертає 0 у разі успіху та 2 у разі помилки."""
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        prog="kzp-lab07",
        description="Об'єктно-орієнтований звіт за каталогом фільмів",
    )
    parser.add_argument("input_csv", type=Path)
    parser.add_argument("output_report", type=Path)
    args = parser.parse_args(argv)

    try:
        if args.input_csv.resolve() == args.output_report.resolve():
            raise DataError("Вхідний і вихідний файли мають бути різними")
        movies = load_movies(args.input_csv)
        summary = build_summary(movies)
        write_report(args.output_report, format_report(movies, summary))
    except DataError as error:
        print(f"Помилка даних: {error}", file=sys.stderr)
        return 2
    except OSError as error:
        print(f"Помилка запису звіту: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
