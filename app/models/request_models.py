from pydantic import (
    BaseModel,
    EmailStr,
    Field,
    field_validator
)

import re


class RegisterRequest(BaseModel):

    username: str = Field(
        ...,
        min_length=3,
        max_length=30,
        pattern=r"^[A-Za-z0-9_]+$",
        description=(
            "Username must contain only letters, numbers and underscores "
            "(3-30 characters)."
        ),
        examples=["tony_stark"]
    )

    email: EmailStr = Field(
        ...,
        description="Enter a valid email address.",
        examples=["tony@example.com"]
    )

    password: str = Field(
        ...,
        min_length=8,
        max_length=16,
        description=(
            "Password must contain:\n"
            "• 8-16 characters\n"
            "• At least one uppercase letter\n"
            "• At least one lowercase letter\n"
            "• At least one number\n"
            "• At least one special character"
        ),
        examples=["Stark@123"]
    )

    @field_validator("password")
    @classmethod
    def validate_password(cls, value: str):

        if not re.search(r"[A-Z]", value):
            raise ValueError(
                "Password must contain at least one uppercase letter."
            )

        if not re.search(r"[a-z]", value):
            raise ValueError(
                "Password must contain at least one lowercase letter."
            )

        if not re.search(r"\d", value):
            raise ValueError(
                "Password must contain at least one number."
            )

        if not re.search(r"[@$!%*?&^#()_\-+=]", value):
            raise ValueError(
                "Password must contain at least one special character."
            )

        return value


class LoginRequest(BaseModel):

    email: EmailStr = Field(
        ...,
        description="Registered email address.",
        examples=["tony@example.com"]
    )

    password: str = Field(
        ...,
        description="Account password.",
        examples=["Stark@123"]
    )


class ChatRequest(BaseModel):
    
    query: str = Field(
        ...,
        min_length=1,
        max_length=1000,
        description="Enter your question.",
        examples=["How can I help you today?"]
    )