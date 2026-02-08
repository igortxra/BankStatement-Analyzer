"""
Port: Category repository interface.

The application and services depend on this abstraction;
infrastructure provides the implementation.
"""
from abc import ABC, abstractmethod
from uuid import UUID

from app.core.domain.category import Category


class CategoryRepository(ABC):
    """Abstract repository for persisting and retrieving categories."""

    @abstractmethod
    def save(self, category: Category) -> Category:
        """Persist a category. Returns the category with id set."""
        ...

    @abstractmethod
    def find_by_id(self, category_id: UUID) -> Category | None:
        """Return the category with the given id, or None if not found."""
        ...

    @abstractmethod
    def find_all(self) -> list[Category]:
        """Return all categories."""
        ...

    @abstractmethod
    def find_by_name(self, name: str) -> Category | None:
        """Return the category with the given name, or None if not found."""
        ...

    @abstractmethod
    def delete(self, category_id: UUID) -> bool:
        """Remove the category. Returns True if it existed and was removed."""
        ...
