from fastapi import APIRouter, status, HTTPException, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from src.core.database import get_session
from src.schemas.dto.user import ResponseUser, RegisterUser, LoginUser
from src.views.services.user import (
    register, login
)

user_router = APIRouter(
    prefix='/auth'
)

@user_router.post('/register', response_model=ResponseUser)
async def register_router(
        payload: RegisterUser,
        session: AsyncSession = Depends(get_session)
):
    return await register(payload=payload, session=session)

@user_router.post('/login', response_model=ResponseUser)
async def login_router(
        payload: LoginUser,
        session: AsyncSession = Depends(get_session)
):
    return await login(payload=payload, session=session)