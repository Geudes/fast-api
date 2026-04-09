from fastapi import APIRouter, status, HTTPException, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from src.core.database import get_session
from src.views.services import laboratories
from src.core.utils import DoesNotExists
from src.schemas.dto.laboratory import (
    LaboratoryCreate, LaboratoryUpdate, LaboratoryResponse
)
from src.schemas.models import User
from src.core.secure import get_current_user

laboratory_router = APIRouter(
    prefix='/laboratories'
)


@laboratory_router.get(
    '',
    response_model=list[LaboratoryResponse]
)
async def list_laboratory(
        session: AsyncSession = Depends(get_session),
        limit: int = Query(15),
        offset: int = Query(0),
):
    return await laboratories.list_laboratories(
        session=session,
        limit=limit,
        offset=offset,
    )


@laboratory_router.get(
    '/{laboratory_id}',
    response_model=LaboratoryResponse,
)
async def retrieve_laboratory(
        laboratory_id: int,
        session: AsyncSession = Depends(get_session),
):
    try:
        return await laboratories.retrieve_laboratory(
            session=session,
            laboratory_id=laboratory_id,
        )
    except DoesNotExists as e:
        raise HTTPException(
            status_code=e.status_code,
            detail=str(e)
        )


@laboratory_router.post(
    '',
    response_model=LaboratoryResponse,
)
async def create_laboratory(
        payload: LaboratoryCreate,
        session: AsyncSession = Depends(get_session),
        user: User = Depends(get_current_user),
):
    try:
        return await laboratories.create_laboratory(
            session=session,
            payload=payload,
        )
    except DoesNotExists as e:
        raise HTTPException(
            status_code=e.status_code,
            detail=str(e)
        )


@laboratory_router.patch(
    '/{laboratory_id}',
    response_model=LaboratoryResponse
)
async def update_laboratory(
        laboratory_id: int,
        payload: LaboratoryUpdate,
        session: AsyncSession = Depends(get_session),
        user: User = Depends(get_current_user),
):
    try:
        return await laboratories.update_laboratories(
            session=session,
            payload=payload,
            laboratory_id=laboratory_id,
        )
    except DoesNotExists as e:
        raise HTTPException(
            status_code=e.status_code,
            detail=str(e)
        )


@laboratory_router.delete(
    '/{laboratory_id}',
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_laboratory(
        laboratory_id: int,
        session: AsyncSession = Depends(get_session),
        user: User = Depends(get_current_user),
):
    try:
        return await laboratories.delete_laboratory(
            session=session,
            laboratory_id=laboratory_id,
        )
    except DoesNotExists as e:
        raise HTTPException(
            status_code=e.status_code,
            detail=str(e)
        )






