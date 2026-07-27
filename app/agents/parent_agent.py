from app.agents.orchestrator_agent import (
    OrchestratorAgent
)


class ParentAgent:

    def __init__(self):
        self.orchestrator = (
            OrchestratorAgent()
        )

    async def handle_query(
        self,
        query: str,
        username: str
    ):
        return await self.orchestrator.process(
            query=query,
            username=username
        )