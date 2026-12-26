"""Точка входа: расчёт траекторий тела и построение всех графиков (вариант 4)."""

from __future__ import annotations

from models.rectangle import Rectangle
from operations.integrator import RungeKuttaIntegrator
from operations.streamlines import StreamlineCalculator
from operations.velocity_field import VelocityField
from operations.visualizer import Visualizer

T_START, T_END, DT = 0.0, 1.0, 0.01
SNAPSHOT_TIMES = (0.2, 0.6, 1.0)
COMPARE_TIME = 0.6
X1_BOUNDS = (-8.0, -1.0)
X2_BOUNDS = (-5.0, -0.5)


def main() -> None:
    """Связывает модели и операции, запускает расчёт и сохраняет графики в figures/."""
    body = Rectangle(center=(-5.0, -3.0), width=4.0, height=2.0)
    field = VelocityField()  # A(t) = t^2, B(t) = -sin(t)
    integrator = RungeKuttaIntegrator.from_table_3()
    trajectories = integrator.integrate_body(body, field, T_START, T_END, DT)

    calculator = StreamlineCalculator(field)
    viz = Visualizer("figures")

    paths = [
        viz.plot_trajectories_and_deformation(body, trajectories, X1_BOUNDS, X2_BOUNDS)
    ]
    paths += viz.plot_velocity_and_streamlines(
        calculator, SNAPSHOT_TIMES, X1_BOUNDS, X2_BOUNDS,
        body=body, trajectories=trajectories,
    )
    corner = next(tr for tr in trajectories if tr.point.label == "bottom_left")
    paths.append(
        viz.plot_trajectory_vs_streamline(
            corner, calculator, COMPARE_TIME, X1_BOUNDS, X2_BOUNDS
        )
    )
    print("Сохранено графиков:", len(paths))
    for p in paths:
        print(" ", p)


if __name__ == "__main__":
    main()
