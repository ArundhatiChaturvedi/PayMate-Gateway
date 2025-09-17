from sqlalchemy import create_engine, Column, String, Float, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime
import uuid


DATABASE_URL = "sqlite:///./transactions.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


class Transaction(Base):
    __tablename__ = "transactions"
    transaction_id = Column(String, primary_key=True, index=True)
    user_id = Column(String)
    amount = Column(Float)
    method = Column(String)
    status = Column(String)
    timestamp = Column(DateTime, default=datetime.now)


Base.metadata.create_all(bind=engine)