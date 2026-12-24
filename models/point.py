"""Модель материальной точки плоского деформируемого тела."""

from __future__ import annotations


class MaterialPoint:
    """Материальная точка плоского тела с начальными и текущими координатами."""

    def __init__(self, x1: float, x2: float, label: str | None = None) -> None:
        """Инициализирует материальную точку начальными координатами (x1, x2)."""
        pass

    @property
    def coordinates(self) -> tuple[float, float]:
        """Возвращает текущие координаты материальной точки (x1, x2)."""
        pass

    def move_to(self, x1: float, x2: float) -> None:
        """Обновляет текущие координаты материальной точки."""
        pass

    def reset(self) -> None:
        """Возвращает материальную точку в начальное положение при t = 0."""
        pass
