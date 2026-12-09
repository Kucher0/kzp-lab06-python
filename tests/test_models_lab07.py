import dataclasses

import pytest

from kzp_lab07.models import Documentary, FeatureFilm, Movie, ReportSummary


def test_feature_film_and_documentary_have_different_scores() -> None:
    feature = FeatureFilm("Фільм", "Режисер", 2020, 120, 8.0)
    documentary = Documentary("Документальний", "Автор", 2020, 90, 8.0)

    assert feature.recommendation_score() == 77.6
    assert documentary.recommendation_score() == 79.1


def test_movie_properties_validate_values() -> None:
    movie = FeatureFilm("Назва", "Режисер", 2020, 100, 8.5)

    movie.rating = 10
    movie.duration = 1
    assert movie.rating == 10.0
    assert movie.duration == 1

    with pytest.raises(ValueError):
        movie.rating = 10.1
    with pytest.raises(ValueError):
        movie.duration = 0
    with pytest.raises(ValueError):
        movie.title = " "


def test_zero_is_valid_rating_boundary() -> None:
    movie = Movie("Назва", "Режисер", 2000, 90, 0)
    assert movie.rating == 0.0


def test_string_repr_and_equality() -> None:
    first = FeatureFilm("Назва", "Режисер", 2000, 90, 8.0)
    second = FeatureFilm("Назва", "Режисер", 2000, 90, 8.0)

    assert str(first) == "Назва (2000) — Режисер"
    assert "FeatureFilm" in repr(first)
    assert first == second
    assert first != Documentary("Назва", "Режисер", 2000, 90, 8.0)


def test_movie_sorting() -> None:
    first = FeatureFilm("Б", "Р", 2000, 90, 8)
    second = FeatureFilm("А", "Р", 2000, 90, 8)
    assert sorted([first, second]) == [second, first]


def test_summary_is_frozen() -> None:
    summary = ReportSummary(7, 5, 8.5, "Фільм", 120, 4)
    with pytest.raises(dataclasses.FrozenInstanceError):
        summary.selected_movies = 6
