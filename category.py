from __future__ import annotations
from typing import Optional, List

class Category:
    _registry: List[Category] = []

    def __init__(self, id: int, name: str, parent_id: Optional[int] = None, color: str = "white"):
        self.id = id
        self.name = name
        self.parent_id = parent_id
        self.color = color
        Category._registry.append(self)

    def get_subcategories(self) -> List[Category]:
        return [cat for cat in Category._registry if cat.parent_id == self.id]

    @classmethod
    def clear_registry(cls):
        cls._registry.clear()
