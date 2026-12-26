"""Визуализация траекторий, деформации тела, поля скоростей и линий тока."""

from __future__ import annotations

import os
from collections.abc import Sequence

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from models.body import Body
from models.trajectory import Trajectory
from operations.streamlines import StreamlineCalculator


class Visualizer:
    """Строит и сохраняет графики результатов моделирования в каталог figures/."""

    def __init__(self, output_dir: str = "figures") -> None:
        """Инициализирует визуализатор и задаёт каталог для сохранения графиков."""
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def _save(self, fig: plt.Figure, filename: str) -> str:
        """Сохраняет рисунок в каталог вывода и закрывает его."""
        path = os.path.join(self.output_dir, filename)
        fig.savefig(path, dpi=150)
        plt.close(fig)
        return path

    @staticmethod
    def _boundary_loop(
        body: Body, trajectories: Sequence[Trajectory], t: float
    ) -> np.ndarray:
        """Возвращает замкнутый контур тела в момент t по траекториям граничных точек."""
        by_id = {tr.point.id: tr for tr in trajectories}
        pts = [by_id[p.id].position_at(t) for p in body.boundary_points]
        pts.append(pts[0])
        return np.asarray(pts)

    def plot_trajectories_and_deformation(
        self,
        initial_body: Body,
        trajectories: Sequence[Trajectory],
        x1_bounds: tuple[float, float] | None = None,
        x2_bounds: tuple[float, float] | None = None,
        filename: str = "trajectories_and_deformation.png",
    ) -> str:
        """Строит траектории точек, начальную и деформированную формы тела."""
        t0 = trajectories[0].times[0]
        t1 = trajectories[0].times[-1]
        fig, ax = plt.subplots(figsize=(9, 5))
        for tr in trajectories:
            ax.plot(tr.x1, tr.x2, color="gray", lw=0.6)
        for t, color in ((t0, "tab:blue"), (t1, "tab:red")):
            loop = self._boundary_loop(initial_body, trajectories, t)
            ax.plot(loop[:, 0], loop[:, 1], color=color, lw=2, label=f"t = {t:g}")
        ax.set_xlabel("x1")
        ax.set_ylabel("x2")
        ax.set_title("Траектории точек и форма тела")
        if x1_bounds:
            ax.set_xlim(*x1_bounds)
        if x2_bounds:
            ax.set_ylim(*x2_bounds)
        ax.set_aspect("equal")
        ax.legend()
        return self._save(fig, filename)

    def plot_velocity_and_streamlines(
        self,
        calculator: StreamlineCalculator,
        times: Sequence[float],
        x1_bounds: tuple[float, float],
        x2_bounds: tuple[float, float],
        filename_prefix: str = "field_and_streamlines",
        body: Body | None = None,
        trajectories: Sequence[Trajectory] | None = None,
    ) -> list[str]:
        """Для каждого t строит слева quiver, справа streamplot (общая область и масштаб)."""
        paths = []
        for t in times:
            x1, x2, v1, v2 = calculator.compute_field_on_grid(t, x1_bounds, x2_bounds, 20)
            fig, (ax_l, ax_r) = plt.subplots(1, 2, figsize=(12, 5))
            ax_l.quiver(x1, x2, v1, v2)
            ax_r.streamplot(x1, x2, v1, v2, color="tab:blue")
            ax_l.set_title(f"Поле скоростей, t = {t:g}")
            ax_r.set_title(f"Линии тока, t = {t:g}")
            for ax in (ax_l, ax_r):
                if body is not None and trajectories is not None:
                    loop = self._boundary_loop(body, trajectories, t)
                    ax.plot(loop[:, 0], loop[:, 1], color="tab:red", lw=2)
                ax.set_xlim(*x1_bounds)
                ax.set_ylim(*x2_bounds)
                ax.set_xlabel("x1")
                ax.set_ylabel("x2")
                ax.set_aspect("equal")
            paths.append(self._save(fig, f"{filename_prefix}_t{t:g}.png"))
        return paths

    def plot_trajectory_vs_streamline(
        self,
        trajectory: Trajectory,
        calculator: StreamlineCalculator,
        t_compare: float,
        x1_bounds: tuple[float, float],
        x2_bounds: tuple[float, float],
        filename: str = "trajectory_vs_streamline.png",
    ) -> str:
        """Сопоставляет траекторию точки с линией тока через её положение в момент t_compare."""
        pos = trajectory.position_at(t_compare)
        sx, sy = calculator.compute_streamline_through_point(
            t_compare, pos, x1_bounds, x2_bounds
        )
        fig, ax = plt.subplots(figsize=(9, 5))
        ax.plot(trajectory.x1, trajectory.x2, color="tab:red", lw=2, label="траектория")
        ax.plot(sx, sy, "--", color="tab:blue", label=f"линия тока, t = {t_compare:g}")
        ax.plot(*pos, "ko", label="положение точки")
        ax.set_xlabel("x1")
        ax.set_ylabel("x2")
        ax.set_title("Траектория и линия тока")
        ax.set_aspect("equal")
        ax.legend()
        return self._save(fig, filename)
