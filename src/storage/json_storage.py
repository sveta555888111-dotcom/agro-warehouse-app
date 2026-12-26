"""Загрузка и сохранение данных склада в одном JSON-файле."""

import json
from datetime import date
from pathlib import Path
from typing import Any


class StorageError(Exception):
    """Ошибка чтения или записи файла JSON."""


class JsonStorage:
    def __init__(self, json_path: str | Path | None = None):
        if json_path is None:
            project_root = Path(__file__).resolve().parents[2]
            data_dir = project_root / "data"
            data_dir.mkdir(parents=True, exist_ok=True)
            json_path = data_dir / "warehouse.json"
        else:
            json_path = Path(json_path)
            json_path.parent.mkdir(parents=True, exist_ok=True)

        self.path = Path(json_path)

        if self.path.exists():
            self.data = self._load()
        else:
            self.data = self._create_demo_data()
            self.save()

    def _load(self) -> dict[str, Any]:
        """Читает JSON и проверяет минимальную структуру файла."""
        try:
            with self.path.open("r", encoding="utf-8") as file:
                data = json.load(file)
        except json.JSONDecodeError as error:
            raise StorageError(
                f"Файл данных повреждён: {self.path}. "
                "Исправьте JSON или восстановите резервную копию. "
                f"Подробности: строка {error.lineno}, столбец {error.colno}."
            ) from error
        except OSError as error:
            raise StorageError(f"Не удалось прочитать файл {self.path}: {error}") from error

        if not isinstance(data, dict):
            raise StorageError("Некорректный формат JSON: корневой элемент должен быть объектом.")

        if not isinstance(data.get("materials"), list):
            raise StorageError("В JSON отсутствует список 'materials' или он имеет неверный тип.")

        if not isinstance(data.get("stock_movements"), list):
            raise StorageError(
                "В JSON отсутствует список 'stock_movements' или он имеет неверный тип."
            )

        material_ids = set()
        for material in data["materials"]:
            if not isinstance(material, dict):
                raise StorageError("Каждый элемент 'materials' должен быть JSON-объектом.")
            required = {"id", "name", "category", "unit", "min_quantity"}
            if not required.issubset(material):
                raise StorageError("В записи материала отсутствуют обязательные поля.")
            if material["id"] in material_ids:
                raise StorageError("В JSON обнаружены повторяющиеся ID материалов.")
            material_ids.add(material["id"])

        for movement in data["stock_movements"]:
            if not isinstance(movement, dict):
                raise StorageError("Каждый элемент 'stock_movements' должен быть JSON-объектом.")
            required = {
                "id", "material_id", "movement_type", "quantity", "movement_date", "comment"
            }
            if not required.issubset(movement):
                raise StorageError("В записи движения отсутствуют обязательные поля.")
            if movement["material_id"] not in material_ids:
                raise StorageError("Операция ссылается на отсутствующий материал.")
            if movement["movement_type"] not in ("Поступление", "Расход"):
                raise StorageError("В JSON указан неизвестный тип движения товара.")
            try:
                quantity = float(movement["quantity"])
            except (TypeError, ValueError):
                raise StorageError("Количество в операции должно быть числом.") from None
            if quantity <= 0:
                raise StorageError("Количество в операции должно быть больше нуля.")

        return data

    @staticmethod
    def _create_demo_data() -> dict[str, Any]:
        """Создаёт 10 демонстрационных материалов и начальные операции."""
        demo = [
            ("Семена пшеницы", "Семена", "кг", 100, 500),
            ("Семена ячменя", "Семена", "кг", 80, 350),
            ("Аммиачная селитра", "Удобрения", "кг", 150, 120),
            ("Карбамид", "Удобрения", "кг", 100, 180),
            ("Дизельное топливо", "Топливо", "л", 200, 150),
            ("Моторное масло", "Топливо", "л", 20, 80),
            ("Средство защиты растений", "Химия", "л", 15, 8),
            ("Масляный фильтр", "Запчасти", "шт.", 5, 12),
            ("Приводной ремень", "Запчасти", "шт.", 3, 1),
            ("Комбикорм", "Корма", "кг", 100, 400),
        ]

        materials = []
        movements = []
        for material_id, (name, category, unit, minimum, initial_balance) in enumerate(demo, 1):
            materials.append({
                "id": material_id,
                "name": name,
                "category": category,
                "unit": unit,
                "min_quantity": minimum,
            })
            movements.append({
                "id": material_id,
                "material_id": material_id,
                "movement_type": "Поступление",
                "quantity": initial_balance,
                "movement_date": date.today().isoformat(),
                "comment": "Начальный остаток",
            })

        movements.extend([
            {
                "id": 11,
                "material_id": 1,
                "movement_type": "Расход",
                "quantity": 45,
                "movement_date": date.today().isoformat(),
                "comment": "Выдача в производство",
            },
            {
                "id": 12,
                "material_id": 5,
                "movement_type": "Расход",
                "quantity": 25,
                "movement_date": date.today().isoformat(),
                "comment": "Заправка техники",
            },
        ])

        return {"materials": materials, "stock_movements": movements}

    def save(self) -> None:
        """Безопасно записывает весь набор данных через временный файл."""
        temporary_path = self.path.with_suffix(self.path.suffix + ".tmp")
        try:
            with temporary_path.open("w", encoding="utf-8") as file:
                json.dump(self.data, file, ensure_ascii=False, indent=4)
                file.write("\n")
            temporary_path.replace(self.path)
        except OSError as error:
            try:
                temporary_path.unlink(missing_ok=True)
            except OSError:
                pass
            raise StorageError(f"Не удалось сохранить данные в {self.path}: {error}") from error

    def next_id(self, collection_name: str) -> int:
        """Возвращает следующий ID для списка materials или stock_movements."""
        collection = self.data.get(collection_name)
        if not isinstance(collection, list):
            raise StorageError(f"Неизвестный список данных: {collection_name}.")
        return max((int(item.get("id", 0)) for item in collection), default=0) + 1
