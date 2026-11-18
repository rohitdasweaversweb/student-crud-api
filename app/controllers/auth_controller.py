from datetime import datetime, timezone

from fastapi import HTTPException
from pymongo.errors import DuplicateKeyError

from app.models.user_model import user_collection, user_helper
from app.schemas.user_schema import UserLogin, UserSignup
from app.utils.security import (
    create_access_token,
    hash_password,
    verify_password,
)


def signup(data: UserSignup):
    user_dict = {
        "name": data.name,
        "email": str(data.email).lower(),
        "phone": data.phone,
        "password": hash_password(data.password),
        "created_at": datetime.now(timezone.utc),
    }

    try:
        result = user_collection.insert_one(user_dict)
    except DuplicateKeyError as exc:
        # Kon field duplicate holo sheta dekho
        key_pattern = (exc.details or {}).get("keyPattern", {})

        if "phone" in key_pattern:
            detail = "Phone number already registered."
        else:
            detail = "Email already registered."

        raise HTTPException(status_code=409, detail=detail)

    user = user_collection.find_one({"_id": result.inserted_id})

    return {
        "message": "Signup successful.",
        "user": user_helper(user),
    }


def login(data: UserLogin):
    user = user_collection.find_one({"email": str(data.email).lower()})

    # Email bhul ba password bhul, duto-te ek-i message
    if user is None or not verify_password(data.password, user["password"]):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password.",
        )

    token = create_access_token(str(user["_id"]))

    return {
        "access_token": token,
        "token_type": "bearer",
        "user": user_helper(user),
    }