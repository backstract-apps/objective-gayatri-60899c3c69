

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-c40d2459f2a3468ea7f25267118cd61e-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzI2OTAyMDEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNiYzkxLWI5MDEtNzg5My05YmU5LTA5YjIzN2JiM2QwYyJdfSwicnciOnsibnMiOlsiMDE5Y2JjOTEtYjkwMS03ODkzLTliZTktMDliMjM3YmIzZDBjIl19fSwicmlkIjoiNzI3Mzk4ZWItYWY0Yi00M2VmLWJjZWItMTI4ZTI3MzFmMWQyIn0.At3sPz-C40ShETXYhYAQjH8yLdJfPBMeN2iJXEIaEESiZl2OkJmYn2xvdk5vW5zeJcKntp6-YQQPQIqwgUNODQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

