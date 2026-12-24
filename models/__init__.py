"""Пакет моделей предметной области: материальная точка, траектория и плоские тела."""

from models.body import Body
from models.point import MaterialPoint
from models.rectangle import Rectangle
from models.trajectory import Trajectory

__all__ = [
    "MaterialPoint",
    "Trajectory",
    "Body",
    "Rectangle",
]
