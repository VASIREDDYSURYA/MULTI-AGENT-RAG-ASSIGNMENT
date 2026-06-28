from pydantic import BaseModel

from typing import Any


class ChatResponse(BaseModel):
    intent: str
    response: Any


class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    id: int
    username: str
    email: str


class MessageResponse(BaseModel):
    message: str