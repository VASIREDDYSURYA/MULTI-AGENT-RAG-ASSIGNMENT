from sentence_transformers import SentenceTransformer
import logging

logger = logging.getLogger("multi_agent_rag")

MODEL_NAME = "all-MiniLM-L6-v2"

embedding_model = SentenceTransformer(MODEL_NAME)


def generate_embedding(text: str) -> list[float]:
    """
    Generate embedding for a single text input.
    """

    try:
        embedding = embedding_model.encode(
            text,
            convert_to_numpy=True
        )

        return embedding.tolist()

    except Exception as exc:
        logger.exception(
            f"Embedding generation failed: {exc}"
        )
        raise


def generate_embeddings(
    texts: list[str]
) -> list[list[float]]:
    """
    Generate embeddings for multiple texts.
    """

    try:
        embeddings = embedding_model.encode(
            texts,
            convert_to_numpy=True
        )

        return embeddings.tolist()

    except Exception as exc:
        logger.exception(
            f"Batch embedding generation failed: {exc}"
        )
        raise