"""Контроллер: предоставляет данные и действия Python для QML."""

from PySide6.QtCore import QObject, Property, Signal, Slot

from src.services.analytics_service import AnalyticsService
from src.services.material_service import MaterialService
from src.services.movement_service import MovementService
from src.storage.json_storage import StorageError


class AppController(QObject):
    materialsChanged = Signal()
    movementsChanged = Signal()
    statisticsChanged = Signal()
    messageRaised = Signal(str)

    def __init__(
        self,
        material_service: MaterialService,
        movement_service: MovementService,
        analytics_service: AnalyticsService,
    ):
        super().__init__()
        self.material_service = material_service
        self.movement_service = movement_service
        self.analytics_service = analytics_service
        self._search_text = ""
        self._low_stock_only = False

    @Property("QVariantList", notify=materialsChanged)
    def materials(self):
        return self.material_service.list_materials(
            self._search_text, self._low_stock_only
        )

    @Property("QVariantList", notify=materialsChanged)
    def materialOptions(self):
        return self.material_service.list_materials()

    @Property("QVariantList", notify=movementsChanged)
    def movements(self):
        return self.movement_service.list_movements()

    @Property("QVariantMap", notify=statisticsChanged)
    def statistics(self):
        return self.analytics_service.get_statistics()

    @Slot(str)
    def set_search_text(self, value: str):
        self._search_text = value
        self.materialsChanged.emit()

    @Slot(bool)
    def set_low_stock_only(self, value: bool):
        self._low_stock_only = value
        self.materialsChanged.emit()

    def _refresh_after_change(self):
        self.materialsChanged.emit()
        self.movementsChanged.emit()
        self.statisticsChanged.emit()

    def _run_action(self, action, success_message: str):
        try:
            action()
        except (ValueError, StorageError, OSError) as error:
            self.messageRaised.emit(str(error))
            return
        self._refresh_after_change()
        self.messageRaised.emit(success_message)

    @Slot(str, str, str, float)
    def add_material(self, name, category, unit, min_quantity):
        self._run_action(
            lambda: self.material_service.add_material(name, category, unit, min_quantity),
            "Материал добавлен.",
        )

    @Slot(int, str, str, str, float)
    def update_material(self, material_id, name, category, unit, min_quantity):
        self._run_action(
            lambda: self.material_service.update_material(
                material_id, name, category, unit, min_quantity
            ),
            "Данные материала обновлены.",
        )

    @Slot(int)
    def delete_material(self, material_id):
        self._run_action(
            lambda: self.material_service.delete_material(material_id),
            "Материал удалён.",
        )

    @Slot(int, str, float, str)
    def add_movement(self, material_id, movement_type, quantity, comment):
        self._run_action(
            lambda: self.movement_service.add_movement(
                material_id, movement_type, quantity, comment
            ),
            "Операция сохранена.",
        )
