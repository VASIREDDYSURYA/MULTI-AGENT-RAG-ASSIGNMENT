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
        task: str
    ):
        result = await self.todo_tool.add_task(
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

    async def list_tasks(self):
        result = await self.todo_tool.list_tasks()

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

        for task in tasks_data:
            formatted_tasks.append(
                {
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
        task_id: int,
        task: str
    ):
        result = await self.todo_tool.update_task(
            task_id,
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

    async def delete_task(
        self,
        task_id: int
    ):
        result = await self.todo_tool.delete_task(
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

    async def complete_task(
        self,
        task_id: int
    ):
        result = await self.todo_tool.complete_task(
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
    
    async def update_task(
        self,
        task_id: int,
        new_task: str
    ):
        result = await self.todo_tool.update_task(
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