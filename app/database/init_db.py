from app.database.connection import engine, Base
from app.models.student import Student

Base.metadata.create_all(bind=engine)

print("Tables created successfully!")