from pydantic import BaseModel
from typing import Any, Dict

class DomainRequest(BaseModel):
    domain: str

class MagicRequest(BaseModel):
    email: str
