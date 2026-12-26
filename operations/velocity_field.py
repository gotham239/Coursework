"""Абстрактное и конкретное описание нестационарного поля скоростей."""

from __future__ import annotations

import math
from abc import ABC, abstractmethod
from collections.abc import Callable
from typing import Any


class BaseVelocityField(ABC):
    """Абстрактный базовый класс двумерного поля скоростей v(t, x1, x2)."""

    @abstractmethod
    def evaluate(self, t: float, x1: float, x2: float) -> tuple[float, float]:
        """Вычисляет компоненты скорости (v1, v2) в точке (x1, x2) в момент времени t."""

    @abstractmethod
    def evaluate_grid(
        self,
        t: float,
        x1_grid: Any,
        x2_grid: Any,
    ) -> tuple[Any, Any]:
        """Вычисляет поле скоростей (V1, V2) на двумерной координатной сетке в момент t."""


class VelocityField(BaseVelocityField):
    """Поле скоростей v1 = -A(t) * x1, v2 = B(t) * x2 на основе лямбда-функций.

    По умолчанию заданы функции варианта 4: A(t) = t^2, B(t) = -sin(t).
    """

    def __init__(
        self,
        a_func: Callable[[float], float] = lambda t: t ** 2,
        b_func: Callable[[float], float] = lambda t: -math.sin(t),
    ) -> None:
        """Инициализирует поле скоростей функциями A(t) и B(t) (лямбда-функциями)."""
        self.a_func = a_func
        self.b_func = b_func
        # Компоненты скорости заданы лямбда-функциями; работают и для float, и для numpy-массивов.
        self.v1: Callable[[float, Any, Any], Any] = lambda t, x1, x2: -self.a_func(t) * x1
        self.v2: Callable[[float, Any, Any], Any] = lambda t, x1, x2: self.b_func(t) * x2

    def evaluate(self, t: float, x1: float, x2: float) -> tuple[float, float]:
        """Вычисляет скорость (v1, v2) = (-A(t) * x1, B(t) * x2)."""
        return (float(self.v1(t, x1, x2)), float(self.v2(t, x1, x2)))

    def evaluate_grid(
        self,
        t: float,
        x1_grid: Any,
        x2_grid: Any,
    ) -> tuple[Any, Any]:
        """Вычисляет массивы компонент скорости (V1, V2) на сетке в момент времени t."""
        return (self.v1(t, x1_grid, x2_grid), self.v2(t, x1_grid, x2_grid))

    def __repr__(self) -> str:
        """Возвращает строковое представление поля скоростей."""
        return "VelocityField(v1=-A(t)*x1, v2=B(t)*x2)"
