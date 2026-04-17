

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-efc3d2fd085d44e982fe08a8a5314554-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzY0MzA3NDUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ5Yjg1LWZmMDEtNzM3Mi04YjdkLTU3YjNjZWJlOTFiZSJdfSwicnciOnsibnMiOlsiMDE5ZDliODUtZmYwMS03MzcyLThiN2QtNTdiM2NlYmU5MWJlIl19fSwicmlkIjoiNzY0YWNlZDctZmYzZi00YTQwLThiNjQtZDc2ZDk3MzM4OTM3In0.mxU_JhIMJuHiHmYMFbPCglUZDjsgyxRSPdGeLukpqCW52Gtcqj_egGLcDsvLTVBQeRUjaEk5YwByIM7zJLNtDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

