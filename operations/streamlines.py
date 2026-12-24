"""Расчёт мгновенного поля скоростей и линий тока в фиксированные моменты времени."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from operations.velocity_field import BaseVelocityField


class StreamlineCalculator:
    """Вычисляет поле скоростей на сетке и линии тока для фиксированного момента времени t."""

    def __init__(self, velocity_field: BaseVelocityField) -> None:
        """Инициализирует вычислитель линий тока ссылкой на объект поля скоростей."""
        pass

    def compute_field_on_grid(
        self,
        t: float,
        x1_bounds: tuple[float, float],
        x2_bounds: tuple[float, float],
        grid_size: int = 25,
    ) -> tuple[Any, Any, Any, Any]:
        """Формирует координатную сетку и вычисляет поле скоростей (X1, X2, V1, V2) при фиксированном t."""
        pass

    def compute_streamline_through_point(
        self,
        t: float,
        point: tuple[float, float],
        x1_bounds: tuple[float, float],
        x2_bounds: tuple[float, float],
        num_points: int = 200,
    ) -> tuple[Sequence[float], Sequence[float]]:
        """Рассчитывает линию тока, проходящую через заданную точку в момент времени t."""
        pass
