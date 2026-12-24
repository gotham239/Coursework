"""Модель траектории движения материальной точки во времени."""

from __future__ import annotations

from collections.abc import Sequence

from models.point import MaterialPoint


class Trajectory:
    """Хранит дискретную траекторию материальной точки на отрезке времени."""

    def __init__(
        self,
        point: MaterialPoint,
        times: Sequence[float],
        positions: Sequence[tuple[float, float]],
    ) -> None:
        """Инициализирует траекторию по точке, массиву моментов времени и координатам."""
        pass

    def start_position(self) -> tuple[float, float]:
        """Возвращает начальное положение точки при t = t_0."""
        pass

    def end_position(self) -> tuple[float, float]:
        """Возвращает конечное положение точки при t = t_end."""
        pass

    def position_at(self, t: float) -> tuple[float, float]:
        """Возвращает координаты точки в ближайший или заданный момент времени t."""
        pass
