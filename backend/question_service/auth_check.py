import os
import jwt
from fastapi import Header, HTTPException
from typing import Dict

# Load secret from environment
JWT_SECRET = os.getenv("JWT_SECRET")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")

async def verify_access_token(authorization: str = Header(None)) -> Dict:
    if not authorization:
        raise HTTPException(status_code=401, detail="No token provided")

    try:
        scheme, token = authorization.split()
        if scheme.lower() != "bearer":
            raise ValueError
    except (ValueError, AttributeError):
        raise HTTPException(status_code=401, detail="Invalid authorization header format")

    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])

        if not (payload.get("username") or payload.get("id") or payload.get("sub")):
            raise HTTPException(status_code=401, detail="Invalid token payload")

        return payload

    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")

async def verify_is_admin(authorization: str = Header(None)) -> Dict:
    payload = await verify_access_token(authorization)
    print(f"DEBUG: Decoded JWT Payload: {payload}")
    is_admin = payload.get("isAdmin", False)

    if not is_admin:
        raise HTTPException(status_code=403, detail="Admin access required")

    return payload