"""Командний рядок і перетворення помилок на коди завершення."""

import argparse
import sys
from pathlib import Path

from .analysis import make_summary
from .errors import DataError
from .loader import load_records
from .reporting import format_report, write_report


def main(argv: list[str] | None = None) -> int:
    """Будує звіт. Повертає 0 у разі успіху та 2 у разі помилки."""
    # Консоль Windows може мати інше кодування.
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(prog="kzp-lab06", description="Звіт за каталогом фільмів")
    parser.add_argument("input_csv", type=Path)
    parser.add_argument("output_report", type=Path)
    args = parser.parse_args(argv)

    try:
        if args.input_csv.resolve() == args.output_report.resolve():
            raise DataError("Вхідний і вихідний файли мають бути різними")
        records = load_records(args.input_csv)
        write_report(args.output_report, format_report(make_summary(records)))
    except DataError as error:
        print(f"Помилка даних: {error}", file=sys.stderr)
        return 2
    except OSError as error:
        print(f"Помилка запису звіту: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
