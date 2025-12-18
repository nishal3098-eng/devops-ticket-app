from sqlalchemy import Column, Integer, String
from .db import Base

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    requester = Column(String)
    issue_type = Column(String)
    priority = Column(String)
    status = Column(String, default="Open")
