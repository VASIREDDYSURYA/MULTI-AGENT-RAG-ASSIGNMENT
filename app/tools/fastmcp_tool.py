import logging

from fastmcp import Client

logger = logging.getLogger(
    "multi_agent_rag"
)


class FastMCPTool:

    def __init__(self):
        self.server_url = (
            "http://127.0.0.1:8001/sse"
        )

    async def add_task(
        self,
        username: str,
        task: str
    ):
        try:
            async with Client(
                self.server_url
            ) as client:

                result = (
                    await client.call_tool(
                        "add_task",
                        {
                            "username": username,
                            "task": task
                        }
                    )
                )

            return {
                "success": True,
                "data": result
            }

        except Exception as exc:

            logger.exception(
                f"Add task failed: {exc}"
            )

            return {
                "success": False,
                "message": (
                    "Todo service is "
                    "currently unavailable."
                )
            }

    async def list_tasks(
        self,
        username: str
    ):
        try:
            async with Client(
                self.server_url
            ) as client:

                result = (
                    await client.call_tool(
                        "list_tasks",
                        {
                            "username": username
                        }
                    )
                )

            return {
                "success": True,
                "data": result
            }

        except Exception as exc:

            logger.exception(
                f"List task failed: {exc}"
            )

            return {
                "success": False,
                "message": (
                    "Unable to retrieve "
                    "tasks at the moment."
                )
            }

    async def update_task(
        self,
        username: str,
        task_id: int,
        new_task: str
    ):
        try:
            async with Client(
                self.server_url
            ) as client:

                result = (
                    await client.call_tool(
                        "update_task",
                        {
                            "username": username,
                            "task_id": task_id,
                            "new_task": new_task
                        }
                    )
                )

            return {
                "success": True,
                "data": result
            }

        except Exception as exc:

            logger.exception(
                f"Update task failed: {exc}"
            )

            return {
                "success": False,
                "message": (
                    "Unable to update "
                    "the requested task."
                )
            }

    async def complete_task(
        self,
        username: str,
        task_id: int
    ):
        try:
            async with Client(
                self.server_url
            ) as client:

                result = (
                    await client.call_tool(
                        "complete_task",
                        {
                            "username": username,
                            "task_id": task_id
                        }
                    )
                )

            return {
                "success": True,
                "data": result
            }

        except Exception as exc:

            logger.exception(
                f"Complete task failed: {exc}"
            )

            return {
                "success": False,
                "message": (
                    "Unable to complete "
                    "the requested task."
                )
            }

    async def delete_task(
        self,
        username: str,
        task_id: int
    ):
        try:
            async with Client(
                self.server_url
            ) as client:

                result = (
                    await client.call_tool(
                        "delete_task",
                        {
                            "username": username,
                            "task_id": task_id
                        }
                    )
                )

            return {
                "success": True,
                "data": result
            }

        except Exception as exc:

            logger.exception(
                f"Delete task failed: {exc}"
            )

            return {
                "success": False,
                "message": (
                    "Unable to delete "
                    "the requested task."
                )
            }