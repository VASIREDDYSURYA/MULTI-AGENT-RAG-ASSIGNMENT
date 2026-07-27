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
        username TEXT NOT NULL,
        task TEXT NOT NULL,
        completed INTEGER DEFAULT 0
    )
    """)

    conn.commit()
    conn.close()


init_db()


@mcp.tool()
def add_task(
    username: str,
    task: str
):
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO todos(
            username,
            task
        )
        VALUES(?, ?)
        """,
        (
            username,
            task
        )
    )

    conn.commit()
    conn.close()

    return f"Task added: {task}"


@mcp.tool()
def list_tasks(
    username: str
):
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            id,
            task,
            completed
        FROM todos
        WHERE username=?
        """,
        (username,)
    )

    tasks = cursor.fetchall()

    conn.close()

    return tasks


@mcp.tool()
def update_task(
    username: str,
    task_id: int,
    new_task: str
):
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE todos
        SET task=?
        WHERE
            id=?
        AND username=?
        """,
        (
            new_task,
            task_id,
            username
        )
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return (
            "Task not found or you are not "
            "authorized to update it."
        )

    conn.close()

    return (
        f"Task {task_id} updated successfully."
    )


@mcp.tool()
def complete_task(
    username: str,
    task_id: int
):
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE todos
        SET completed=1
        WHERE
            id=?
        AND username=?
        """,
        (
            task_id,
            username
        )
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return (
            "Task not found or you are not "
            "authorized to complete it."
        )

    conn.close()

    return f"Completed task {task_id}"


@mcp.tool()
def delete_task(
    username: str,
    task_id: int
):
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM todos
        WHERE
            id=?
        AND username=?
        """,
        (
            task_id,
            username
        )
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return (
            "Task not found or you are not "
            "authorized to delete it."
        )

    conn.close()

    return f"Deleted task {task_id}"


if __name__ == "__main__":
    mcp.run(
        transport="sse",
        host="127.0.0.1",
        port=8001
    )