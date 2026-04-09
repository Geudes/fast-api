import jwt
import bcrypt
from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.core.settings import get_settings
from src.core.database import get_session
from datetime import datetime, timedelta
from src.schemas.models import User

settings = get_settings()
security = HTTPBearer()

def hash_password(clean_password: str) -> str:
    password_bytes = clean_password.encode('utf-8')

    if len(password_bytes) > 72:
        raise HTTPException(
            detail='Password length error',
            status_code=status.HTTP_400_BAD_REQUEST
        )

    hashed_password = bcrypt.hashpw(password_bytes, bcrypt.gensalt())

    return hashed_password.decode('utf-8')

def verify_password(
        payload_password: str,
        password_from_db: str,
) -> bool:
    payload_password: bytes = payload_password.encode('utf-8')
    password_from_db: bytes = password_from_db.encode('utf-8')

    return bcrypt.checkpw(
        password=payload_password,
        hashed_password=password_from_db,
    )

def create_access_token(sub: str):

    def convert_to_timestamp(dt: datetime):
        return int(dt.timestamp())

    if not isinstance(sub, str):
        raise HTTPException(
            detail='Subject must be a string',
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    iat = datetime.now()
    exp = iat + timedelta(hours=3)

    payload = {
        'sub': sub,
        'iat': convert_to_timestamp(iat),
        'exp': convert_to_timestamp(exp),
    }

    return jwt.encode(
        payload=payload,
        key=settings.SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM,
    )

def decode_access_token(token: str):
    return jwt.decode(
        jwt=token,
        key=settings.SECRET_KEY,
        algorithms=[settings.JWT_ALGORITHM]
    )

async def get_current_user(
        credentials: HTTPAuthorizationCredentials = Depends(security),
        session: AsyncSession = Depends(get_session),
) -> User:

    token = credentials.credentials
    payload = decode_access_token(token)

    if not payload or not 'sub' in payload:
        raise HTTPException(
            detail='Invalid or expired token',
            status_code=status.HTTP_401_UNAUTHORIZED
        )

    user_id = int(payload.get('sub'))
    query = select(User).where(User.id == user_id)
    res = await session.execute(query)
    user = res.scalar_one_or_none()

    if not user:
        raise HTTPException(
            detail='Invalid or expired token',
            status_code=status.HTTP_401_UNAUTHORIZED,
        )

    return user