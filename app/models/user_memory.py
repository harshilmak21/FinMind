
from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func

from app.core.database import Base
from pgvector.sqlalchemy import Vector

class UserMemory(Base):

    __tablename__ = "user_memories"

    id = Column(Integer, primary_key=True, index=True)

    memory_key = Column(String(150), unique=True, nullable=False)

    memory_value = Column(Text, nullable=False)

    memory_type = Column(String(50), nullable=False)

    source = Column(String(100), nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    embedding = Column(Vector(768) , nullable = True)