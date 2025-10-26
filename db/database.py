from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base

# PostgreSQL credentials and configuration
POSTGRES_USER = "postgres"
POSTGRES_PASSWORD = "123"
POSTGRES_HOST = "localhost"
POSTGRES_PORT = "5432"
DB_NAME = "sports_prediction"

# Step 1: Connect to default postgres database
default_url = f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/postgres"
engine_default = create_engine(default_url, isolation_level="AUTOCOMMIT")

# Step 2: Create database if not exists
with engine_default.connect() as conn:
    result = conn.execute(text(f"SELECT 1 FROM pg_database WHERE datname='{DB_NAME}'"))
    exists = result.scalar() is not None
    if not exists:
        conn.execute(text(f"CREATE DATABASE {DB_NAME}"))
        print(f"✅ Database '{DB_NAME}' created.")
    else:
        print(f"ℹ️ Database '{DB_NAME}' already exists, skipping creation.")

# Step 3: Connect to the sports_prediction database
DATABASE_URL = f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{DB_NAME}"
engine = create_engine(DATABASE_URL)

# Step 4: Create session and base class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# ✅ Step 5: get_db dependency for FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
