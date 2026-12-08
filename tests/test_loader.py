from pathlib import Path

import pytest

from kzp_lab06.errors import DataError
from kzp_lab06.loader import load_records

HEADER = "title,director,year,duration,rating\n"


def make_csv(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "input.csv"
    path.write_text(text, encoding="utf-8")
    return path


def test_valid_row_is_typed_and_comma_is_kept(tmp_path: Path) -> None:
    path = make_csv(tmp_path, HEADER + '"Добрий, поганий, злий", Леоне ,1966,178,8.8\n')

    assert load_records(path) == [
        {
            "title": "Добрий, поганий, злий",
            "director": "Леоне",
            "year": 1966,
            "duration": 178,
            "rating": 8.8,
        }
    ]


def test_header_only_gives_empty_list(tmp_path: Path) -> None:
    assert load_records(make_csv(tmp_path, HEADER)) == []


@pytest.mark.parametrize(
    "text",
    ["", "title,director,year,duration\n", "title,director,year,duration,rating,rating\n"],
)
def test_bad_header(tmp_path: Path, text: str) -> None:
    with pytest.raises(DataError, match="заголовок"):
        load_records(make_csv(tmp_path, text))


@pytest.mark.parametrize(
    ("row", "message"),
    [
        ("A,B,рік,100,8", "поле year"),
        ("A,B,2000,100", "поле rating"),
        ("A,,2000,100,8", "поле director"),
        ("A,B,0,100,8", "поле year"),
        ("A,B,2000,-1,8", "поле duration"),
        ("A,B,2000,100,-0.1", "поле rating"),
        ("A,B,2000,100,10.1", "поле rating"),
        ("A,B,2000,100,nan", "поле rating"),
        ("A,B,2000,100,8,зайве", "зайві"),
        ('"A,B,2000,100,8', "пошкоджений CSV"),
    ],
)
def test_bad_row_reports_line(tmp_path: Path, row: str, message: str) -> None:
    with pytest.raises(DataError, match=f"Рядок 2: .*{message}"):
        load_records(make_csv(tmp_path, HEADER + row + "\n"))


def test_conversion_error_keeps_cause(tmp_path: Path) -> None:
    with pytest.raises(DataError) as caught:
        load_records(make_csv(tmp_path, HEADER + "A,B,2000,x,8\n"))

    assert isinstance(caught.value.__cause__, ValueError)


@pytest.mark.parametrize("rating", ["0", "10"])
def test_rating_bounds_are_allowed(tmp_path: Path, rating: str) -> None:
    path = make_csv(tmp_path, HEADER + f"A,B,2000,100,{rating}\n")

    assert load_records(path)[0]["rating"] == float(rating)


def test_missing_file(tmp_path: Path) -> None:
    with pytest.raises(DataError) as caught:
        load_records(tmp_path / "none.csv")

    assert isinstance(caught.value.__cause__, OSError)


def test_not_utf8(tmp_path: Path) -> None:
    path = tmp_path / "input.csv"
    path.write_bytes((HEADER + "Дюна,B,2000,100,8\n").encode("cp1251"))

    with pytest.raises(DataError):
        load_records(path)
