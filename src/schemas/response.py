from pydantic import BaseModel
from typing import Any,  Optional

class Response(BaseModel):
    status_code: int
    data: Optional[Any] = None
    error: Optional[str] = None
    message: Optional[str] = None
