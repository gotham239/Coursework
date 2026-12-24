"""Абстрактный численный интегратор и метод Рунге–Кутты по таблице Бутчера."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence

from models.body import Body
from models.point import MaterialPoint
from models.trajectory import Trajectory
from operations.velocity_field import BaseVelocityField


class Integrator(ABC):
    """Абстрактный базовый класс численного интегратора уравнений движения точек."""

    @abstractmethod
    def step(
        self,
        velocity_field: BaseVelocityField,
        t: float,
        position: tuple[float, float],
        dt: float,
    ) -> tuple[float, float]:
        """Выполняет один шаг интегрирования из положения position на шаг dt."""
        pass

    @abstractmethod
    def integrate_point(
        self,
        point: MaterialPoint,
        velocity_field: BaseVelocityField,
        t_start: float,
        t_end: float,
        dt: float,
    ) -> Trajectory:
        """Интегрирует траекторию одной материальной точки от t_start до t_end."""
        pass

    @abstractmethod
    def integrate_body(
        self,
        body: Body,
        velocity_field: BaseVelocityField,
        t_start: float,
        t_end: float,
        dt: float,
    ) -> list[Trajectory]:
        """Интегрирует траектории всех материальных точек плоского тела."""
        pass


class RungeKuttaIntegrator(Integrator):
    """Явный метод Рунге–Кутты, задаваемый произвольной таблицей Бутчера (c, a, b)."""

    def __init__(
        self,
        c: Sequence[float],
        a: Sequence[Sequence[float]],
        b: Sequence[float],
    ) -> None:
        """Инициализирует интегратор узлами c, матрицей коэффициентов a и весами b таблицы Бутчера."""
        pass

    def step(
        self,
        velocity_field: BaseVelocityField,
        t: float,
        position: tuple[float, float],
        dt: float,
    ) -> tuple[float, float]:
        """Выполняет один шаг явного метода Рунге–Кутты по заданной таблице Бутчера."""
        pass

    def integrate_point(
        self,
        point: MaterialPoint,
        velocity_field: BaseVelocityField,
        t_start: float,
        t_end: float,
        dt: float,
    ) -> Trajectory:
        """Строит траекторию материальной точки методом Рунге–Кутты на [t_start, t_end]."""
        pass

    def integrate_body(
        self,
        body: Body,
        velocity_field: BaseVelocityField,
        t_start: float,
        t_end: float,
        dt: float,
    ) -> list[Trajectory]:
        """Рассчитывает траектории всех материальных точек тела."""
        pass
