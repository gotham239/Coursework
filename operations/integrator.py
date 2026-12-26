"""Абстрактный численный интегратор уравнений движения материальных точек."""

from __future__ import annotations

from abc import ABC, abstractmethod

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
