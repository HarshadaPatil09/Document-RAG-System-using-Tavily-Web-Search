from typing import Annotated
from fastapi import Depends
from src.repository.embedding import EmbeddingRepository
from src.utils.embedder import encode_texts
from src.utils.chunking import ChunkingUtil

class EmbeddingService:
    def __init__(self, embedding_repo: Annotated[EmbeddingRepository, Depends(EmbeddingRepository)]):
        self.embedding_repo = embedding_repo

    def generate_embeddings(self, list_of_chunks: list):
        try:
            vectors = encode_texts(list_of_chunks)
            return vectors
        except Exception as e:
            raise e

    def update_embeddings(self, context: str, document_id: str, user_id: str):
        try:
            list_of_chunks = ChunkingUtil.generate_chunks(chunk_size=800, chunk_overlap=100, text=context)
            if not list_of_chunks:
                return False
            vectors = self.generate_embeddings(list_of_chunks)
            if self.embedding_repo.add_embeddings(list_of_chunks, vectors, document_id, user_id):
                return True
            return False
        except Exception as e:
            raise e

    def fetch_context(self, query: str):
        query_vector = self.generate_embeddings([query])[0]
        list_of_chunks = self.embedding_repo.get_relevant_embeddings(query_vector)
        return list_of_chunks or []
