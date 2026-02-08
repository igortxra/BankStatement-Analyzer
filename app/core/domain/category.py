"""
Category domain entity.

Represents a transaction category for organizing expenses and income.
"""
from dataclasses import dataclass
from typing import Optional
from uuid import UUID, uuid4


@dataclass
class Category:
    """
    A transaction category.

    Attributes:
        id: Unique identifier for the category
        name: Category name (e.g., "Alimentação", "Transporte")
        color: Optional color code for UI display (hex format, e.g., "#FF5733")
    """

    name: str
    id: Optional[UUID] = None
    color: Optional[str] = None

    def __post_init__(self):
        """Validate category after initialization."""
        if self.id is None:
            self.id = uuid4()

        if not self.name or not self.name.strip():
            raise ValueError("Category name cannot be empty")

        # Validate color format if provided
        if self.color and not self.color.startswith("#"):
            raise ValueError(f"Color must be in hex format (e.g., '#FF5733'), got '{self.color}'")
