import sqlite3
from fastmcp import FastMCP

mcp = FastMCP("Todo Server")

DB_PATH = "data/todos.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS todos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT NOT NULL,
        completed INTEGER DEFAULT 0
    )
    """)

    conn.commit()
    conn.close()


init_db()


@mcp.tool()
def add_task(task: str):
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO todos(task) VALUES(?)",
        (task,)
    )

    conn.commit()
    conn.close()

    return f"Task added: {task}"


@mcp.tool()
def list_tasks():
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, task, completed FROM todos"
    )

    tasks = cursor.fetchall()

    conn.close()

    return tasks


@mcp.tool()
def update_task(
    task_id: int,
    task: str
):
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE todos
        SET task=?
        WHERE id=?
        """,
        (
            task,
            task_id
        )
    )

    conn.commit()
    conn.close()

    return (
        f"Updated task {task_id}: "
        f"{task}"
    )


@mcp.tool()
def delete_task(task_id: int):
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM todos WHERE id=?",
        (task_id,)
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return f"Task {task_id} does not exist."

    conn.close()

    return f"Deleted task {task_id}"


@mcp.tool()
def complete_task(task_id: int):
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE todos
        SET completed=1
        WHERE id=?
        """,
        (task_id,)
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return f"Task {task_id} does not exist."

    conn.close()

    return f"Completed task {task_id}"


@mcp.tool()
def update_task(
    task_id: int,
    new_task: str
):
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE todos
        SET task=?
        WHERE id=?
        """,
        (
            new_task,
            task_id
        )
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return f"Task {task_id} does not exist."

    conn.close()

    return (
        f"Task {task_id} updated successfully."
    )


if __name__ == "__main__":
    mcp.run(
        transport="sse",
        host="127.0.0.1",
        port=8001
    )