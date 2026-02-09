from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class StatementSessionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    file_name: str
    name: str | None
    created_at: datetime | None
