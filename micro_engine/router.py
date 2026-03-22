from __future__ import annotations


class Router:
    def __init__(self) -> None:
        self.routes: dict[tuple[str, str], object] = {}

    def route(self, path: str, method: str):
        method_upper = method.upper()

        def decorator(func):
            self.routes[(method_upper, path)] = func
            return func

        return decorator
