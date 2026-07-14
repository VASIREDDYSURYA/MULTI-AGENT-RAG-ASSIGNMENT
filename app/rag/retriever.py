import numpy as np
import logging
import faiss

from app.rag.embedding_service import (
    generate_embedding
)
from app.rag.faiss_store import (
    load_faiss_index
)
from app.utils.config import settings

logger = logging.getLogger("multi_agent_rag")


class FAQRetriever:
    def __init__(self):
        try:
            (
                self.index,
                self.metadata
            ) = load_faiss_index(
                settings.FAISS_INDEX_PATH
            )

        except Exception as exc:
            logger.exception(
                f"Retriever initialization "
                f"failed: {exc}"
            )

            self.index = None
            self.metadata = None

    def retrieve(
        self,
        query: str,
        top_k: int = 3
    ):
        try:
            if (
                self.index is None or
                self.metadata is None
            ):
                logger.warning(
                    "FAISS index unavailable."
                )
                return []

            query_embedding = generate_embedding(
                query
            )

            query_vector = np.array(
                [query_embedding],
                dtype=np.float32
            )

            faiss.normalize_L2(query_vector)

            distances, indices = (
                self.index.search(
                    query_vector,
                    top_k
                )
            )

            results = []

            for distance, idx in zip(
                distances[0],
                indices[0]
            ):
                if idx == -1:
                    continue

                faq = self.metadata[idx]

                print("\n-----------------------------")
                print("Retrieved Question:", faq["question"])
                print("Distance:", float(distance))

                results.append(
                    {
                        "question": faq["question"],
                        "answer": faq["answer"],
                        "score": float(distance)
                    }
                )

            logger.info(
                f"Retrieved "
                f"{len(results)} FAQ results."
            )

            return results

        except Exception as exc:
            logger.exception(
                f"Retrieval failed: {exc}"
            )

            return []