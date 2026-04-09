from sqlalchemy import (
    Column, Integer, String, Boolean, DateTime, Float, Text, ForeignKey
)
from sqlalchemy.orm import relationship
from src.core.database import Base

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    email = Column(String(255), nullable=False)
    username = Column(String(255), index=True, unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_admin = Column(Boolean, default=False, nullable=False)

    faculte = relationship('Faculties', back_populates='decan')
    laboratory = relationship('Laboratories', back_populates='owner')
class Faculties(Base):
    __tablename__='faculties'
    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    decan_id = Column(ForeignKey(User.id, ondelete='SET NULL'), nullable=True)

    decan = relationship('User', back_populates='faculte')
    laboratory = relationship('Laboratories', back_populates='faculte')

class Laboratories(Base):
    __tablename__ = 'laboratories'
    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    budget = Column(Float(asdecimal=True, decimal_return_scale=2), nullable=False)
    owner_id = Column(ForeignKey(User.id, ondelete='SET NULL'), nullable=True)
    faculte_id = Column(ForeignKey(Faculties.id, ondelete='SET NULL'), nullable=True)

    owner = relationship('User', back_populates='laboratory')
    faculte = relationship('Faculties', back_populates='laboratory')

