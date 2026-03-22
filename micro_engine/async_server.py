from __future__ import annotations

import asyncio
import socket

from app.db import get_connection
from app.models import RequestLog

from .app import App
from .http_util import build_response
from .middleware import TimingContext
from .request import Request

HOST = "127.0.0.1"
PORT = 8080
BUFFER_SIZE = 4096

_log_lock = asyncio.Lock()


async def _log_request(request: Request, elapsed: float, status: int) -> None:
    async with _log_lock:

        def _write() -> None:
            conn = get_connection()
            try:
                row = RequestLog(
                    path=request.path or "",
                    method=request.method or "",
                    time_taken=elapsed,
                    status_code=status,
                )
                row.save(conn)
            finally:
                conn.close()

        await asyncio.to_thread(_write)


async def _handle_connection(conn: socket.socket, addr: tuple[str, int], app: App) -> None:
    loop = asyncio.get_running_loop()
    try:
        print(f"Connected by {addr}")
        raw = await loop.sock_recv(conn, BUFFER_SIZE)
        request_text = raw.decode("utf-8", errors="replace")
        print("\n--- Raw Request ---")
        print(request_text)
        print("--- End Request ---\n")

        request = Request(request_text)
        print("Parsed Request:")
        print(f"Method: {request.method}")
        print(f"Path: {request.path}")
        print(f"Headers: {request.headers}")

        with TimingContext() as timer:
            status, body = await app.handle(request)
        print(f"Response: {status} ({timer.elapsed:.4f}s)")
        await _log_request(request, timer.elapsed, status)
        await loop.sock_sendall(conn, build_response(status, body))
    finally:
        conn.close()


async def run_async_server(app: App) -> None:
    loop = asyncio.get_running_loop()
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.setblocking(False)
    server.bind((HOST, PORT))
    server.listen(128)
    print(f"Listening on http://{HOST}:{PORT} (async)")

    try:
        while True:
            conn, addr = await loop.sock_accept(server)
            asyncio.create_task(_handle_connection(conn, addr, app))
    finally:
        server.close()
