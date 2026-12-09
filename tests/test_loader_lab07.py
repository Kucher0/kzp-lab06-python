import pytest

from kzp_lab07.errors import DataError
from kzp_lab07.loader import build_movie, load_movies
from kzp_lab07.models import Documentary, FeatureFilm


def test_build_movie_selects_subtype_by_duration() -> None:
    common = {"title": "Назва", "director": "Режисер", "year": "2000", "rating": "8.0"}
    assert isinstance(build_movie({**common, "duration": "120"}), FeatureFilm)
    assert isinstance(build_movie({**common, "duration": "119"}), Documentary)


def test_build_movie_rejects_invalid_values() -> None:
    row = {
        "title": "Назва",
        "director": "Режисер",
        "year": "2000",
        "duration": "0",
        "rating": "8.0",
    }
    with pytest.raises(DataError):
        build_movie(row)


def test_load_movies_from_csv(tmp_path) -> None:
    path = tmp_path / "movies.csv"
    path.write_text(
        "title,director,year,duration,rating\n"
        "A,Director,2000,120,8.0\n"
        "B,Director,2001,90,7.0\n",
        encoding="utf-8",
    )
    movies = load_movies(path)
    assert len(movies) == 2


def test_empty_csv_returns_empty_list(tmp_path) -> None:
    path = tmp_path / "empty.csv"
    path.write_text("title,director,year,duration,rating\n", encoding="utf-8")
    assert load_movies(path) == []


def test_broken_csv_header_is_rejected(tmp_path) -> None:
    path = tmp_path / "broken.csv"
    path.write_text("title,director\nA,B\n", encoding="utf-8")
    with pytest.raises(DataError):
        load_movies(path)
