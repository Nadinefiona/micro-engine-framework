from __future__ import annotations

import inspect
from typing import Any

from .request import Request
from .router import Router


class App:
    def __init__(self) -> None:
        self.router = Router()

    def route(self, path: str, method: str):
        return self.router.route(path, method)

    async def handle(self, request: Request) -> tuple[int, str]:
        key = (request.method.upper(), request.path)
        handler = self.router.routes.get(key)
        if handler is None:
            return 404, "Not Found"
        if inspect.iscoroutinefunction(handler):
            result = await handler(request)
        else:
            result = handler(request)
        if inspect.isawaitable(result):
            result = await result
        return 200, result if isinstance(result, str) else str(result)
