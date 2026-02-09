from pydantic import BaseModel


class ImporterOption(BaseModel):
    plugin_id: str
    display_name: str
