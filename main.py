from __future__ import annotations

import asyncio

from app.db import init_db
from app.views import app
from micro_engine.async_server import run_async_server


if __name__ == "__main__":
    init_db()
    asyncio.run(run_async_server(app))
