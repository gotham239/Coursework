"""Визуализация траекторий, деформации тела, поля скоростей и линий тока."""

from __future__ import annotations

from collections.abc import Sequence

from models.body import Body
from models.trajectory import Trajectory
from operations.streamlines import StreamlineCalculator


class Visualizer:
    """Строит и сохраняет графики результатов моделирования в каталог figures/."""

    def __init__(self, output_dir: str = "figures") -> None:
        """Инициализирует визуализатор и задаёт каталог для сохранения графиков."""
        pass

    def plot_trajectories_and_deformation(
        self,
        initial_body: Body,
        trajectories: Sequence[Trajectory],
        x1_bounds: tuple[float, float] | None = None,
        x2_bounds: tuple[float, float] | None = None,
        filename: str = "trajectories_and_deformation.png",
    ) -> None:
        """Строит траектории точек, начальную и деформированную формы тела."""
        pass

    def plot_velocity_and_streamlines(
        self,
        calculator: StreamlineCalculator,
        times: Sequence[float],
        x1_bounds: tuple[float, float],
        x2_bounds: tuple[float, float],
        filename_prefix: str = "field_and_streamlines",
    ) -> None:
        """Строит парные графики поля скоростей и линий тока в общей области и масштабе."""
        pass

    def plot_trajectory_vs_streamline(
        self,
        trajectory: Trajectory,
        calculator: StreamlineCalculator,
        t_compare: float,
        x1_bounds: tuple[float, float],
        x2_bounds: tuple[float, float],
        filename: str = "trajectory_vs_streamline.png",
    ) -> None:
        """Сопоставляет траекторию выбранной материальной точки с линией тока в момент t_compare."""
        pass
