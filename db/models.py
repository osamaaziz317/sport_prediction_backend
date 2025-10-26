from sqlalchemy import Column, Integer, String, DateTime, func
from .database import Base  # relative import from the same 'db' folder


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(120), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# Optional: run this file directly to create the users table
if __name__ == "__main__":
    from .database import engine
    print("Creating tables...")
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully!")
