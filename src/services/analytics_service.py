"""Расчёт сводных показателей склада."""

from src.storage.json_storage import JsonStorage
from src.services.stock_utils import calculate_balance


class AnalyticsService:
    def __init__(self, storage: JsonStorage):
        self.storage = storage

    def get_statistics(self) -> dict:
        materials = self.storage.data["materials"]
        movements = self.storage.data["stock_movements"]

        low_stock = sum(
            1
            for material in materials
            if calculate_balance(movements, material["id"])
            <= float(material["min_quantity"])
        )

        incoming_count = sum(
            1 for movement in movements
            if movement["movement_type"] == "Поступление"
        )
        outgoing_count = sum(
            1 for movement in movements
            if movement["movement_type"] == "Расход"
        )

        return {
            "total_materials": len(materials),
            "low_stock": low_stock,
            "total_movements": len(movements),
            "incoming_count": incoming_count,
            "outgoing_count": outgoing_count,
        }
