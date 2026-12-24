"""Модель материальной точки плоского деформируемого тела."""

from __future__ import annotations

import numpy as np


class MaterialPoint:
    """Материальная точка плоского тела с начальными и текущими координатами."""

    _id_counter: int = 0

    def __init__(
        self,
        x1: float,
        x2: float,
        point_id: int | None = None,
        label: str | None = None,
    ) -> None:
        """Инициализирует материальную точку начальными координатами (x1, x2)."""
        if point_id is None:
            MaterialPoint._id_counter += 1
            self._id = MaterialPoint._id_counter
        else:
            self._id = int(point_id)
            if self._id > MaterialPoint._id_counter:
                MaterialPoint._id_counter = self._id

        self.x1_0: float = float(x1)
        self.x2_0: float = float(x2)
        self.x1: float = self.x1_0
        self.x2: float = self.x2_0
        self.label: str | None = label

    @property
    def id(self) -> int:
        """Возвращает уникальный идентификатор материальной точки."""
        return self._id

    @property
    def coordinates(self) -> tuple[float, float]:
        """Возвращает текущие координаты материальной точки (x1, x2)."""
        return (self.x1, self.x2)

    @property
    def initial_coordinates(self) -> tuple[float, float]:
        """Возвращает начальные координаты материальной точки при t = 0."""
        return (self.x1_0, self.x2_0)

    def as_array(self) -> np.ndarray:
        """Возвращает текущие координаты точки в виде массива numpy."""
        return np.array([self.x1, self.x2], dtype=float)

    def move_to(self, x1: float, x2: float) -> None:
        """Обновляет текущие координаты материальной точки."""
        self.x1 = float(x1)
        self.x2 = float(x2)

    def reset(self) -> None:
        """Возвращает материальную точку в начальное положение при t = 0."""
        self.x1 = self.x1_0
        self.x2 = self.x2_0

    def __repr__(self) -> str:
        """Возвращает удобное строковое представление материальной точки."""
        label_part = f", label={self.label!r}" if self.label is not None else ""
        return (
            f"MaterialPoint(id={self._id}, "
            f"x1={self.x1:.4f}, x2={self.x2:.4f}{label_part})"
        )
