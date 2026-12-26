"""Checks a running Mnemostroma. Usage: check.py first|again|broken|restored (run it with the installed Python)."""
import asyncio
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

import mnemostroma
from mcp import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client
from mcp.client.streamable_http import streamablehttp_client
from mnemostroma.integration.common import safe_ipc_call

HOME = Path.home() / ".mnemostroma"
NOTES = {
    "ci-heron": ("The heron colony nests near the marsh lighthouse in spring.", "birds nesting by the lighthouse"),
    "ci-bread": ("Sourdough bread needs a twelve hour cold fermentation.", "baking bread with long fermentation"),
}
# Written by a version whose search is broken; the queries share no words with them.
OLD_NOTES = {
    "ci-luthier": ("The violin maker repaired a cracked spruce soundboard.", "restoring stringed musical instruments"),
    "ci-glacier": ("Glacier meltwater feeds the turquoise alpine lake.", "where do blue mountain ponds come from"),
}
PID_BEFORE = HOME / "ci-first.pid"
failed = []


def check(name, ok, info=""):
    if not ok:
        failed.append(name)
    print("OK  " if ok else "FAIL", name, ascii(info)[:300] if info != "" else "", flush=True)


def status(url, headers=None):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers or {}), timeout=20) as reply:
            return reply.status
    except urllib.error.HTTPError as error:
        return error.code
    except OSError as error:
        return repr(error)


async def step(name, call):
    """Runs one check; an exception is a failed check, not the end of the run."""
    try:
        ok, info = await asyncio.wait_for(call(), 90)
    except Exception as error:
        while isinstance(error, ExceptionGroup):
            error = error.exceptions[0]
        ok, info = False, repr(error)
    check(name, ok, info)


async def saved(notes=NOTES):
    left = set(notes)
    for _ in range(60):
        for note in list(left):
            found = await safe_ipc_call("ctx_get", {"session_id": note}, 30)
            if isinstance(found, dict) and found.get("session_id") == note:
                left.discard(note)
        if not left:
            break
        await asyncio.sleep(0.5)
    return not left, sorted(left)


async def write(notes=NOTES):
    for note, (text, _) in notes.items():
        await safe_ipc_call("observe", {"session_id": note, "text": text, "role": "user"}, 30)
    return True, ""


async def search():
    for note, (_, query) in NOTES.items():
        found = json.dumps(await safe_ipc_call("ctx_semantic", {"query": query}, 60))
        if note not in found:
            return False, f"{note} not found by: {query}"
    return True, ""


async def use_mcp(transport):
    async with transport as streams:
        async with ClientSession(streams[0], streams[1]) as client:
            await client.initialize()
            tools = [tool.name for tool in (await client.list_tools()).tools]
            reply = await client.call_tool("ctx_semantic", {"query": NOTES["ci-heron"][1]})
            text = "".join(getattr(part, "text", "") for part in reply.content)
            return len(tools) == 12 and not reply.isError and "ci-heron" in text, f"{len(tools)} tools"


async def search_old():
    for note, (_, query) in OLD_NOTES.items():
        found = await safe_ipc_call("ctx_semantic", {"query": query}, 60)
        ids = [item.get("session_id") for item in found]
        if note not in ids[:3]:
            return False, f"{note} not in {ids[:5]}"
    return True, ""


async def main(phase):
    print("version", mnemostroma.__version__, "| python", sys.version.split()[0], "|", sys.platform)
    if phase == "broken":
        await step("write old notes", lambda: write(OLD_NOTES))
        await step("old notes are in memory", lambda: saved(OLD_NOTES))
        return bool(failed)
    if phase == "restored":
        await step("old notes are found by meaning", search_old)
        return bool(failed)
    deadline = time.monotonic() + 30  # one for all ports: the daemon may still be starting
    for name, port in (("read API", 8762), ("SSE", 8765), ("observe", 8766), ("MCP HTTP", 8768)):
        code = status(f"http://127.0.0.1:{port}/health")
        while code != 200 and time.monotonic() < deadline:
            time.sleep(1)
            code = status(f"http://127.0.0.1:{port}/health")
        check(f"{name} answers on {port}", code == 200, code)
    code = status("http://127.0.0.1:8768/mcp")
    check("MCP without a token is refused", code == 401, code)
    pid = (HOME / "daemon.pid").read_text().strip() if (HOME / "daemon.pid").exists() else ""
    check("daemon.pid is there", bool(pid), pid)
    if phase == "first":
        PID_BEFORE.write_text(pid)
        await step("write through IPC", write)
    else:
        before = PID_BEFORE.read_text() if PID_BEFORE.exists() else ""
        check("the daemon is a new process", bool(before and pid and before != pid), f"{before} -> {pid}")
        PID_BEFORE.write_text(pid)
    await step("notes are in memory" + (" after a restart" if phase == "again" else ""), saved)
    await step("search by meaning", search)

    async def over_http():
        token = (HOME / "sse_token").read_text().strip()
        return await use_mcp(streamablehttp_client(
            "http://127.0.0.1:8768/mcp", headers={"Authorization": f"Bearer {token}"}))

    async def over_stdio():
        return await use_mcp(stdio_client(StdioServerParameters(
            command=sys.executable, args=["-m", "mnemostroma", "mcp"])))

    await step("MCP over HTTP", over_http)
    await step("MCP over stdio", over_stdio)
    print("FAILED:", len(failed), failed)
    return bool(failed)


sys.exit(asyncio.run(main(sys.argv[1])))
