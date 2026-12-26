"""Модель операции поступления или расхода материала."""

from dataclasses import dataclass


@dataclass
class StockMovement:
    id: int
    material_id: int
    movement_type: str
    quantity: float
    movement_date: str
    comment: str = ""
