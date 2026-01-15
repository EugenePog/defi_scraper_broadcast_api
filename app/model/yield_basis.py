from pydantic import BaseModel
from typing import Optional

# Request model
class AvailableSpaceRequest(BaseModel):
    token: str # Encrypted

# Response model
class AvailableSpaceResponse(BaseModel):
    status: str
    token: Optional[str] = None
    available_space: Optional[float] = None
    timestamp: Optional[str] = None