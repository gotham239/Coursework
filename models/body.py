"""Абстрактная модель плоского материального тела при t = 0."""

from __future__ import annotations

from abc import ABC, abstractmethod

from models.point import MaterialPoint


class Body(ABC):
    """Абстрактный базовый класс плоского тела, задаваемого в начальный момент времени."""

    def __init__(self, center: tuple[float, float]) -> None:
        """Инициализирует тело координатами его начального центра C_0."""
        pass

    @abstractmethod
    def validate_position(self) -> None:
        """Проверяет, что тело при t = 0 не пересекает и не касается осей координат."""
        pass

    @abstractmethod
    def generate_boundary_points(self, points_per_side: int = 20) -> list[MaterialPoint]:
        """Генерирует упорядоченный набор материальных точек на границе тела."""
        pass

    @abstractmethod
    def generate_interior_points(self, nx: int = 10, ny: int = 10) -> list[MaterialPoint]:
        """Генерирует набор внутренних материальных точек тела."""
        pass

    @abstractmethod
    def get_points(self) -> list[MaterialPoint]:
        """Возвращает все материальные точки тела для интегрирования."""
        pass
