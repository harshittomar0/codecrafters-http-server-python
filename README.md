[![progress-banner](https://backend.codecrafters.io/progress/http-server/3e333c87-c433-45ce-856c-12a776c49829)](https://app.codecrafters.io/users/harshittomar0?r=2qF)

This is a starting point for Python solutions to the
["Build Your Own HTTP server" Challenge](https://app.codecrafters.io/courses/http-server/overview).

[HTTP](https://en.wikipedia.org/wiki/Hypertext_Transfer_Protocol) is the
protocol that powers the web. In this challenge, you'll build a HTTP/1.1 server
that is capable of serving multiple clients.

Along the way you'll learn about TCP servers,
[HTTP request syntax](https://www.w3.org/Protocols/rfc2616/rfc2616-sec5.html),
and more.

**Note**: If you're viewing this repo on GitHub, head over to
[codecrafters.io](https://codecrafters.io) to try the challenge.

# Passing the first stage

The entry point for your HTTP server implementation is in `app/main.py`. Study
and uncomment the relevant code, and then run the command below to execute the
tests on our servers:

```sh
codecrafters submit
```

Time to move on to the next stage!

---

## Learning Rules — Libraries You Must NOT Use

This is a from-scratch build. Using any of the following libraries defeats the purpose of the exercise:

| Library | Why it's banned |
|---|---|
| `http.server` | Python's built-in HTTP server — it does exactly what you're meant to build |
| `socketserver` | Wraps raw sockets into a ready-made server — hides all the interesting parts |
| `flask` / `django` / `fastapi` | Full web frameworks — no learning here, just configuration |
| `requests` / `httpx` / `aiohttp` | HTTP client libraries — unrelated but also off-limits |
| `urllib.request` / `http.client` | Higher-level HTTP abstractions — use raw `socket` instead |
| `asyncio` streams / `trio` | Async I/O frameworks — implement concurrency yourself with `threading` first |

**Only allowed:** `socket`, `threading`, `os`, `sys`, and other bare-metal Python built-ins.

The whole point: **you are the framework**.

---

# Stage 2 & beyond

Note: This section is for stages 2 and beyond.

1. Ensure you have `uv` installed locally
1. Run `./your_program.sh` to run your program, which is implemented in
   `app/main.py`.
1. Run `codecrafters submit` to submit your solution to CodeCrafters. Test
   output will be streamed to your terminal.
