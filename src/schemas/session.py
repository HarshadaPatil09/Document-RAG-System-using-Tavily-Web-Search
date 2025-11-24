from pydantic import BaseModel, UUID4


class Session(BaseModel):
    id: UUID4
    name: str
