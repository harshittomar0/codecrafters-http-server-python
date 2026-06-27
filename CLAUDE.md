# HTTP Server — CodeCrafters Challenge

## Project
From-scratch HTTP/1.1 server in Python via the [CodeCrafters challenge](https://app.codecrafters.io/courses/http-server/overview).
Entry point: `app/main.py`. Submit with `codecrafters submit`.

## Rules
- **No banned libraries.** Only `socket`, `threading`, `os`, `sys`, and bare-metal Python built-ins.
  Banned: `http.server`, `socketserver`, `flask`, `django`, `fastapi`, `requests`, `httpx`, `aiohttp`, `asyncio` streams.
- This is a learning project — coach mode applies (see global CLAUDE.md).

## Coaching rules for this project
- Python = coach mode. Don't give full solutions. Hints, nudges, leading questions only.
- If a concept rabbit hole goes more than ~3 levels deep *away* from the HTTP server challenge, pull back and redirect.
- Always call out dead code (unused imports, commented-out blocks, dead functions).
- End every session by asking me to explain what I built.

## Stage tracker
- [x] Bind to a port
- [x] Respond with 200
- [x] Extract URL path
- [x] Respond with body
- [ ] Read headers
- [ ] Concurrent connections
