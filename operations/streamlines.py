"""Расчёт мгновенного поля скоростей и линий тока в фиксированные моменты времени."""

from __future__ import annotations

import numpy as np

from operations.integrator import RungeKuttaIntegrator
from operations.velocity_field import BaseVelocityField


class _UnitDirectionField(BaseVelocityField):
    """Вспомогательное поле единичных направлений v/|v| при замороженном времени t.

    Интегрирование по длине дуги s даёт линию тока: dx/ds = ±v(t, x)/|v(t, x)|.
    """

    def __init__(self, field: BaseVelocityField, t_frozen: float, sign: float = 1.0) -> None:
        """Запоминает исходное поле, замороженный момент времени и направление обхода."""
        self.field = field
        self.t_frozen = t_frozen
        self.sign = sign

    def evaluate(self, t: float, x1: float, x2: float) -> tuple[float, float]:
        """Возвращает единичный вектор скорости в точке (время t игнорируется)."""
        v1, v2 = self.field.evaluate(self.t_frozen, x1, x2)
        norm = float(np.hypot(v1, v2))
        if norm < 1e-12:
            return (0.0, 0.0)
        return (self.sign * v1 / norm, self.sign * v2 / norm)

    def evaluate_grid(self, t, x1_grid, x2_grid):
        """Единичные направления на сетке (не используется при расчёте линий тока)."""
        v1, v2 = self.field.evaluate_grid(self.t_frozen, x1_grid, x2_grid)
        norm = np.maximum(np.hypot(v1, v2), 1e-12)
        return (self.sign * v1 / norm, self.sign * v2 / norm)


class StreamlineCalculator:
    """Вычисляет поле скоростей на регулярной сетке и линии тока для фиксированного t."""

    def __init__(self, velocity_field: BaseVelocityField) -> None:
        """Инициализирует вычислитель линий тока ссылкой на объект поля скоростей."""
        self.velocity_field = velocity_field
        self._rk = RungeKuttaIntegrator.from_table_3()

    def compute_field_on_grid(
        self,
        t: float,
        x1_bounds: tuple[float, float],
        x2_bounds: tuple[float, float],
        grid_size: int = 25,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """Строит регулярную сетку и вычисляет поле скоростей (X1, X2, V1, V2) при фиксированном t."""
        x1 = np.linspace(x1_bounds[0], x1_bounds[1], grid_size)
        x2 = np.linspace(x2_bounds[0], x2_bounds[1], grid_size)
        x1_grid, x2_grid = np.meshgrid(x1, x2)
        v1, v2 = self.velocity_field.evaluate_grid(t, x1_grid, x2_grid)
        return x1_grid, x2_grid, np.asarray(v1, dtype=float), np.asarray(v2, dtype=float)

    def compute_streamline_through_point(
        self,
        t: float,
        point: tuple[float, float],
        x1_bounds: tuple[float, float],
        x2_bounds: tuple[float, float],
        num_points: int = 200,
    ) -> tuple[np.ndarray, np.ndarray]:
        """Рассчитывает линию тока через точку: dx/ds = v/|v| при t = const, в обе стороны."""
        inside = lambda p: (x1_bounds[0] <= p[0] <= x1_bounds[1]
                            and x2_bounds[0] <= p[1] <= x2_bounds[1])
        diag = float(np.hypot(x1_bounds[1] - x1_bounds[0], x2_bounds[1] - x2_bounds[0]))
        h = diag / num_points  # шаг по длине дуги

        def trace(sign: float) -> list[tuple[float, float]]:
            field = _UnitDirectionField(self.velocity_field, t, sign)
            path: list[tuple[float, float]] = []
            pos = (float(point[0]), float(point[1]))
            for _ in range(num_points * 2):
                new = self._rk.step(field, t, pos, h)
                if not inside(new) or np.hypot(new[0] - pos[0], new[1] - pos[1]) < 1e-12:
                    break
                path.append(new)
                pos = new
            return path

        forward = trace(+1.0)
        backward = trace(-1.0)
        coords = backward[::-1] + [(float(point[0]), float(point[1]))] + forward
        arr = np.asarray(coords, dtype=float)
        return arr[:, 0], arr[:, 1]
