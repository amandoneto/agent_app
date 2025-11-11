# local_embedder.py (or inline in main.py)
from sentence_transformers import SentenceTransformer
from typing import Iterable, List

class LocalHFEmbedderAdapter:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        # lightweight and fast for CPU
        self.model = SentenceTransformer(model_name)

    def enable_batch(self):
        # kept for compatibility; used as a context manager sometimes
        return self

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False

    # SDK expects either embed() or get_embedding; adapt if needed
    def embed(self, texts: Iterable[str]) -> List[List[float]]:
        arr = self.model.encode(list(texts), convert_to_numpy=True)
        return [a.tolist() for a in arr]

    # if the SDK expects get_embedding/get_embedding_and_usage, add thin wrappers:
    def get_embedding(self, text: str):
        return self.embed([text])[0]

    # Provide the get_embedding_and_usage signature some SDKs expect
    def get_embedding_and_usage(self, text: str):
        try:
            emb = self.get_embedding(text)
            return emb, None
        except Exception:
            return None, None

    # Async wrappers (for SDKs that call async methods)
    async def async_get_embedding(self, text: str):
        # sentence-transformers does not provide async, run in sync
        return self.get_embedding(text)

    async def async_get_embedding_and_usage(self, text: str):
        emb = await self.async_get_embedding(text)
        return emb, None