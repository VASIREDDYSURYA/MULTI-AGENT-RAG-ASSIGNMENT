import faiss
import pickle
import numpy as np
import logging
from pathlib import Path

logger = logging.getLogger("multi_agent_rag")


def build_faiss_index(
    embeddings: list[list[float]]
):
    """
    Build FAISS index from embeddings.
    """

    dimension = len(embeddings[0])

    index = faiss.IndexFlatIP(dimension)

    vectors = np.array(
    embeddings,
    dtype=np.float32
)

    faiss.normalize_L2(vectors)

    index.add(vectors)


    logger.info(
        f"FAISS index created with {index.ntotal} vectors."
    )

    return index


def save_faiss_index(
    index,
    metadata,
    index_path: str
):
    """
    Save index and metadata to disk.
    """

    Path(index_path).mkdir(
        parents=True,
        exist_ok=True
    )

    faiss.write_index(
        index,
        f"{index_path}/faq.index"
    )

    with open(
        f"{index_path}/faq_metadata.pkl",
        "wb"
    ) as file:
        pickle.dump(
            metadata,
            file
        )

    logger.info(
        "FAISS index saved successfully."
    )


def load_faiss_index(
    index_path: str
):
    """
    Load saved FAISS index and metadata.
    """

    try:
        index_file = Path(
            f"{index_path}/faq.index"
        )

        metadata_file = Path(
            f"{index_path}/faq_metadata.pkl"
        )

        if not index_file.exists():
            raise FileNotFoundError(
                "faq.index not found."
            )

        if not metadata_file.exists():
            raise FileNotFoundError(
                "faq_metadata.pkl not found."
            )

        index = faiss.read_index(
            str(index_file)
        )

        with open(
            metadata_file,
            "rb"
        ) as file:
            metadata = pickle.load(file)

        logger.info(
            f"Loaded FAISS index with "
            f"{index.ntotal} vectors."
        )

        return index, metadata

    except Exception as exc:
        logger.exception(
            f"Failed to load FAISS index: {exc}"
        )

        raise RuntimeError(
            "Knowledge base unavailable. "
            "Please run build_faiss.py "
            "to rebuild the index."
        )