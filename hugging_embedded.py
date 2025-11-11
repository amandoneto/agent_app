from os import getenv
from agno.knowledge.embedder.huggingface import HuggingfaceCustomEmbedder

class HuggingFaceEmbedded:
    pass

def get_huggingface_embedding_model():
    """
    HuggingfaceCustomEmbedder expects `id` (the HF model id for feature_extraction),
    You can override the model via env var HUGGINGFACE_EMBEDDING_MODEL
    """
    hf_model = getenv("HUGGINGFACE_EMBEDDING_MODEL", None)
    print(f"Using HF embedding model: {hf_model if hf_model else 'default from SDK config'}")
    print("-" * 80)
    if hf_model:
        hf_embedder = HuggingfaceCustomEmbedder(id=hf_model)
    else:
        # Use the class default id (configured in the SDK)
        hf_embedder = HuggingfaceCustomEmbedder()    
    
    print("HuggingFace embedder initialized successfully")
    return hf_embedder