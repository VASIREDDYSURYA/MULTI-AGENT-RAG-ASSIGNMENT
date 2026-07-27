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
        query: str,
        username: str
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

            city = None

            # ------------------------------------
            # Try to extract city from common
            # natural language weather queries
            # ------------------------------------
            patterns = [

                # Weather in Delhi
                r"weather\s+in\s+([a-zA-Z\s]+)",

                # What's the weather in Delhi?
                r"weather.*?\bin\s+([a-zA-Z\s]+)",

                # Temperature in Chennai
                r"temperature\s+in\s+([a-zA-Z\s]+)",

                # Climate in London
                r"climate\s+in\s+([a-zA-Z\s]+)",

                # Forecast for Mumbai
                r"forecast\s+(?:for|in)\s+([a-zA-Z\s]+)",

                # Is it raining in Vijayawada?
                r"rain(?:ing)?\s+in\s+([a-zA-Z\s]+)",

                # Will it rain in Bangalore?
                r"rain\s+in\s+([a-zA-Z\s]+)",

                # Is it hot in Delhi?
                r"hot\s+in\s+([a-zA-Z\s]+)",

                # Is it cold in Kashmir?
                r"cold\s+in\s+([a-zA-Z\s]+)",

                # How is the weather in Paris?
                r".*?\bin\s+([a-zA-Z\s]+)",

                # Delhi weather
                r"([a-zA-Z\s]+)\s+weather",

                # Hyderabad climate
                r"([a-zA-Z\s]+)\s+climate",

                # Bangalore forecast
                r"([a-zA-Z\s]+)\s+forecast",

                # Delhi temperature
                r"([a-zA-Z\s]+)\s+temperature"
            ]

            for pattern in patterns:

                match = re.search(
                    pattern,
                    query,
                    re.IGNORECASE
                )

                if match:

                    city = match.group(1)

                    # Remove common unnecessary words
                    city = re.sub(
                        r"\b("
                        r"today|tomorrow|now|currently|"
                        r"please|this morning|this evening|"
                        r"this afternoon|right now|"
                        r"outside|like|is|the|weather|"
                        r"temperature|forecast|climate"
                        r")\b",
                        "",
                        city,
                        flags=re.IGNORECASE
                    )

                    city = city.strip(" ?,.!").title()

                    break

            result = await self.tool_agent.get_weather(
                city
            )

            return {
                "intent": "weather",
                "response": result
            }

        # -----------------------------
        # Todo Queries
        # -----------------------------
        elif intent == "todo":

            query_lower = query.lower()

            # -------------------------
            # Add Task
            # -------------------------
            if any(
                keyword in query_lower
                for keyword in [
                    "add task",
                    "create task",
                    "new task"
                ]
            ):

                task = re.sub(
                    r"(add task|create task|new task)",
                    "",
                    query,
                    flags=re.IGNORECASE
                ).strip()

                result = await self.tool_agent.add_task(
                    username,
                    task
                )

                return {
                    "intent": "todo",
                    "action": "add_task",
                    "response": result
                }

            # -------------------------
            # List Tasks
            # -------------------------
            elif any(
                keyword in query_lower
                for keyword in [
                    "list tasks",
                    "show tasks",
                    "show my tasks",
                    "my tasks",
                    "display tasks",
                    "display my tasks",
                    "view tasks",
                    "view my tasks",
                    "tasks"
                ]
            ):

                result = await self.tool_agent.list_tasks(
                    username
                )    

                return {
                    "intent": "todo",
                    "action": "list_tasks",
                    "response": result
                }

            # -------------------------
            # Update Task
            # -------------------------
            elif (
                "update task" in query_lower
                or "edit task" in query_lower
                or "rename task" in query_lower
            ):

                match = re.search(
                    r"\d+",
                    query
                )

                if not match:

                    return {
                        "intent": "todo",
                        "action": "update_task",
                        "response": (
                            "Please provide a valid task ID."
                        )
                    }

                task_id = int(
                    match.group()
                )

                new_task = re.sub(
                    r"(update task|edit task|rename task)",
                    "",
                    query,
                    flags=re.IGNORECASE
                )

                new_task = re.sub(
                    r"\d+",
                    "",
                    new_task
                ).strip()

                result = await self.tool_agent.update_task(
                    username,
                    task_id,
                    new_task
                )

                return {
                    "intent": "todo",
                    "action": "update_task",
                    "response": result
                }

            # -------------------------
            # Delete Task
            # -------------------------
            elif any(
                keyword in query_lower
                for keyword in [
                    "delete task",
                    "remove task"
                ]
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
                        username,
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

            # -------------------------
            # Complete Task
            # -------------------------
            elif any(
                keyword in query_lower
                for keyword in [
                    "complete task",
                    "finish task"
                ]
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
                        username,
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