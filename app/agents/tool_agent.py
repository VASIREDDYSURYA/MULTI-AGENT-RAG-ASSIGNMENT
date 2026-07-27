import json

from app.tools.weather_tool import WeatherTool
from app.tools.fastmcp_tool import FastMCPTool


class ToolAgent:

    def __init__(self):
        self.weather_tool = WeatherTool()
        self.todo_tool = FastMCPTool()

    async def get_weather(
        self,
        city: str = None
    ):
        return self.weather_tool.get_current_weather(
            city
        )

    async def add_task(
        self,
        username: str,
        task: str
    ):
        result = await self.todo_tool.add_task(
            username,
            task
        )

        if not result["success"]:
            return result

        return {
            "success": True,
            "message": (
                result["data"]
                .content[0]
                .text
            )
        }

    async def list_tasks(
        self,
        username: str
    ):
        result = await self.todo_tool.list_tasks(
            username
        )

        if not result["success"]:
            return result

        raw_tasks = (
            result["data"]
            .content[0]
            .text
        )

        tasks_data = json.loads(
            raw_tasks
        )

        formatted_tasks = []

        for index, task in enumerate(tasks_data, start=1):
            formatted_tasks.append(
                {
                    "task_number": index,
                    "id": task[0],
                    "task": task[1],
                    "completed": bool(task[2])
                }
            )

        return {
            "success": True,
            "tasks": formatted_tasks
        }

    async def update_task(
        self,
        username: str,
        task_id: int,
        new_task: str
    ):
        result = await self.todo_tool.update_task(
            username,
            task_id,
            new_task
        )

        if not result["success"]:
            return result

        return {
            "success": True,
            "message": (
                result["data"]
                .content[0]
                .text
            )
        }

    async def complete_task(
        self,
        username: str,
        task_id: int
    ):
        result = await self.todo_tool.complete_task(
            username,
            task_id
        )

        if not result["success"]:
            return result

        return {
            "success": True,
            "message": (
                result["data"]
                .content[0]
                .text
            )
        }

    async def delete_task(
        self,
        username: str,
        task_id: int
    ):
        result = await self.todo_tool.delete_task(
            username,
            task_id
        )

        if not result["success"]:
            return result

        return {
            "success": True,
            "message": (
                result["data"]
                .content[0]
                .text
            )
        }