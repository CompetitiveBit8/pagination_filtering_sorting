from sqlalchemy.orm import Session, declarative_base, sessionmaker
from sqlalchemy import create_engine

DATABASE_URL = "sqlite:///./financial_transactions.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread":False})
sessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)
Base= declarative_base()

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()