from sqlalchemy import create_engine,URL
from sqlalchemy.orm import sessionmaker,declarative_base

# DATABASE_URL = "mysql+pymysql://root:prachu%232006%40@localhost/EmployeeDB"

# engine = create_engine(DATABASE_URL)
connection_url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="14@prachu#2006",
    host="localhost",
    port=3306,
    database="EmployeeDB"
)

engine = create_engine(connection_url)

SessionLocal = sessionmaker(
                           autocommit=False,
                           autoflush=False,
                           bind=engine
                           )

Base = declarative_base()