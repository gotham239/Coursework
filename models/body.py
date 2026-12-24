"""Абстрактная модель плоского материального тела при t = 0."""

from __future__ import annotations

from abc import ABC, abstractmethod

from models.point import MaterialPoint


class Body(ABC):
    """Абстрактный базовый класс плоского тела, задаваемого в начальный момент времени."""

    def __init__(self, center: tuple[float, float]) -> None:
        """Инициализирует тело координатами его начального центра C_0."""
        self.center: tuple[float, float] = (float(center[0]), float(center[1]))
        self._boundary_points: list[MaterialPoint] = []
        self._interior_points: list[MaterialPoint] = []

    @property
    def boundary_points(self) -> list[MaterialPoint]:
        """Возвращает список сгенерированных граничных точек тела."""
        return list(self._boundary_points)

    @property
    def interior_points(self) -> list[MaterialPoint]:
        """Возвращает список сгенерированных внутренних точек тела."""
        return list(self._interior_points)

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

    def reset_points(self) -> None:
        """Возвращает все материальные точки тела в начальное положение при t = 0."""
        for point in self.get_points():
            point.reset()

    def __len__(self) -> int:
        """Возвращает общее количество материальных точек тела."""
        return len(self.get_points())
