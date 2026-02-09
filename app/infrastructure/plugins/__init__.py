# Import plugins (Nubank, Inter, generic CSV, etc.)
# User selects the importer when uploading; backend uses get_plugin_by_id(plugin_id).
from app.infrastructure.plugins.plugin_registry import get_plugin_by_id, get_plugins

__all__ = ["get_plugins", "get_plugin_by_id"]
