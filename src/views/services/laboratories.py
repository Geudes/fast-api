from sqlalchemy import select
from pydantic import BaseModel
from src.core.utils import DoesNotExists
from sqlalchemy.ext.asyncio import AsyncSession
from src.schemas.models import Laboratories
from src.schemas.models import User


async def get_element_by_id(
        session: AsyncSession,
        laboratory_id: int
):
    query = (select(Laboratories)
             .where(Laboratories.id == laboratory_id))
    res = await session.execute(query)
    laboratory = res.scalar_one_or_none()
    if not laboratory:
        raise DoesNotExists(
            f'laboratory with id {laboratory_id} does not exists',
        )
    return laboratory


async def list_laboratories(
        session: AsyncSession,
        limit: int,
        offset: int
):
    query = (select(Laboratories)
             .offset(offset)
             .limit(limit))
    res = await session.execute(query)
    faculties = res.scalars().all()
    return faculties


async def retrieve_laboratory(
        session: AsyncSession,
        laboratory_id: int
):
    laboratory = await get_element_by_id(
        session=session,
        laboratory_id=laboratory_id,
    )
    return laboratory


async def create_laboratory(
        session: AsyncSession,
        payload: BaseModel
):
    query = select(User).where(User.id == payload.owner_id)
    res = await session.execute(query)
    user = res.scalar_one_or_none()
    if not user:
        raise DoesNotExists(
            'User does not exists'
        )
    data = payload.model_dump()
    facult = Laboratories(
        **data
    )
    session.add(facult)
    await session.flush()
    await session.refresh(facult)
    return facult


async def update_laboratories(
        session: AsyncSession,
        payload: BaseModel,
        laboratory_id: int
):
    laboratory = await get_element_by_id(
        session=session,
        laboratory_id=laboratory_id,
    )
    data = payload.model_dump()

    for field, value in data.items():
        setattr(laboratory, field, value)

    await session.flush()
    await session.refresh(laboratory)
    return laboratory


async def delete_laboratory(
        session: AsyncSession,
        laboratory_id: int,
):
    laboratory = await get_element_by_id(
        laboratory_id=laboratory_id,
        session=session,
    )
    print(laboratory)
    await session.delete(laboratory)
    await session.flush()