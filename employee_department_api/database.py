from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from sqlalchemy_utils import create_database, database_exists

DATABASE_URL = "mysql+pymysql://root:Phucka11%40@localhost:3306/company_db"

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

if not database_exists(DATABASE_URL):
    create_database(DATABASE_URL)

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()
    try:
        with db.begin():
            yield db
    finally:
        db.close()
