"""Category list and create."""
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException

from app.api.dependencies import get_category_service
from app.api.schemas.category import CategoryCreate, CategoryResponse
from app.core.services import CategoryService

router = APIRouter()


@router.get("", response_model=list[CategoryResponse])
def list_categories(service: CategoryService = Depends(get_category_service)):
    """List all categories (including defaults)."""
    return [CategoryResponse.model_validate(c) for c in service.list_all()]


@router.get("/{category_id}", response_model=CategoryResponse)
def get_category(
    category_id: UUID,
    service: CategoryService = Depends(get_category_service),
):
    c = service.get_by_id(category_id)
    if not c:
        raise HTTPException(status_code=404, detail="Category not found")
    return CategoryResponse.model_validate(c)


@router.post("", response_model=CategoryResponse)
def create_category(
    body: CategoryCreate,
    service: CategoryService = Depends(get_category_service),
):
    try:
        category = service.create(body.name, body.color)
        return CategoryResponse.model_validate(category)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{category_id}", status_code=204)
def delete_category(
    category_id: UUID,
    service: CategoryService = Depends(get_category_service),
):
    if not service.delete(category_id):
        raise HTTPException(status_code=404, detail="Category not found")
