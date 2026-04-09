from sqlalchemy import select
from pydantic import BaseModel
from src.core.utils import DoesNotExists
from sqlalchemy.ext.asyncio import AsyncSession
from src.schemas.models import Faculties, Laboratories

async def get_element_by_id(
        session: AsyncSession,
        faculte_id: int
):
    query = (select(Faculties)
             .where(Faculties.id == faculte_id))
    res = await session.execute(query)
    faculte = res.scalar_one_or_none()
    if not faculte:
        raise DoesNotExists(
            f'Faculte with id {faculte_id} does not exists',
        )
    return faculte

async def list_faculties(
        session: AsyncSession,
        limit: int,
        offset: int
):
    query = (select(Faculties)
             .offset(offset)
             .limit(limit))
    res = await session.execute(query)
    faculties = res.scalars().all()
    return faculties


async def retrieve_faculte(
        session: AsyncSession,
        faculte_id: int
):
    faculte = await get_element_by_id(
        session=session,
        faculte_id=faculte_id,
    )
    return faculte

async def create_faculte(
        session: AsyncSession,
        payload: BaseModel
):
    data = payload.model_dump() #Превратить в объект
    facult = Faculties(
        **data #разложил дату
    )
    session.add(facult)# добавляешь в бд
    await session.flush()# запись в журнал
    await session.refresh(facult)# обновляешь элемент для получения id
    return facult# возвращаем

async def update_facult(
        session: AsyncSession,
        payload: BaseModel,
        faculte_id: int
):
    faculte = await get_element_by_id(
        session=session,
        faculte_id=faculte_id,
    )
    data = payload.model_dump()

    for field, value in data.items():
        setattr(faculte, field, value)

    await session.flush()
    await session.refresh(faculte)
    return faculte


async def delete_facult(
        session:AsyncSession,
        faculte_id: int,
):
    faculte = get_element_by_id(
        faculte_id=faculte_id,
    )
    await session.delete(faculte)
    await session.flush()
    return faculte

async def get_laboratories(
        session: AsyncSession,
        faculte_id: int,
):
    query = (select(Laboratories)
             .where(Laboratories.faculte_id == faculte_id))
    res = await session.execute(query)
    laboratories = res.scalars().all()
    return laboratories
