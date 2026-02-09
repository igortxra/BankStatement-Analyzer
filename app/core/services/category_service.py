"""
Category use cases: list, get, create, delete.
"""
from uuid import UUID

from app.core.domain.category import Category
from app.core.ports.category_repository import CategoryRepository


class CategoryService:
    def __init__(self, category_repository: CategoryRepository):
        self._repo = category_repository

    def list_all(self) -> list[Category]:
        return self._repo.find_all()

    def get_by_id(self, category_id: UUID) -> Category | None:
        return self._repo.find_by_id(category_id)

    def create(self, name: str, color: str | None = None) -> Category:
        name = name.strip()
        if not name:
            raise ValueError("Category name cannot be empty")
        existing = self._repo.find_by_name(name)
        if existing:
            raise ValueError(f"Category already exists: {name}")
        category = Category(name=name, color=color)
        return self._repo.save(category)

    def delete(self, category_id: UUID) -> bool:
        return self._repo.delete(category_id)
