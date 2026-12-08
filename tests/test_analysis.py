import pytest

from kzp_lab06.analysis import longest_movie, make_summary


def movie(title: str, director: str, duration: int, rating: float) -> dict[str, object]:
    return {
        "title": title,
        "director": director,
        "year": 2000,
        "duration": duration,
        "rating": rating,
    }


RECORDS = [
    movie("B", "Нолан", 150, 9.0),
    movie("A", "Нолан", 120, 8.0),
    movie("C", "Кемерон", 200, 7.9),
]


def test_summary_selects_by_rating_including_bound() -> None:
    summary = make_summary(RECORDS)

    assert summary["count"] == 2
    assert summary["directors"] == {"Нолан"}
    assert summary["count_by_director"] == {"Нолан": 2}
    assert summary["average_rating"] == pytest.approx(8.5)
    assert summary["longest"]["title"] == "B"


@pytest.mark.parametrize("records", [[], [movie("C", "Кемерон", 200, 7.9)]])
def test_empty_selection(records: list) -> None:
    summary = make_summary(records, "duration")

    assert summary["count"] == 0
    assert summary["directors"] == set()
    assert summary["count_by_director"] == {}
    assert summary["average_rating"] is None
    assert summary["longest"] is None
    assert summary["duration"] == 0.0


def test_args_kwargs_and_default_threshold() -> None:
    summary = make_summary(RECORDS, "duration", "rating", duration="Хвилини")

    assert summary["Хвилини"] == 270.0
    assert summary["rating"] == pytest.approx(17.0)


def test_custom_threshold() -> None:
    assert make_summary(RECORDS, minimum_rating=7.0)["count"] == 3


@pytest.mark.parametrize(("metrics", "labels"), [(("budget",), {}), ((), {"budget": "Б"})])
def test_unknown_metric(metrics: tuple, labels: dict) -> None:
    with pytest.raises(ValueError, match="budget"):
        make_summary([], *metrics, **labels)


def test_longest_tie_is_resolved_by_title() -> None:
    records = [movie("B", "X", 100, 9.0), movie("A", "Y", 100, 9.0)]

    assert longest_movie(records)["title"] == "A"
