from src.schemas.dto.user import (
    LoginUser, RegisterUser, ResponseUser
)
from sqlalchemy import select, or_
from fastapi import status, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from src.schemas.models import User
from src.core.secure import (
    hash_password, create_access_token, verify_password
)

async def register(
        payload: RegisterUser,
        session: AsyncSession,
):
    query = select(User).where(
        or_(
            User.email == payload.email,
            User.username == payload.username
    ))
    res = await session.execute(query)
    not_nothing = res.scalar_one_or_none()

    if not_nothing:
        raise HTTPException(
            detail='User with this credentials already exists',
            status_code=status.HTTP_401_UNAUTHORIZED,
        )

    hashed_password = hash_password(payload.password)

    _object: User = User(
        username=payload.username,
        email=payload.email,
        hashed_password=hashed_password,
    )

    session.add(_object)
    await session.flush()
    await session.refresh(_object)

    token = create_access_token(
        str(_object.id)
    )

    return {
        'id': _object.id,
        'username': _object.username,
        'email': _object.email,
        'access_token': token,
    }

async def login(
        payload: LoginUser,
        session: AsyncSession,
):
    query = select(User).where(User.email == payload.email)
    res = await session.execute(query)
    user: User = res.scalar_one_or_none()

    if not user:
        raise HTTPException(
            detail='Invalid credentials',
            status_code=status.HTTP_401_UNAUTHORIZED
        )

    checkpw = verify_password(
        payload_password=payload.password,
        password_from_db=user.hashed_password
    )

    if not checkpw:
        raise HTTPException(
            detail='Invalid credentials',
            status_code=status.HTTP_401_UNAUTHORIZED
        )

    token = create_access_token(
        str(user.id)
    )

    return {
        'id': user.id,
        'username': user.username,
        'email': user.email,
        'access_token': token,
    }
