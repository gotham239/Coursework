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

AXIS_X1 = "$x_1$"
AXIS_X2 = "$x_2$"


class Visualizer:
    """Строит и сохраняет графики результатов моделирования в каталог figures/."""

    def __init__(self, output_dir: str = "figures") -> None:
        """Инициализирует визуализатор и задаёт каталог для сохранения графиков."""
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def _save(self, fig: plt.Figure, filename: str) -> str:
        """Сохраняет рисунок в каталог вывода и закрывает его."""
        path = os.path.join(self.output_dir, filename)
        fig.savefig(path, dpi=150, bbox_inches="tight", facecolor="white")
        plt.close(fig)
        return path

    @staticmethod
    def _style_axes(ax: plt.Axes, x1_bounds, x2_bounds) -> None:
        """Единое оформление осей: пределы, равный масштаб, сетка и подписи."""
        ax.set_xlim(*x1_bounds)
        ax.set_ylim(*x2_bounds)
        ax.set_aspect("equal", adjustable="box")
        ax.grid(True, linestyle=":", linewidth=0.7, alpha=0.7)
        ax.set_xlabel(AXIS_X1)
        ax.set_ylabel(AXIS_X2)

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
        corner_ids = {p.id for p in initial_body.boundary_points if p.label and
                      p.label in ("bottom_left", "bottom_right", "top_right", "top_left")}
        fig, ax = plt.subplots(figsize=(10, 5.5), constrained_layout=True)
        for tr in trajectories:
            if tr.point.id not in corner_ids:
                ax.plot(tr.x1, tr.x2, color="0.65", lw=0.5, zorder=1)
        for tr in trajectories:
            if tr.point.id in corner_ids:
                ax.plot(tr.x1, tr.x2, color="tab:green", lw=1.8, zorder=2)
        ax.plot([], [], color="0.65", lw=1.2, label="траектории точек")
        ax.plot([], [], color="tab:green", lw=1.8, label="траектории вершин")
        for t, color, ls in ((t0, "tab:blue", "-"), (0.6, "tab:orange", "--"), (t1, "tab:red", "-")):
            loop = self._boundary_loop(initial_body, trajectories, t)
            ax.plot(loop[:, 0], loop[:, 1], color=color, ls=ls, lw=2.2, zorder=3,
                    label=f"форма тела, $t = {t:g}$")
        ax.set_title("Траектории материальных точек и деформация тела")
        self._style_axes(ax, x1_bounds or ax.get_xlim(), x2_bounds or ax.get_ylim())
        ax.legend(loc="center left", bbox_to_anchor=(1.02, 0.5), frameon=True)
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
            x1, x2, v1, v2 = calculator.compute_field_on_grid(t, x1_bounds, x2_bounds, 18)
            fig, (ax_l, ax_r) = plt.subplots(
                1, 2, figsize=(13, 4.8), sharex=True, sharey=True, constrained_layout=True
            )
            speed = np.hypot(v1, v2)
            ax_l.quiver(x1, x2, v1, v2, speed, cmap="viridis", pivot="mid")
            strm = ax_r.streamplot(x1, x2, v1, v2, color=speed, cmap="viridis",
                                   density=1.3, linewidth=1.1, arrowsize=1.1)
            fig.colorbar(strm.lines, ax=[ax_l, ax_r], shrink=0.85, pad=0.02,
                         label="модуль скорости $|v|$")
            ax_l.set_title(f"Поле скоростей, $t = {t:g}$")
            ax_r.set_title(f"Линии тока, $t = {t:g}$")
            for ax in (ax_l, ax_r):
                if body is not None and trajectories is not None:
                    loop = self._boundary_loop(body, trajectories, t)
                    ax.plot(loop[:, 0], loop[:, 1], color="tab:red", lw=2.2,
                            label="форма тела")
                self._style_axes(ax, x1_bounds, x2_bounds)
            ax_r.set_ylabel("")
            ax_l.legend(loc="upper left", fontsize=9, framealpha=0.9)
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
        fig, ax = plt.subplots(figsize=(9, 5.5), constrained_layout=True)
        ax.plot(sx, sy, "--", color="tab:blue", lw=1.8,
                label=f"линия тока при $t = {t_compare:g}$")
        ax.plot(trajectory.x1, trajectory.x2, color="tab:red", lw=2.4,
                label=f"траектория, $t \\in [{trajectory.times[0]:g};\\,{trajectory.times[-1]:g}]$")
        ax.plot(*trajectory.start_position(), "s", color="tab:green", ms=7,
                label="начало ($t = 0$)")
        ax.plot(*pos, "o", color="black", ms=7, label=f"точка при $t = {t_compare:g}$")
        ax.set_title("Траектория угловой точки и линия тока через неё")
        self._style_axes(ax, x1_bounds, x2_bounds)
        ax.legend(loc="lower right", frameon=True)
        return self._save(fig, filename)
