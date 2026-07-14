from groq import Groq
import logging

from app.rag.retriever import FAQRetriever
from app.utils.config import settings

logger = logging.getLogger("multi_agent_rag")


class RAGService:
    def __init__(self):
        self.retriever = FAQRetriever()

        self.client = Groq(
            api_key=settings.GROQ_API_KEY
        )

        self.model_name = "llama-3.1-8b-instant"

    def answer_query(
        self,
        query: str
    ) -> dict:
        """
        Generate final answer using retrieved FAQ context.
        """

        try:
            retrieved_docs = self.retriever.retrieve(
                query=query,
                top_k=3
            )

            # ===============================
            # DEBUG: Print retrieved documents
            # ===============================
            print("\n" + "=" * 80)
            print("RAG DEBUG")
            print(f"User Query: {query}")
            print("-" * 80)

            if retrieved_docs:
                print("Retrieved Documents:")
                for i, doc in enumerate(retrieved_docs, start=1):
                    print(f"\nDocument {i}")
                    print(f"Question : {doc['question']}")
                    print(f"Answer   : {doc['answer']}")
                    print(f"Score    : {doc['score']}")
            else:
                print("No documents retrieved.")

            print("=" * 80 + "\n")
            # ===============================

            if not retrieved_docs:
                logger.warning(
                    "No relevant documents retrieved."
                )

                return {
                    "success": False,
                    "message": (
                        "No relevant information "
                        "found for your query."
                    ),
                    "sources": []
                }

            context = "\n\n".join(
                [
                    (
                        f"Question: {doc['question']}\n"
                        f"Answer: {doc['answer']}"
                    )
                    for doc in retrieved_docs
                ]
            )

            system_prompt = """
You are a helpful FAQ assistant.

Answer ONLY using the provided context.

If the answer cannot be found in the context,
respond with exactly:

I don't have enough information to answer that question.

Do not hallucinate or make assumptions.
"""

            user_prompt = f"""
Context:

{context}

User Question:

{query}
"""

            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {
                        "role": "system",
                        "content": system_prompt
                    },
                    {
                        "role": "user",
                        "content": user_prompt
                    }
                ],
                temperature=0.2,
                max_tokens=300
            )

            answer = (
                response
                .choices[0]
                .message
                .content
                .strip()
            )

            # ===============================
            # DEBUG: Print LLM Response
            # ===============================
            print("\n" + "=" * 80)
            print("LLM RESPONSE")
            print(answer)
            print("=" * 80 + "\n")
            # ===============================

            if (
                "i don't have enough information"
                in answer.lower()
            ):
                logger.warning(
                    "LLM reported insufficient context."
                )

                return {
                    "success": False,
                    "message": (
                        "No relevant information "
                        "found for your query."
                    ),
                    "sources": []
                }

            logger.info(
                "RAG response generated successfully."
            )

            return {
                "success": True,
                "answer": answer,
                "sources": [
                    doc["question"]
                    for doc in retrieved_docs
                ]
            }

        except Exception as exc:
            logger.exception(
                f"RAG generation failed: {exc}"
            )

            return {
                "success": False,
                "message": (
                    "Unable to process your request "
                    "at the moment."
                ),
                "sources": []
            }