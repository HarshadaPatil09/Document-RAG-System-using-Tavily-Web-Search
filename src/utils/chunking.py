class ChunkingUtil:
    @staticmethod
    def generate_chunks(chunk_size: int = 800, chunk_overlap: int = 100, text: str = ""):
        if not text:
            return []
        if chunk_size <= 0:
            raise ValueError("chunk_size must be > 0")
        step = max(1, chunk_size - chunk_overlap)
        chunks = []
        start = 0
        n = len(text)
        while start < n:
            end = start + chunk_size
            chunks.append(text[start:end])
            start += step
        return chunks
