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

    async def list_tasks(self):
        try:
            async with Client(
                self.server_url
            ) as client:
                result = (
                    await client.call_tool(
                        "list_tasks",
                        {}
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
        task_id: int,
        task: str
    ):
        try:
            async with Client(
                self.server_url
            ) as client:
                result = (
                    await client.call_tool(
                        "update_task",
                        {
                            "task_id": task_id,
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
                f"Update task failed: {exc}"
            )

            return {
                "success": False,
                "message": (
                    "Unable to update "
                    "the requested task."
                )
            }

    async def delete_task(
        self,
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

    async def complete_task(
        self,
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
        
    async def update_task(
        self,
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