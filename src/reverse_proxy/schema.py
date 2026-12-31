import uuid
from pydantic import BaseModel, Field, UUID4
from enum import Enum, auto

class VERB(Enum):
    GET = auto()
    POST = auto()
    PUT = auto()
    PATCH = auto()
    DELETE = auto()

class Endpoint_Node(BaseModel):
    id: UUID4 = Field(default_factory=uuid.uuid4)
    verb: VERB = Field(default=VERB.GET)
    endpoint: str = Field(description="Endpoint",examples=["/api/user","/api/endpoints"])
    upstream_url:str = Field(description="upstream url")
    isActive:bool = Field(default=True)
    
class User_Node(BaseModel):
    id: UUID4 = Field(default_factory=uuid.uuid4)
    name:str = Field(description="name of the user")
    endpoints: list[Endpoint_Node] = []
    
