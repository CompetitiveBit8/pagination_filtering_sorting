from routes.database import Base
from sqlalchemy import Column, String, Integer, func

class transactions(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    account_name = Column(String, index=True)
    transaction_type = Column(String, index=True)
    amount = Column(String, index=True)
    status = Column(String, index=True)