from dataclasses import dataclass

@dataclass
class Material:
    id: int
    name: str
    category: str
    unit: str
    min_quantity: float