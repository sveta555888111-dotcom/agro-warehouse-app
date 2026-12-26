"""Автоматические тесты бизнес-логики и JSON-хранилища без запуска QML."""

import json
import tempfile
import unittest
from pathlib import Path

from src.services.analytics_service import AnalyticsService
from src.services.material_service import MaterialService
from src.services.movement_service import MovementService
from src.storage.json_storage import JsonStorage, StorageError


class WarehouseServiceTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.json_path = Path(self.temp_dir.name) / "test_warehouse.json"
        self.storage = JsonStorage(self.json_path)
        self.storage.data["materials"] = []
        self.storage.data["stock_movements"] = []
        self.storage.save()
        self.materials = MaterialService(self.storage)
        self.movements = MovementService(self.storage)
        self.analytics = AnalyticsService(self.storage)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_material_and_movement_balance(self):
        material_id = self.materials.add_material("Тестовое зерно", "Семена", "кг", 10)
        self.movements.add_movement(material_id, "Поступление", 100, "Поставка")
        self.movements.add_movement(material_id, "Расход", 25, "Выдача")
        self.assertEqual(self.movements.get_balance(material_id), 75)

    def test_cannot_spend_more_than_balance(self):
        material_id = self.materials.add_material("Топливо", "Топливо", "л", 0)
        self.movements.add_movement(material_id, "Поступление", 10)
        with self.assertRaises(ValueError):
            self.movements.add_movement(material_id, "Расход", 11)

    def test_material_with_history_cannot_be_deleted(self):
        material_id = self.materials.add_material("Масло", "Топливо", "л", 0)
        self.movements.add_movement(material_id, "Поступление", 5)
        with self.assertRaises(ValueError):
            self.materials.delete_material(material_id)

    def test_first_run_seeds_ten_materials_and_persists_data(self):
        other_path = Path(self.temp_dir.name) / "first_run.json"
        first_storage = JsonStorage(other_path)
        self.assertEqual(len(first_storage.data["materials"]), 10)
        first_id = first_storage.data["materials"][0]["id"]
        first_balance = MovementService(first_storage).get_balance(first_id)
        self.assertGreater(first_balance, 0)

        # Создаём новый объект хранилища: данные должны прочитаться с диска.
        second_storage = JsonStorage(other_path)
        self.assertEqual(len(second_storage.data["materials"]), 10)
        self.assertEqual(MovementService(second_storage).get_balance(first_id), first_balance)

    def test_low_stock_filter_and_statistics(self):
        material_id = self.materials.add_material("Удобрение", "Удобрения", "кг", 20)
        self.movements.add_movement(material_id, "Поступление", 5)
        low_items = self.materials.list_materials(low_only=True)
        self.assertEqual(len(low_items), 1)
        stats = self.analytics.get_statistics()
        self.assertEqual(stats["total_materials"], 1)
        self.assertEqual(stats["low_stock"], 1)

    def test_json_file_contains_both_related_collections(self):
        material_id = self.materials.add_material("Семена", "Семена", "кг", 2)
        self.movements.add_movement(material_id, "Поступление", 20)
        stored = json.loads(self.json_path.read_text(encoding="utf-8"))
        self.assertIn("materials", stored)
        self.assertIn("stock_movements", stored)
        self.assertEqual(stored["stock_movements"][0]["material_id"], material_id)

    def test_corrupted_json_is_reported(self):
        bad_path = Path(self.temp_dir.name) / "broken.json"
        bad_path.write_text('{ "materials": [', encoding="utf-8")
        with self.assertRaises(StorageError):
            JsonStorage(bad_path)


if __name__ == "__main__":
    unittest.main()
