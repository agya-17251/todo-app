from sqlalchemy.orm import sessionmaker,declarative_base
from sqlalchemy import create_engine

DATABASE_URL = "postgresql://postgres:root@localhost:5432/todo_db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

# db dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
