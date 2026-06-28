from fastapi import APIRouter, HTTPException, status

from app.auth.auth_service import (
    create_user,
    authenticate_user
)
from app.auth.jwt_handler import create_access_token

from app.models.request_models import (
    RegisterRequest,
    LoginRequest
)

from app.models.response_models import (
    AuthResponse,
    MessageResponse
)


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/register",
    response_model=MessageResponse,
    status_code=status.HTTP_201_CREATED
)
async def register(
    request: RegisterRequest
):
    success = create_user(
        username=request.username,
        email=request.email,
        password=request.password
    )

    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username or email already exists"
        )

    return MessageResponse(
        message="User registered successfully"
    )


@router.post(
    "/login",
    response_model=AuthResponse
)
async def login(
    request: LoginRequest
):
    user = authenticate_user(
        email=request.email,
        password=request.password
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        {
            "sub": user[2],      # email
            "username": user[1]
        }
    )

    return AuthResponse(
        access_token=access_token,
        token_type="bearer"
    )