from sqlalchemy.engine import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL: str = 'sqlite:///./products.db'

engine = create_engine(url=DATABASE_URL, connect_args={
    "check_same_thread": False
})

sessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
declarativeBase  = declarative_base() # used to defining database models