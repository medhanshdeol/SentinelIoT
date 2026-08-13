from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import DateTime

from datetime import datetime

from app.database.database import Base


class Event(Base):

    __tablename__ = "events"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    timestamp = Column(
        DateTime,
        default=datetime.utcnow
    )

    device = Column(
        String,
        nullable=False
    )

    event_type = Column(
        String,
        nullable=False
    )

    ip = Column(
        String
    )

    endpoint = Column(
        String
    )

    method = Column(
        String
    )

    username = Column(
        String
    )

    password = Column(
        String
    )

    user_agent = Column(
        String
    )

    status = Column(
        String
    )