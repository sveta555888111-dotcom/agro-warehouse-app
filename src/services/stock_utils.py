"""Вспомогательные функции для расчёта складских остатков."""


def calculate_balance(movements: list[dict], material_id: int) -> float:
    balance = 0.0
    for movement in movements:
        if movement["material_id"] != material_id:
            continue
        if movement["movement_type"] == "Поступление":
            balance += float(movement["quantity"])
        elif movement["movement_type"] == "Расход":
            balance -= float(movement["quantity"])
    return balance
