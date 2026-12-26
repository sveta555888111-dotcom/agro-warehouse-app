"""Точка входа приложения «Складские запасы АПК»."""

import sys
from pathlib import Path

from PySide6.QtCore import QUrl
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine

from src.controllers.app_controller import AppController
from src.services.analytics_service import AnalyticsService
from src.services.material_service import MaterialService
from src.services.movement_service import MovementService
from src.storage.json_storage import JsonStorage


def main() -> int:
    app = QGuiApplication(sys.argv)
    app.setApplicationName("Складские запасы АПК")

    try:
        storage = JsonStorage()
        material_service = MaterialService(storage)
        movement_service = MovementService(storage)
        analytics_service = AnalyticsService(storage)
        controller = AppController(
            material_service=material_service,
            movement_service=movement_service,
            analytics_service=analytics_service,
        )
    except Exception as error:
        print(f"Не удалось подготовить приложение: {error}", file=sys.stderr)
        return 1

    engine = QQmlApplicationEngine()
    engine.rootContext().setContextProperty("controller", controller)

    qml_path = Path(__file__).resolve().parent / "qml" / "Main.qml"
    engine.load(QUrl.fromLocalFile(str(qml_path)))

    if not engine.rootObjects():
        print("Не удалось загрузить qml/Main.qml", file=sys.stderr)
        return 1

    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
