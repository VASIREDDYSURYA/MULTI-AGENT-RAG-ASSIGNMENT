from fastapi import APIRouter, HTTPException, status

from app.auth.auth_service import (
    create_user,
    authenticate_user
)

from app.auth.jwt_handler import (
    create_access_token
)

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
    status_code=status.HTTP_201_CREATED,
    summary="Register New User",
    description="""
Register a new user account.

### Username Requirements
- 3-30 characters
- Letters, numbers and underscores only

### Email Requirements
- Must be a valid email address

### Password Requirements
- 8-16 characters
- At least one uppercase letter
- At least one lowercase letter
- At least one number
- At least one special character

A successful registration creates a new user account.

If validation fails, a detailed error message is returned under Responses.
""",
    responses={
        201: {
            "description": "User registered successfully."
        },
        400: {
            "description": "Username or email already exists."
        },
        422: {
            "description": (
                "Validation Error.\n\n"
                "Possible reasons:\n"
                "- Invalid username\n"
                "- Invalid email format\n"
                "- Password requirements not satisfied"
            )
        }
    }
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
    response_model=AuthResponse,
    summary="Login User",
    description="""
Authenticate an existing user.

Returns a JWT Bearer Token upon successful login.

Use this token to authorize access to all protected endpoints.
""",
    responses={
        200: {
            "description": "Login successful."
        },
        401: {
            "description": "Invalid email or password."
        },
        422: {
            "description": "Invalid request format."
        }
    }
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
            "sub": user[2],
            "username": user[1]
        }
    )

    return AuthResponse(
        access_token=access_token,
        token_type="bearer"
    )