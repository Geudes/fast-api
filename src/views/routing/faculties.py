from fastapi import APIRouter, status, HTTPException, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from src.core.database import get_session
from src.views.services import faculties
from src.core.utils import DoesNotExists
from src.schemas.dto.faculte import (
    FaculteCreate, FaculteUpdate, FaculteResponse
)
from src.schemas.models import User
from src.schemas.dto.laboratory import LaboratoryResponse
from src.core.secure import get_current_user

faculte_router = APIRouter(
    prefix='/faculties'
)

@faculte_router.get(
    '',
    response_model=list[FaculteResponse]
)
async def list_faculte(
        session: AsyncSession = Depends(get_session),
        limit: int = Query(15),
        offset: int = Query(0),
):
    return await faculties.list_faculties(
        session=session,
        limit=limit,
        offset=offset,
    )

@faculte_router.get(
    '/{faculte_id}',
    response_model=FaculteResponse
)
async def retrieve_faculte(
        faculte_id: int,
        session: AsyncSession = Depends(get_session),
):
    try:
        return await faculties.retrieve_faculte(
            session=session,
            faculte_id=faculte_id,
        )
    except DoesNotExists as e:
        raise HTTPException(
            status_code=e.status_code,
            detail=str(e)
        )

@faculte_router.post(
    '',
    response_model=FaculteResponse
)
async def create_faculte(
        payload: FaculteCreate,
        session: AsyncSession = Depends(get_session),
        user: User = Depends(get_current_user),
):
    return await faculties.create_faculte(
        session=session,
        payload=payload,
    )


@faculte_router.patch(
    '/{faculte_id}',
    response_model=FaculteResponse
)
async def update_faculte(
        faculte_id: int,
        payload: FaculteUpdate,
        session: AsyncSession = Depends(get_session),
):
    try:
        return await faculties.update_facult(
            session=session,
            payload=payload,
            faculte_id=faculte_id,
        )
    except DoesNotExists as e:
        raise HTTPException(
            status_code=e.status_code,
            detail=str(e)
        )

@faculte_router.delete(
    '/{faculte_id}',
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_faculte(
        faculte_id: int,
        session: AsyncSession = Depends(get_session),
        user: User = Depends(get_current_user),
):
    try:
        return await faculties.delete_facult(
            session=session,
            faculte_id=faculte_id,
        )
    except DoesNotExists as e:
        raise HTTPException(
            status_code=e.status_code,
            detail=str(e)
        )

@faculte_router.get(
    '/{faculte_id}/laboratories',
    response_model=list[LaboratoryResponse],
)
async def get_facults_labs(
        faculte_id: int,
        session: AsyncSession = Depends(get_session),
):
    try:
        return await faculties.get_laboratories(
            session=session,
            faculte_id=faculte_id,
        )
    except DoesNotExists as e:
        raise HTTPException(
            status_code=e.status_code,
            detail=str(e)
        )






