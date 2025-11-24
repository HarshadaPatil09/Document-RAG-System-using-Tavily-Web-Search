from fastapi import FastAPI
from src.routers.auth import auth_router
from src.routers.users import user_router
from src.routers.documents import document_router
from src.routers.session import session_router
# from src.database.database import Base, engine


# def init_db():
#     Base.metadata.create_all(bind=engine)

app = FastAPI(title="RAG")
# init_db()

app.include_router(user_router)
app.include_router(auth_router)
app.include_router(document_router)
app.include_router(session_router)

