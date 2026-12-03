from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"


def load_model():
    return SentenceTransformer(
        MODEL_NAME,
        device="cpu",
    )


def encode_texts(model, texts: list[str]):
    return model.encode(
        texts,
        convert_to_numpy=True,
        show_progress_bar=True,
    )