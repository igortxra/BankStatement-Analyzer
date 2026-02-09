"""List available importers (user selects one when uploading)."""
from fastapi import APIRouter

from app.api.schemas.importer import ImporterOption
from app.infrastructure.plugins import get_plugins

router = APIRouter()


@router.get("", response_model=list[ImporterOption])
def list_importers():
    """Return available importers (plugin_id and display_name for the UI)."""
    return [ImporterOption(plugin_id=p.plugin_id, display_name=p.display_name) for p in get_plugins()]
