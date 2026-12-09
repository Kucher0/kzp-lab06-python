"""Об'єктно-орієнтована модель каталогу фільмів, лабораторна робота № 7."""

from .analysis import build_summary, top_directors
from .loader import load_movies
from .models import Documentary, FeatureFilm, Movie, ReportSummary

__all__ = [
    "Movie",
    "FeatureFilm",
    "Documentary",
    "ReportSummary",
    "load_movies",
    "build_summary",
    "top_directors",
]
