"""
Day 50 - CAPSTONE: a complete web API with its own mini framework
You will combine: decorators, dataclasses, SQLite, regex, HTTP, type hints,
context managers, custom errors, threads and tests.

    python day_50_capstone_task_api.py          run the tests
    python day_50_capstone_task_api.py serve    start the API on port 8000

Then, in another terminal (on Windows, run these in Git Bash):
    curl -X POST localhost:8000/tasks -d '{"title": "Celebrate day 50"}'
    curl "localhost:8000/tasks?done=false"
    curl -X PATCH localhost:8000/tasks/1 -d '{"done": true}'
    curl -X DELETE localhost:8000/tasks/1
"""

import json
import re
import sqlite3
import sys
import threading
import unittest
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import asdict, dataclass
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl, urlsplit


# ---------- 1. Errors ----------
class ApiError(Exception):
    def __init__(self, status: int, message: str) -> None:
        super().__init__(message)
        self.status = status


# ---------- 2. Storage: the only part that knows SQL ----------
@dataclass
class Task:
    id: int
    title: str
    done: bool = False


class TaskStore:
    def __init__(self, path: str = ":memory:") -> None:
        # Requests arrive on many threads, so a lock guards the connection.
        self._db = sqlite3.connect(path, check_same_thread=False)
        self._lock = threading.Lock()
        with self._transaction() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY, title TEXT NOT NULL,
                done INTEGER NOT NULL DEFAULT 0)""")

    @contextmanager
    def _transaction(self) -> Iterator[sqlite3.Connection]:
        with self._lock, self._db:
            yield self._db

    @staticmethod
    def _to_task(row: tuple) -> Task:
        return Task(row[0], row[1], bool(row[2]))

    def all(self, done: bool | None = None) -> list[Task]:
        with self._transaction() as db:
            rows = db.execute(
                "SELECT id, title, done FROM tasks "
                "WHERE ? IS NULL OR done = ? ORDER BY id", (done, done)).fetchall()
        return [self._to_task(row) for row in rows]

    def get(self, task_id: int) -> Task:
        with self._transaction() as db:
            row = db.execute("SELECT id, title, done FROM tasks WHERE id = ?",
                             (task_id,)).fetchone()
        if row is None:
            raise ApiError(404, f"task {task_id} not found")
        return self._to_task(row)

    def add(self, title: str) -> Task:
        with self._transaction() as db:
            new_id = db.execute("INSERT INTO tasks (title) VALUES (?)",
                                (title,)).lastrowid
        return self.get(new_id)

    def update(self, task: Task) -> Task:
        with self._transaction() as db:
            db.execute("UPDATE tasks SET title = ?, done = ? WHERE id = ?",
                       (task.title, task.done, task.id))
        return self.get(task.id)

    def delete(self, task_id: int) -> None:
        self.get(task_id)                    # raises 404 if it is missing
        with self._transaction() as db:
            db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

    def close(self) -> None:
        self._db.close()


# ---------- 3. A mini framework: routing with decorators ----------
@dataclass
class Request:
    query: dict[str, str]
    body: Any


class App:
    def __init__(self) -> None:
        self._routes: list[tuple[str, re.Pattern[str], Callable]] = []

    def route(self, method: str, path: str) -> Callable:
        """@app.route("GET", "/tasks/<id>") turns <id> into an int argument."""
        pattern = re.compile(re.sub(r"<(\w+)>", r"(?P<\1>[0-9]{1,18})", path))

        def decorator(function: Callable) -> Callable:
            self._routes.append((method, pattern, function))
            return function
        return decorator

    def handle(self, method: str, url: str, raw_body: bytes = b"") -> tuple[int, Any]:
        """No networking in here, which makes the whole app easy to test."""
        try:
            parts = urlsplit(url)
            path_exists = False
            for route_method, pattern, function in self._routes:
                match = pattern.fullmatch(parts.path)
                if not match:
                    continue
                path_exists = True
                if route_method == method:
                    request = Request(dict(parse_qsl(parts.query)),
                                      self._parse_json(raw_body))
                    ids = {k: int(v) for k, v in match.groupdict().items()}
                    return function(request, **ids)
            if path_exists:
                raise ApiError(405, "method not allowed")
            raise ApiError(404, "no such page")
        except ApiError as error:
            return error.status, {"error": str(error)}

    @staticmethod
    def _parse_json(raw: bytes) -> Any:
        try:
            return json.loads(raw) if raw else {}
        except ValueError:
            raise ApiError(400, "body is not valid JSON") from None


# ---------- 4. The API itself ----------
def check_fields(body: Any) -> dict[str, Any]:
    if not isinstance(body, dict) or body.keys() - {"title", "done"}:
        raise ApiError(400, "send an object with only title and done")
    if "title" in body and not (isinstance(body["title"], str) and body["title"].strip()):
        raise ApiError(400, "title must be non-empty text")
    if "done" in body and not isinstance(body["done"], bool):
        raise ApiError(400, "done must be true or false")
    return body


def create_app(store: TaskStore) -> App:
    app = App()

    @app.route("GET", "/tasks")
    def list_tasks(request: Request) -> tuple[int, Any]:
        choices = {None: None, "true": True, "false": False}
        wanted = request.query.get("done")
        if wanted not in choices:
            raise ApiError(400, "done must be true or false")
        return 200, [asdict(task) for task in store.all(choices[wanted])]

    @app.route("POST", "/tasks")
    def create_task(request: Request) -> tuple[int, Any]:
        fields = check_fields(request.body)
        if fields.keys() != {"title"}:
            raise ApiError(400, "send only a title")
        return 201, asdict(store.add(fields["title"].strip()))

    @app.route("GET", "/tasks/<task_id>")
    def get_task(request: Request, task_id: int) -> tuple[int, Any]:
        return 200, asdict(store.get(task_id))

    @app.route("PATCH", "/tasks/<task_id>")
    def update_task(request: Request, task_id: int) -> tuple[int, Any]:
        task = store.get(task_id)
        for name, value in check_fields(request.body).items():
            setattr(task, name, value)
        return 200, asdict(store.update(task))

    @app.route("DELETE", "/tasks/<task_id>")
    def delete_task(request: Request, task_id: int) -> tuple[int, Any]:
        store.delete(task_id)
        return 200, {"deleted": task_id}

    return app


# ---------- 5. The web server ----------
def make_handler(app: App) -> type[BaseHTTPRequestHandler]:
    class Handler(BaseHTTPRequestHandler):
        def respond(self) -> None:
            length = int(self.headers.get("Content-Length") or 0)
            status, data = app.handle(self.command, self.path, self.rfile.read(length))
            body = json.dumps(data).encode() + b"\n"
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        do_GET = do_POST = do_PATCH = do_DELETE = respond
    return Handler


def serve(port: int = 8000) -> None:
    store = TaskStore(str(Path(__file__).parent / "tasks.db"))
    server = ThreadingHTTPServer(("127.0.0.1", port), make_handler(create_app(store)))
    print(f"Running on http://127.0.0.1:{port}/tasks - press Ctrl+C to stop")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped")
    finally:
        server.server_close()
        store.close()


# ---------- 6. Tests ----------
class ApiTests(unittest.TestCase):
    def setUp(self) -> None:
        store = TaskStore()
        self.addCleanup(store.close)
        self.app = create_app(store)

    def call(self, method: str, url: str, data: Any = None) -> tuple[int, Any]:
        return self.app.handle(method, url, b"" if data is None else json.dumps(data).encode())

    def test_full_life_of_a_task(self) -> None:
        status, task = self.call("POST", "/tasks", {"title": " Learn Python "})
        self.assertEqual((status, task), (201, {"id": 1, "title": "Learn Python", "done": False}))
        self.assertEqual(self.call("PATCH", "/tasks/1", {"done": True})[1]["done"], True)
        self.assertEqual(self.call("DELETE", "/tasks/1")[0], 200)
        self.assertEqual(self.call("GET", "/tasks/1")[0], 404)

    def test_filter_by_done(self) -> None:
        for title in ("a", "b"):
            self.call("POST", "/tasks", {"title": title})
        self.call("PATCH", "/tasks/2", {"done": True})
        for query, titles in [("", ["a", "b"]), ("?done=true", ["b"]), ("?done=false", ["a"])]:
            with self.subTest(query=query):
                tasks = self.call("GET", f"/tasks{query}")[1]
                self.assertEqual([task["title"] for task in tasks], titles)

    def test_bad_requests(self) -> None:
        cases = [("POST", "/tasks", {}, 400), ("POST", "/tasks", {"title": "  "}, 400),
                 ("POST", "/tasks", [1], 400), ("GET", "/tasks?done=maybe", None, 400),
                 ("GET", "/nope", None, 404), ("DELETE", "/tasks", None, 405)]
        for method, url, data, expected in cases:
            with self.subTest(method=method, url=url, data=data):
                self.assertEqual(self.call(method, url, data)[0], expected)
        self.assertEqual(self.app.handle("POST", "/tasks", b"{oops")[0], 400)


if __name__ == "__main__":
    if sys.argv[1:] == ["serve"]:
        serve()
    else:
        unittest.main(verbosity=2)

# YOUR TURN - make it your own
# 1. Add due dates and sort by them.
# 2. Add users and API keys, so that people see only their own tasks.
# 3. Rebuild it with FastAPI, write a small web page for it, put it online.
#
# Congratulations, you finished all 50 days!
