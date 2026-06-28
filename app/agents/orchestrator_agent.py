import re

from app.agents.intent_classifier import IntentClassifier
from app.agents.rag_agent import RAGAgent
from app.agents.tool_agent import ToolAgent


class OrchestratorAgent:
    def __init__(self):
        self.intent_classifier = IntentClassifier()
        self.rag_agent = RAGAgent()
        self.tool_agent = ToolAgent()

    async def process(
        self,
        query: str
    ):
        intent = self.intent_classifier.classify(
            query
        )

        # -----------------------------
        # RAG Queries
        # -----------------------------
        if intent == "rag":
            result = self.rag_agent.handle(
                query
            )

            return {
                "intent": "rag",
                "response": result
            }

        # -----------------------------
        # Weather Queries
        # -----------------------------
        elif intent == "weather":
            result = await self.tool_agent.get_weather()

            return {
                "intent": "weather",
                "response": result
            }

        # -----------------------------
        # Todo Queries
        # -----------------------------
        elif intent == "todo":

            query_lower = query.lower()

            # Add Task
            if (
                "add task" in query_lower
                or "create task" in query_lower
                or "new task" in query_lower
            ):
                task = re.sub(
                    r"(add task|create task|new task)",
                    "",
                    query,
                    flags=re.IGNORECASE
                ).strip()

                result = await self.tool_agent.add_task(
                    task
                )

                return {
                    "intent": "todo",
                    "action": "add_task",
                    "response": result
                }

            # List Tasks
            elif (
                "list tasks" in query_lower
                or "show tasks" in query_lower
                or query_lower.strip() == "tasks"
            ):
                result = await self.tool_agent.list_tasks()

                return {
                    "intent": "todo",
                    "action": "list_tasks",
                    "response": result
                }

            # Delete Task
            elif (
                "delete task" in query_lower
                or "remove task" in query_lower
            ):
                match = re.search(
                    r"\d+",
                    query
                )

                if match:
                    task_id = int(
                        match.group()
                    )

                    result = await self.tool_agent.delete_task(
                        task_id
                    )

                    return {
                        "intent": "todo",
                        "action": "delete_task",
                        "response": result
                    }

                return {
                    "intent": "todo",
                    "action": "delete_task",
                    "response": (
                        "Please provide a valid task ID."
                    )
                }

            # Complete Task
            elif (
                "complete task" in query_lower
                or "finish task" in query_lower
            ):
                match = re.search(
                    r"\d+",
                    query
                )

                if match:
                    task_id = int(
                        match.group()
                    )

                    result = await self.tool_agent.complete_task(
                        task_id
                    )

                    return {
                        "intent": "todo",
                        "action": "complete_task",
                        "response": result
                    }

                return {
                    "intent": "todo",
                    "action": "complete_task",
                    "response": (
                        "Please provide a valid task ID."
                    )
                }

            return {
                "intent": "todo",
                "response": (
                    "Unsupported todo operation."
                )
            }

        # -----------------------------
        # Unknown Intent
        # -----------------------------
        return {
            "intent": "unknown",
            "response": (
                "Unable to determine intent."
            )
        }