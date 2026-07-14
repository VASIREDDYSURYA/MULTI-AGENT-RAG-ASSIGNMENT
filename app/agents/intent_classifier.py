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
        Classify user query into one of:
        - rag
        - weather
        - todo
        """

        # ---------- Rule-based shortcuts ----------
        shortcut = self._rule_based_shortcut(query)

        if shortcut is not None:
            logger.info(
                f"Rule-based classifier selected '{shortcut}'."
            )
            return shortcut

        # ---------- LLM Classification ----------
        try:

            system_prompt = """
You are an intent classifier.

Choose EXACTLY ONE category.

Categories:

rag
weather
todo

Definitions:

rag:
Questions about hosting, domains, SSL, email,
passwords, DNS, websites, accounts, products,
FAQ knowledge, technical support, or anything
that should be answered from the FAQ dataset.

weather:
ONLY weather, temperature, forecast,
rain, humidity, climate, wind.

todo:
Managing personal tasks such as
adding, listing, deleting,
updating or completing tasks.

Examples:

How do I activate SSL?
-> rag

How can I reset my password?
-> rag

I forgot my account password.
-> rag

How do I update WHOIS?
-> rag

What is DNS?
-> rag

Show my tasks.
-> todo

Delete task 3.
-> todo

Add a task.
-> todo

What's the weather today?
-> weather

Will it rain tomorrow?
-> weather

Temperature in Mumbai.
-> weather

Return ONLY ONE WORD.

rag
weather
todo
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
                f"Unexpected intent: {intent}"
            )

        except Exception as exc:

            logger.warning(
                f"LLM classification failed: {exc}"
            )

            return self._rule_based_fallback(
                query
            )

    def _rule_based_shortcut(
        self,
        query: str
    ):

        q = query.lower()

        weather_keywords = [
            "weather",
            "temperature",
            "forecast",
            "humidity",
            "wind",
            "rain",
            "snow",
            "climate"
        ]

        todo_keywords = [
            "task",
            "tasks",
            "todo",
            "remind",
            "add task",
            "create task",
            "new task",
            "show tasks",
            "list tasks",
            "complete task",
            "delete task",
            "remove task",
            "update task"
        ]

        faq_keywords = [
            "password",
            "reset",
            "ssl",
            "hosting",
            "domain",
            "dns",
            "email",
            "mailbox",
            "website",
            "wordpress",
            "cpanel",
            "control panel",
            "ftp",
            "renew",
            "whois",
            "backup",
            "restore",
            "account",
            "server",
            "migration",
            "security"
        ]

        if any(
            word in q
            for word in weather_keywords
        ):
            return "weather"

        if any(
            word in q
            for word in todo_keywords
        ):
            return "todo"

        if any(
            word in q
            for word in faq_keywords
        ):
            return "rag"

        return None

    def _rule_based_fallback(
        self,
        query: str
    ) -> str:
        """
        Final fallback if LLM fails.
        """

        shortcut = self._rule_based_shortcut(query)

        if shortcut is not None:
            return shortcut

        return "rag"