from app.rag.rag_service import RAGService


class RAGAgent:
    def __init__(self):
        self.rag_service = RAGService()

    def handle(
        self,
        query: str
    ) -> dict:
        result = self.rag_service.answer_query(
            query=query
        )

        return result