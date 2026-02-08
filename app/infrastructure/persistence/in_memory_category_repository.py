"""
In-memory implementation of CategoryRepository.

Seeded with default categories. Data is lost when the process ends.
"""
from uuid import UUID

from app.core.domain.category import Category
from app.core.ports.category_repository import CategoryRepository

# Default categories as in docs: Alimentação, Moradia, Transporte, Saúde, Lazer
DEFAULT_CATEGORIES = [
    ("Alimentação", "#4CAF50"),
    ("Moradia", "#2196F3"),
    ("Transporte", "#FF9800"),
    ("Saúde", "#F44336"),
    ("Lazer", "#9C27B0"),
]


def _seed_defaults() -> dict[UUID, Category]:
    """Build initial dict of default categories."""
    store: dict[UUID, Category] = {}
    for name, color in DEFAULT_CATEGORIES:
        cat = Category(name=name, color=color)
        if cat.id:
            store[cat.id] = cat
    return store


class InMemoryCategoryRepository(CategoryRepository):
    """Store categories in a dict keyed by category id."""

    def __init__(self) -> None:
        self._store: dict[UUID, Category] = _seed_defaults()

    def save(self, category: Category) -> Category:
        if category.id is None:
            raise ValueError("Category must have an id to save")
        self._store[category.id] = category
        return category

    def find_by_id(self, category_id: UUID) -> Category | None:
        return self._store.get(category_id)

    def find_all(self) -> list[Category]:
        return list(self._store.values())

    def find_by_name(self, name: str) -> Category | None:
        normalized = name.strip().lower()
        for cat in self._store.values():
            if cat.name.strip().lower() == normalized:
                return cat
        return None

    def delete(self, category_id: UUID) -> bool:
        if category_id in self._store:
            del self._store[category_id]
            return True
        return False
