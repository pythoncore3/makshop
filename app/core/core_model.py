
from sqlmodel import  Field
from datetime import datetime,timezone

class CoreModel:
    id: int | None = Field(default=None, primary_key=True)
    created_at:datetime | None = Field(default=datetime.now(timezone.utc))
    updated_at:datetime | None = Field(default=datetime.now(timezone.utc))