from __future__ import annotations

import asyncio
import time

from app.db import get_connection
from app.models import User
from micro_engine.app import App
from micro_engine.request import Request

app = App()


@app.route("/", "GET")
async def home(_request: Request) -> str:
    return "Micro-Engine is running."


@app.route("/health", "GET")
async def health(_request: Request) -> str:
    return "ok"


@app.route("/slow", "GET")
async def slow(_request: Request) -> str:
    await asyncio.sleep(0.5)
    return "slow ok"


@app.route("/demo/orm", "GET")
async def demo_orm(_request: Request) -> str:

    def _save() -> None:
        conn = get_connection()
        try:
            user = User(username=f"demo_{time.time():.6f}", password="demo")
            user.save(conn)
        finally:
            conn.close()

    await asyncio.to_thread(_save)
    return "user saved (see vault.db)"
