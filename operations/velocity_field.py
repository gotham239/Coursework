"""Абстрактное и конкретное описание нестационарного поля скоростей."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Callable
from typing import Any


class BaseVelocityField(ABC):
    """Абстрактный базовый класс двумерного поля скоростей v(t, x1, x2)."""

    @abstractmethod
    def evaluate(self, t: float, x1: float, x2: float) -> tuple[float, float]:
        """Вычисляет компоненты скорости (v1, v2) в точке (x1, x2) в момент времени t."""
        pass

    @abstractmethod
    def evaluate_grid(
        self,
        t: float,
        x1_grid: Any,
        x2_grid: Any,
    ) -> tuple[Any, Any]:
        """Вычисляет поле скоростей (V1, V2) на двумерной координатной сетке в момент t."""
        pass


class VelocityField(BaseVelocityField):
    """Поле скоростей вида v1 = -A(t) * x1, v2 = B(t) * x2 на основе передаваемых лямбда-функций."""

    def __init__(
        self,
        a_func: Callable[[float], float],
        b_func: Callable[[float], float],
    ) -> None:
        """Инициализирует поле скоростей функциями A(t) и B(t) (например, лямбда-функциями)."""
        pass

    def evaluate(self, t: float, x1: float, x2: float) -> tuple[float, float]:
        """Вычисляет скорость (v1, v2) = (-A(t) * x1, B(t) * x2)."""
        pass

    def evaluate_grid(
        self,
        t: float,
        x1_grid: Any,
        x2_grid: Any,
    ) -> tuple[Any, Any]:
        """Вычисляет массивы компонент скорости (V1, V2) на сетке в момент времени t."""
        pass
