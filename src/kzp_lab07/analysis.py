"""Аналіз каталогу через спільний протокол, без перевірки підтипів."""

from collections import defaultdict

from .models import Movie, Recommendable, ReportSummary

MINIMUM_RATING = 8.0


def top_rated_movies(
    movies: list[Movie], minimum_rating: float = MINIMUM_RATING
) -> list[Movie]:
    """Повертає фільми, оцінка яких не нижча за заданий поріг."""
    return [movie for movie in movies if movie.rating >= minimum_rating]


def top_directors(movies: list[Recommendable], limit: int = 3) -> list[tuple[str, float]]:
    """Повертає режисерів за середнім recommendation score у спадному порядку."""
    if limit < 1:
        raise ValueError("Кількість режисерів має бути додатною")
    scores: dict[str, list[float]] = defaultdict(list)
    for movie in movies:
        scores[movie.director].append(movie.recommendation_score())
    ranked = [
        (director, sum(values) / len(values))
        for director, values in scores.items()
    ]
    return sorted(ranked, key=lambda item: (-item[1], item[0]))[:limit]


def build_summary(movies: list[Movie]) -> ReportSummary:
    """Створює незмінний підсумок, сумісний за показниками з ЛР6."""
    selected = top_rated_movies(movies)
    average = (
        sum(movie.rating for movie in selected) / len(selected)
        if selected
        else None
    )
    longest = min(
        selected,
        key=lambda movie: (-movie.duration, movie.title, movie.year),
        default=None,
    )
    return ReportSummary(
        total_movies=len(movies),
        selected_movies=len(selected),
        average_rating=average,
        longest_title=longest.title if longest else None,
        longest_duration=longest.duration if longest else None,
        director_count=len({movie.director for movie in selected}),
    )
