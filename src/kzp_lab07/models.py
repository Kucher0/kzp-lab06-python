"""Модель фільмів, підтипи, протокол і підсумкове значення."""

from dataclasses import dataclass
from typing import Protocol


class Recommendable(Protocol):
    """Контракт об'єктів, для яких можна обчислити рекомендаційний бал."""

    title: str
    director: str

    def recommendation_score(self) -> float:
        """Повертає рекомендаційний бал фільму."""
        ...


class Movie:
    """Базовий фільм із перевіркою основних атрибутів."""

    def __init__(
        self,
        title: str,
        director: str,
        year: int,
        duration: int,
        rating: float,
    ) -> None:
        self.title = title
        self.director = director
        self.year = year
        self.duration = duration
        self.rating = rating

    @property
    def title(self) -> str:
        """Назва фільму."""
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Назва фільму не може бути порожньою")
        self._title = value.strip()

    @property
    def director(self) -> str:
        """Ім'я режисера."""
        return self._director

    @director.setter
    def director(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Ім'я режисера не може бути порожнім")
        self._director = value.strip()

    @property
    def year(self) -> int:
        """Рік випуску фільму."""
        return self._year

    @year.setter
    def year(self, value: int) -> None:
        if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
            raise ValueError("Рік має бути додатним цілим числом")
        self._year = value

    @property
    def duration(self) -> int:
        """Тривалість фільму в хвилинах."""
        return self._duration

    @duration.setter
    def duration(self, value: int) -> None:
        if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
            raise ValueError("Тривалість має бути додатним цілим числом")
        self._duration = value

    @property
    def rating(self) -> float:
        """Оцінка фільму в діапазоні від 0 до 10."""
        return self._rating

    @rating.setter
    def rating(self, value: float) -> None:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Оцінка має бути числом у межах 0..10")
        numeric_value = float(value)
        if not 0 <= numeric_value <= 10:
            raise ValueError("Оцінка має бути числом у межах 0..10")
        self._rating = numeric_value

    def recommendation_score(self) -> float:
        """Контракт для підтипів; формула визначається конкретним видом фільму."""
        raise NotImplementedError("Підтип має реалізувати recommendation_score()")

    def __str__(self) -> str:
        return f"{self.title} ({self.year}) — {self.director}"

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}(title={self.title!r}, "
            f"director={self.director!r}, year={self.year!r}, "
            f"duration={self.duration!r}, rating={self.rating!r})"
        )

    def __eq__(self, other: object) -> bool:
        if type(self) is not type(other):
            return NotImplemented
        return (
            self.title,
            self.director,
            self.year,
            self.duration,
            self.rating,
        ) == (
            other.title,
            other.director,
            other.year,
            other.duration,
            other.rating,
        )

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Movie):
            return NotImplemented
        return (self.title, self.year) < (other.title, other.year)


class FeatureFilm(Movie):
    """Ігровий фільм: оцінка враховує тривалість зі штрафом за довжину."""

    def recommendation_score(self) -> float:
        return round(self.rating * 10 - self.duration * 0.02, 2)


class Documentary(Movie):
    """Документальний фільм: тривалість має меншу вагу у формулі."""

    def recommendation_score(self) -> float:
        return round(self.rating * 10 - self.duration * 0.01, 2)


@dataclass(frozen=True)
class ReportSummary:
    """Незмінний підсумок обробки каталогу."""

    total_movies: int
    selected_movies: int
    average_rating: float | None
    longest_title: str | None
    longest_duration: int | None
    director_count: int
