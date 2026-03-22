from __future__ import annotations

import socket

from .request import Request

HOST = "127.0.0.1"
PORT = 8080
BUFFER_SIZE = 4096


def run_server() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(5)
        print(f"Listening on http://{HOST}:{PORT}")

        while True:
            conn, addr = server.accept()
            with conn:
                print(f"Connected by {addr}")
                raw_request = conn.recv(BUFFER_SIZE)
                request_text = raw_request.decode("utf-8", errors="replace")
                print("\n--- Raw Request ---")
                print(request_text)
                print("--- End Request ---\n")

                request = Request(request_text)
                print("Parsed Request:")
                print(f"Method: {request.method}")
                print(f"Path: {request.path}")
                print(f"Headers: {request.headers}")
