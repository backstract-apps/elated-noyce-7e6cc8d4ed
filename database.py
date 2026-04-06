

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-53037205ef254648a892a579bc76b376-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU1MTUwMTQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2NGYwLWY1MDEtNzQwZi04MGJiLWVmMWQwYWQyODM5MyJdfSwicnciOnsibnMiOlsiMDE5ZDY0ZjAtZjUwMS03NDBmLTgwYmItZWYxZDBhZDI4MzkzIl19fSwicmlkIjoiZDhhMmFmNTEtODY4Mi00MDI0LWI1MzEtNmY5MDk0NjViYTg1In0.1msJajSmzXeRIrcZiIBsyzFNhTGyDst_EGqe49lxnZ54cTzbRk0WARt2nTsHK-79EkSRujq80XCuCUIl2DbJDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

