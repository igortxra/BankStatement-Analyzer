"""
Plugin registry: provide import plugins.

The user selects which importer to use when uploading the file.
Plugins are listed by id and display_name for the UI; the backend uses the chosen plugin_id.
"""
from typing import List

from app.core.ports.importer_plugin import ImporterPlugin

from app.infrastructure.plugins.nubank_csv_importer import NubankCSVImporter

PLUGINS: List[ImporterPlugin] = [
    NubankCSVImporter(),
]


def get_plugins() -> List[ImporterPlugin]:
    """Return all registered importer plugins (for listing in the UI)."""
    return list(PLUGINS)


def get_plugin_by_id(plugin_id: str) -> ImporterPlugin | None:
    """Return the plugin with the given id, or None. Used when the user has selected an importer."""
    for plugin in PLUGINS:
        if plugin.plugin_id == plugin_id:
            return plugin
    return None
