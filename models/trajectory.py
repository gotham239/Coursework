"""Модель траектории движения материальной точки во времени."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np

from models.point import MaterialPoint


class Trajectory:
    """Хранит дискретную траекторию материальной точки на отрезке времени."""

    def __init__(
        self,
        point: MaterialPoint,
        times: Sequence[float] | np.ndarray,
        positions: Sequence[tuple[float, float]] | np.ndarray,
    ) -> None:
        """Инициализирует траекторию по точке, массиву моментов времени и координатам."""
        times_arr = np.asarray(times, dtype=float)
        positions_arr = np.asarray(positions, dtype=float)

        if times_arr.ndim != 1 or times_arr.size == 0:
            raise ValueError("Массив моментов времени должен быть непустым одномерным.")
        if positions_arr.ndim != 2 or positions_arr.shape != (times_arr.size, 2):
            raise ValueError(
                "Массив координат должен иметь форму (N, 2), совпадающую с длиной times."
            )
        if times_arr.size > 1 and np.any(np.diff(times_arr) <= 0):
            raise ValueError("Моменты времени должны строго возрастать.")

        self.point: MaterialPoint = point
        self.times: np.ndarray = times_arr
        self.positions: np.ndarray = positions_arr

    @property
    def x1(self) -> np.ndarray:
        """Возвращает массив координат x1(t) вдоль траектории."""
        return self.positions[:, 0]

    @property
    def x2(self) -> np.ndarray:
        """Возвращает массив координат x2(t) вдоль траектории."""
        return self.positions[:, 1]

    def start_position(self) -> tuple[float, float]:
        """Возвращает начальное положение точки при t = t_0."""
        return (float(self.positions[0, 0]), float(self.positions[0, 1]))

    def end_position(self) -> tuple[float, float]:
        """Возвращает конечное положение точки при t = t_end."""
        return (float(self.positions[-1, 0]), float(self.positions[-1, 1]))

    def position_at(self, t: float) -> tuple[float, float]:
        """Возвращает координаты точки в момент времени t (с линейной интерполяцией)."""
        t_val = float(t)
        tol = 1e-12
        if t_val < self.times[0] - tol or t_val > self.times[-1] + tol:
            raise ValueError(
                f"Момент времени t={t_val} выходит за пределы "
                f"[{self.times[0]}, {self.times[-1]}]."
            )
        t_clamped = float(np.clip(t_val, self.times[0], self.times[-1]))
        x1_val = float(np.interp(t_clamped, self.times, self.x1))
        x2_val = float(np.interp(t_clamped, self.times, self.x2))
        return (x1_val, x2_val)

    def __len__(self) -> int:
        """Возвращает число узлов времени в траектории."""
        return int(self.times.size)

    def __repr__(self) -> str:
        """Возвращает краткое строковое представление траектории."""
        return (
            f"Trajectory(point_id={self.point.id}, steps={len(self)}, "
            f"t=[{self.times[0]:.3f}, {self.times[-1]:.3f}])"
        )
