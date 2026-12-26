"""CRUD-операции, поиск и фильтрация материалов."""

import math

from src.storage.json_storage import JsonStorage
from src.services.stock_utils import calculate_balance


class MaterialService:
    def __init__(self, storage: JsonStorage):
        self.storage = storage

    @staticmethod
    def _validate(
        name: str, category: str, unit: str, min_quantity: float
    ) -> tuple[str, str, str, float]:
        name = str(name).strip()
        category = str(category).strip()
        unit = str(unit).strip()
        if not name:
            raise ValueError("Введите название материала.")
        if not category:
            raise ValueError("Выберите категорию материала.")
        if not unit:
            raise ValueError("Укажите единицу измерения.")
        try:
            min_quantity = float(min_quantity)
        except (TypeError, ValueError):
            raise ValueError("Минимальный остаток должен быть числом.") from None
        if not math.isfinite(min_quantity) or min_quantity < 0:
            raise ValueError("Минимальный остаток должен быть конечным неотрицательным числом.")
        return name, category, unit, min_quantity

    def list_materials(self, search: str = "", low_only: bool = False) -> list[dict]:
        search_text = search.strip().casefold()
        result = []

        for material in self.storage.data["materials"]:
            if search_text and search_text not in material["name"].casefold() \
                    and search_text not in material["category"].casefold():
                continue

            item = dict(material)
            item["balance"] = calculate_balance(
                self.storage.data["stock_movements"], material["id"]
            )

            if low_only and item["balance"] > float(item["min_quantity"]):
                continue

            result.append(item)

        return sorted(result, key=lambda item: item["name"].casefold())

    def add_material(self, name: str, category: str, unit: str, min_quantity: float) -> int:
        values = self._validate(name, category, unit, min_quantity)
        if any(
            material["name"].casefold() == values[0].casefold()
            for material in self.storage.data["materials"]
        ):
            raise ValueError("Материал с таким названием уже существует.")

        material_id = self.storage.next_id("materials")
        self.storage.data["materials"].append({
            "id": material_id,
            "name": values[0],
            "category": values[1],
            "unit": values[2],
            "min_quantity": values[3],
        })
        self.storage.save()
        return material_id

    def update_material(
        self, material_id: int, name: str, category: str, unit: str, min_quantity: float
    ) -> None:
        values = self._validate(name, category, unit, min_quantity)
        material = next(
            (item for item in self.storage.data["materials"] if item["id"] == material_id),
            None,
        )
        if material is None:
            raise ValueError("Материал не найден.")

        duplicate = any(
            item["id"] != material_id and item["name"].casefold() == values[0].casefold()
            for item in self.storage.data["materials"]
        )
        if duplicate:
            raise ValueError("Другой материал уже имеет такое название.")

        material.update({
            "name": values[0],
            "category": values[1],
            "unit": values[2],
            "min_quantity": values[3],
        })
        self.storage.save()

    def delete_material(self, material_id: int) -> None:
        material = next(
            (item for item in self.storage.data["materials"] if item["id"] == material_id),
            None,
        )
        if material is None:
            raise ValueError("Материал не найден.")

        has_history = any(
            movement["material_id"] == material_id
            for movement in self.storage.data["stock_movements"]
        )
        if has_history:
            raise ValueError("Нельзя удалить материал: у него есть история операций.")

        self.storage.data["materials"].remove(material)
        self.storage.save()
