from fastapi import APIRouter, Depends

from app.controllers import auth_controller
from app.models.user_model import user_helper
from app.schemas.user_schema import UserLogin, UserSignup
from app.utils.auth_dependency import get_current_user


router = APIRouter(
    prefix="/api/v1/auth",
    tags=["Auth"],
)


# 1. Signup
@router.post("/signup", status_code=201)
def signup(data: UserSignup):
    return auth_controller.signup(data)


# 2. Login
@router.post("/login")
def login(data: UserLogin):
    return auth_controller.login(data)


# 3. Current user (token lagbe)
@router.get("/me")
def me(current_user: dict = Depends(get_current_user)):
    return user_helper(current_user)