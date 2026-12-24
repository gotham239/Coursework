"""Модель плоского прямоугольного тела (вариант 4: прямоугольник 4x2)."""

from __future__ import annotations

from models.body import Body
from models.point import MaterialPoint


class Rectangle(Body):
    """Прямоугольное тело со сторонами, параллельными осям координат."""

    def __init__(
        self,
        center: tuple[float, float],
        width: float,
        height: float,
    ) -> None:
        """Инициализирует прямоугольник центром C_0, шириной и высотой."""
        pass

    def validate_position(self) -> None:
        """Проверяет, что прямоугольник не пересекает и не касается осей координат."""
        pass

    def generate_boundary_points(self, points_per_side: int = 20) -> list[MaterialPoint]:
        """Генерирует материальные точки вдоль периметра прямоугольника."""
        pass

    def generate_interior_points(self, nx: int = 10, ny: int = 10) -> list[MaterialPoint]:
        """Генерирует сетку внутренних материальных точек прямоугольника."""
        pass

    def get_points(self) -> list[MaterialPoint]:
        """Возвращает полный список материальных точек прямоугольника."""
        pass
