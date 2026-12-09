import pytest

from kzp_lab07.analysis import build_summary, top_directors
from kzp_lab07.models import Documentary, FeatureFilm


@pytest.fixture
def movies():
    return [
        FeatureFilm("A", "Режисер 1", 2000, 120, 9.0),
        Documentary("B", "Режисер 1", 2001, 90, 8.0),
        FeatureFilm("C", "Режисер 2", 2002, 150, 7.9),
    ]


def test_summary_matches_lab06_selection_rules(movies) -> None:
    summary = build_summary(movies)
    assert summary.total_movies == 3
    assert summary.selected_movies == 2
    assert summary.average_rating == pytest.approx(8.5)
    assert summary.longest_title == "A"
    assert summary.longest_duration == 120
    assert summary.director_count == 1


def test_top_directors_uses_shared_protocol(movies) -> None:
    result = top_directors(movies)
    assert result[0][0] == "Режисер 1"
    assert result[0][1] == pytest.approx(
        (
            FeatureFilm("A", "Режисер 1", 2000, 120, 9).recommendation_score()
            + Documentary("B", "Режисер 1", 2001, 90, 8).recommendation_score()
        )
        / 2
    )


def test_empty_input() -> None:
    summary = build_summary([])
    assert summary.selected_movies == 0
    assert summary.average_rating is None
    assert summary.longest_title is None
    assert top_directors([]) == []


def test_top_directors_limit_must_be_positive(movies) -> None:
    with pytest.raises(ValueError):
        top_directors(movies, 0)
