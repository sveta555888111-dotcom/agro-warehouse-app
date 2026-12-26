"""Регистрация поступления/расхода и получение истории операций."""

from datetime import date
import math

from src.storage.json_storage import JsonStorage
from src.services.stock_utils import calculate_balance


class MovementService:
    INCOMING = "Поступление"
    OUTGOING = "Расход"

    def __init__(self, storage: JsonStorage):
        self.storage = storage

    def get_balance(self, material_id: int) -> float:
        return calculate_balance(self.storage.data["stock_movements"], material_id)

    def add_movement(
        self, material_id: int, movement_type: str, quantity: float, comment: str = ""
    ) -> int:
        if movement_type not in (self.INCOMING, self.OUTGOING):
            raise ValueError("Выберите тип операции: поступление или расход.")
        try:
            quantity = float(quantity)
        except (TypeError, ValueError):
            raise ValueError("Количество должно быть числом.") from None
        if not math.isfinite(quantity) or quantity <= 0:
            raise ValueError("Количество должно быть конечным числом больше нуля.")

        material_exists = any(
            item["id"] == material_id for item in self.storage.data["materials"]
        )
        if not material_exists:
            raise ValueError("Выбранный материал не найден.")

        if movement_type == self.OUTGOING:
            balance = self.get_balance(material_id)
            if quantity > balance:
                raise ValueError(
                    f"Недостаточно материала на складе. Доступно: {balance:g}."
                )

        movement_id = self.storage.next_id("stock_movements")
        self.storage.data["stock_movements"].append({
            "id": movement_id,
            "material_id": material_id,
            "movement_type": movement_type,
            "quantity": quantity,
            "movement_date": date.today().isoformat(),
            "comment": comment.strip(),
        })
        self.storage.save()
        return movement_id

    def list_movements(self, limit: int = 300) -> list[dict]:
        materials = {
            material["id"]: material
            for material in self.storage.data["materials"]
        }
        result = []

        for movement in self.storage.data["stock_movements"]:
            material = materials.get(movement["material_id"])
            if material is None:
                continue
            item = dict(movement)
            item["material_name"] = material["name"]
            item["unit"] = material["unit"]
            result.append(item)

        result.sort(key=lambda item: (item["movement_date"], item["id"]), reverse=True)
        return result[:limit]
