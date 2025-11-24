from fastapi import Depends
from src.database.database import get_db
from src.models.embeddings import Embedding
from src.utils.embedder import EmbeddingModelConfig as emc
from typing import Annotated
from sqlalchemy.orm import Session

class EmbeddingRepository:
    def __init__(self, db: Annotated[Session, Depends(get_db)]):
        self.db = db

    def add_embeddings(self, list_of_chunks: list, vectors: list, document_id: str, user_id: str):
        try:
            for idx, chunk in enumerate(list_of_chunks):
                vec = vectors[idx]
                if hasattr(vec, "tolist"):
                    vec = vec.tolist()
                emb = Embedding(text=chunk, embedding=vec, document_id=document_id, user_id=user_id)
                self.db.add(emb)
            self.db.commit()
            return True
        except Exception as e:
            self.db.rollback()
            raise e

    def get_relevant_embeddings(self, query_vector: list, top_k: int = None, threshold: float | None = None):
        try:
            if hasattr(query_vector, "tolist"):
                query_vector = query_vector.tolist()
            top_k = top_k or emc.TOP_K
            threshold = threshold or emc.SIMILARITY_THRESHOLD

            q = (
                self.db.query(Embedding)
                .filter((1 - Embedding.embedding.cosine_distance(query_vector)) > threshold)
                .order_by(Embedding.embedding.cosine_distance(query_vector))
                .limit(top_k)
            )
            rows = q.all()
            return [r.text for r in rows]
        except Exception as e:
            raise e
