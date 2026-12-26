"""Модель плоского прямоугольного тела (вариант 4: прямоугольник 4x2)."""

from __future__ import annotations

import numpy as np

from models.body import Body
from models.point import MaterialPoint


class Rectangle(Body):
    """Прямоугольное тело со сторонами, параллельными осям координат."""

    def __init__(
        self,
        center: tuple[float, float] = (-5.0, -3.0),
        width: float = 4.0,
        height: float = 2.0,
        points_per_side: int = 20,
        nx: int = 10,
        ny: int = 6,
    ) -> None:
        """Инициализирует прямоугольник центром C_0, шириной и высотой и строит сетку точек."""
        super().__init__(center=center)
        if width <= 0 or height <= 0:
            raise ValueError("Ширина и высота прямоугольника должны быть положительными.")

        self.width: float = float(width)
        self.height: float = float(height)

        self.validate_position()
        self.generate_boundary_points(points_per_side=points_per_side)
        self.generate_interior_points(nx=nx, ny=ny)

    @property
    def x1_min(self) -> float:
        """Левая граница прямоугольника по оси x1."""
        return self.center[0] - self.width / 2.0

    @property
    def x1_max(self) -> float:
        """Правая граница прямоугольника по оси x1."""
        return self.center[0] + self.width / 2.0

    @property
    def x2_min(self) -> float:
        """Нижняя граница прямоугольника по оси x2."""
        return self.center[1] - self.height / 2.0

    @property
    def x2_max(self) -> float:
        """Верхняя граница прямоугольника по оси x2."""
        return self.center[1] + self.height / 2.0

    @property
    def bounds(self) -> tuple[tuple[float, float], tuple[float, float]]:
        """Возвращает границы прямоугольника в виде ((x1_min, x1_max), (x2_min, x2_max))."""
        return ((self.x1_min, self.x1_max), (self.x2_min, self.x2_max))

    def validate_position(self) -> None:
        """Проверяет, что прямоугольник не пересекает и не касается осей координат."""
        if self.x1_min <= 0.0 <= self.x1_max:
            raise ValueError(
                f"Прямоугольник пересекает или касается оси x1 = 0: "
                f"диапазон по x1 [{self.x1_min}, {self.x1_max}]."
            )
        if self.x2_min <= 0.0 <= self.x2_max:
            raise ValueError(
                f"Прямоугольник пересекает или касается оси x2 = 0: "
                f"диапазон по x2 [{self.x2_min}, {self.x2_max}]."
            )

    def generate_boundary_points(self, points_per_side: int = 20) -> list[MaterialPoint]:
        """Генерирует упорядоченные материальные точки вдоль периметра против часовой стрелки."""
        if points_per_side < 2:
            raise ValueError("Параметр points_per_side должен быть не меньше 2.")

        xs_lr = np.linspace(self.x1_min, self.x1_max, points_per_side)[:-1]
        ys_bt = np.linspace(self.x2_min, self.x2_max, points_per_side)[:-1]
        xs_rl = np.linspace(self.x1_max, self.x1_min, points_per_side)[:-1]
        ys_tb = np.linspace(self.x2_max, self.x2_min, points_per_side)[:-1]

        points: list[MaterialPoint] = []
        # Нижняя сторона (слева направо)
        for i, x1 in enumerate(xs_lr):
            label = "bottom_left" if i == 0 else "boundary_bottom"
            points.append(MaterialPoint(x1, self.x2_min, label=label))
        # Правая сторона (снизу вверх)
        for i, x2 in enumerate(ys_bt):
            label = "bottom_right" if i == 0 else "boundary_right"
            points.append(MaterialPoint(self.x1_max, x2, label=label))
        # Верхняя сторона (справа налево)
        for i, x1 in enumerate(xs_rl):
            label = "top_right" if i == 0 else "boundary_top"
            points.append(MaterialPoint(x1, self.x2_max, label=label))
        # Левая сторона (сверху вниз)
        for i, x2 in enumerate(ys_tb):
            label = "top_left" if i == 0 else "boundary_left"
            points.append(MaterialPoint(self.x1_min, x2, label=label))

        self._boundary_points = points
        return list(self._boundary_points)

    def generate_interior_points(self, nx: int = 10, ny: int = 6) -> list[MaterialPoint]:
        """Генерирует регулярную сетку внутренних материальных точек прямоугольника."""
        if nx < 1 or ny < 1:
            raise ValueError("Размеры внутренней сетки nx и ny должны быть >= 1.")

        xs = np.linspace(self.x1_min, self.x1_max, nx + 2)[1:-1]
        ys = np.linspace(self.x2_min, self.x2_max, ny + 2)[1:-1]

        points: list[MaterialPoint] = [
            MaterialPoint(x1, x2, label="interior")
            for x2 in ys
            for x1 in xs
        ]
        self._interior_points = points
        return list(self._interior_points)

    def get_boundary_points(self) -> list[MaterialPoint]:
        """Возвращает граничные точки в порядке обхода периметра (удобно для отрисовки контура)."""
        return list(self._boundary_points)

    def get_points(self) -> list[MaterialPoint]:
        """Возвращает полный список материальных точек прямоугольника (граница + внутренние)."""
        return [*self._boundary_points, *self._interior_points]

    def __repr__(self) -> str:
        """Возвращает строковое представление прямоугольника."""
        return (
            f"Rectangle(center={self.center}, width={self.width}, "
            f"height={self.height}, points={len(self)})"
        )
