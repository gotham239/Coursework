"""Абстрактный численный интегратор уравнений движения материальных точек."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence

import numpy as np

from models.body import Body
from models.point import MaterialPoint
from models.trajectory import Trajectory
from operations.velocity_field import BaseVelocityField


class Integrator(ABC):
    """Абстрактный интегратор: один шаг (абстрактно) и полная траектория (на его основе)."""

    @abstractmethod
    def step(
        self,
        velocity_field: BaseVelocityField,
        t: float,
        position: tuple[float, float],
        dt: float,
    ) -> tuple[float, float]:
        """Выполняет один шаг интегрирования из положения position в момент t на шаг dt."""

    def integrate_point(
        self,
        point: MaterialPoint,
        velocity_field: BaseVelocityField,
        t_start: float,
        t_end: float,
        dt: float,
    ) -> Trajectory:
        """Интегрирует траекторию точки от t_start до t_end, стартуя из её начального положения."""
        if dt <= 0:
            raise ValueError("Шаг dt должен быть положительным.")
        if t_end <= t_start:
            raise ValueError("Необходимо t_end > t_start.")

        n_steps = max(1, int(round((t_end - t_start) / dt)))
        h = (t_end - t_start) / n_steps  # подгоняем шаг так, чтобы точно попасть в t_end
        times = t_start + h * np.arange(n_steps + 1)
        times[-1] = t_end

        positions = np.empty((n_steps + 1, 2), dtype=float)
        positions[0] = point.initial_coordinates
        for i in range(n_steps):
            positions[i + 1] = self.step(
                velocity_field, float(times[i]), tuple(positions[i]), h
            )

        point.move_to(*positions[-1])
        return Trajectory(point, times, positions)

    def integrate_body(
        self,
        body: Body,
        velocity_field: BaseVelocityField,
        t_start: float,
        t_end: float,
        dt: float,
    ) -> list[Trajectory]:
        """Интегрирует траектории всех материальных точек тела."""
        return [
            self.integrate_point(p, velocity_field, t_start, t_end, dt)
            for p in body.get_points()
        ]


class RungeKuttaIntegrator(Integrator):
    """Явный метод Рунге–Кутты, задаваемый таблицей Бутчера (c, a, b)."""

    def __init__(
        self,
        c: Sequence[float],
        a: Sequence[Sequence[float]],
        b: Sequence[float],
    ) -> None:
        """Инициализирует интегратор узлами c, матрицей a и весами b таблицы Бутчера."""
        self.c = np.asarray(c, dtype=float)
        self.a = np.asarray(a, dtype=float)
        self.b = np.asarray(b, dtype=float)
        s = self.b.size
        if self.c.shape != (s,) or self.a.shape != (s, s):
            raise ValueError("Размеры c, a и b таблицы Бутчера несогласованы.")
        if np.any(np.triu(self.a) != 0.0):
            raise ValueError("Метод должен быть явным: матрица a строго нижнетреугольная.")
        if not np.isclose(self.b.sum(), 1.0):
            raise ValueError("Сумма весов b должна быть равна 1.")
        self.stages: int = s

    @classmethod
    def from_table_3(cls) -> RungeKuttaIntegrator:
        """Создаёт интегратор по таблице Бутчера №3 (3 стадии, вариант 4)."""
        return cls(
            c=[0.0, 1 / 2, 1.0],
            a=[[0.0, 0.0, 0.0],
               [1 / 2, 0.0, 0.0],
               [-1.0, 2.0, 0.0]],
            b=[1 / 6, 2 / 3, 1 / 6],
        )

    def step(
        self,
        velocity_field: BaseVelocityField,
        t: float,
        position: tuple[float, float],
        dt: float,
    ) -> tuple[float, float]:
        """Один шаг: k_i = f(t + c_i*dt, y + dt*sum_j a_ij k_j), y_new = y + dt*sum_i b_i k_i."""
        y = np.asarray(position, dtype=float)
        k = np.zeros((self.stages, 2), dtype=float)
        for i in range(self.stages):
            y_stage = y + dt * (self.a[i, :i] @ k[:i])
            k[i] = velocity_field.evaluate(t + self.c[i] * dt, y_stage[0], y_stage[1])
        y_new = y + dt * (self.b @ k)
        return (float(y_new[0]), float(y_new[1]))
