from sentence_transformers import SentenceTransformer
from src.config.settings import settings
from threading import Lock

class EmbeddingModelConfig:
    MODEL_NAME = settings.SENTENCE_TRANSFORMER_MODEL
    TOP_K = 5
    SIMILARITY_THRESHOLD = 0.4

model = None
model_lock = Lock()

def get_embedding_model():
    global model
    if model is None:
        with model_lock:
            if model is None:
                model = SentenceTransformer(EmbeddingModelConfig.MODEL_NAME)
    return model

def encode_texts(texts: list, batch_size: int = None):
    model = get_embedding_model()
    batch_size = batch_size or settings.EMBEDDING_BATCH_SIZE
    embeddings = model.encode(texts, convert_to_numpy=True, show_progress_bar=False, batch_size=batch_size)
    return [emb.tolist() for emb in embeddings]
