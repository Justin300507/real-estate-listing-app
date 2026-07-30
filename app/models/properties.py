import builtins
from sqlalchemy import Column, Float, Integer, Text, ForeignKey
from app.database import Base

class Property(Base):
    __tablename__ = 'properties'
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, nullable=False)
    agent_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    price = Column(Float, nullable=False)
    location = Column(Text, nullable=False)
    size = Column(Integer, nullable=False)
    description = Column(Text)
    photos = Column(Text)

    @builtins.property
    def agent(self):
        from sqlalchemy import inspect as _sa_inspect
        _sess = _sa_inspect(self).session
        if _sess is None or self.agent_id is None:
            return None
        from app.models.users import User
        return _sess.query(User).get(self.agent_id)
