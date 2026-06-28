import re
import logging
from groq import Groq

from app.utils.config import settings

logger = logging.getLogger("multi_agent_rag")


class IntentClassifier:
    def __init__(self):
        self.client = Groq(
            api_key=settings.GROQ_API_KEY
        )

        self.model_name = "llama-3.1-8b-instant"

    def classify(
        self,
        query: str
    ) -> str:
        """
        Classify incoming request into:
        - rag
        - weather
        - todo
        """

        try:
            system_prompt = """
Classify the user request into exactly one category.

Valid categories:

rag
weather
todo

Return only the category name.
No explanation.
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
                        "content": query
                    }
                ],
                temperature=0
            )

            intent = (
                response
                .choices[0]
                .message
                .content
                .strip()
                .lower()
            )

            if intent in [
                "rag",
                "weather",
                "todo"
            ]:
                logger.info(
                    f"LLM classified intent as {intent}"
                )
                return intent

            raise ValueError(
                f"Invalid intent returned: {intent}"
            )

        except Exception as exc:
            logger.warning(
                f"LLM intent classification failed: {exc}"
            )

            return self._rule_based_fallback(
                query
            )

    def _rule_based_fallback(
        self,
        query: str
    ) -> str:
        """
        Fallback classifier.
        """

        query = query.lower()

        weather_keywords = [
            "weather",
            "temperature",
            "rain",
            "forecast",
            "climate"
        ]

        todo_keywords = [
            "todo",
            "task",
            "tasks",
            "remind",
            "add task",
            "create task",
            "new task",
            "list tasks",
            "show tasks",
            "delete task",
            "remove task",
            "complete task",
            "finish task"
        ]

        if any(
            keyword in query
            for keyword in weather_keywords
        ):
            return "weather"

        if any(
            keyword in query
            for keyword in todo_keywords
        ):
            return "todo"

        return "rag"