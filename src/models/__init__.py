from src.database.database import Base

# Import all models so Alembic can detect them
from src.models.users import User
from src.models.documents import Document
from src.models.embeddings import Embedding
from src.models.session import Session
from src.models.chat_history import ChatHistory

__all__ = [
    "Base",
    "User",
    "Document",
    "Embedding",
    "Session",
    "ChatHistory",
]
