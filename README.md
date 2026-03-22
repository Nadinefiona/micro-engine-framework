# Micro-Engine

Layout: `micro_engine/` (server, parser, router, ORM) and `app/` (models, routes). Uses the standard library only.

## Run

```bash
python main.py
```

First run creates `vault.db`.

```bash
curl http://127.0.0.1:8080/
curl http://127.0.0.1:8080/health
curl http://127.0.0.1:8080/demo/orm
```

Socket-only listener (prints requests, no HTTP response body from this mode):

```bash
python run_socket.py
```

Parallel load test (Git Bash):

```bash
for i in 1 2 3 4 5 6 7 8 9 10; do curl -s http://127.0.0.1:8080/slow & done; wait
```
