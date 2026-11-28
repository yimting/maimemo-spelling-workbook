#!/usr/bin/env python3
"""Open the offline workbook with a loopback connection to MaiMemo."""
import json
import re
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

PAGE = Path(__file__).with_name("maimemo_spelling_check.html")
HOST = "127.0.0.1"
PORT = 18736
ORIGIN = f"http://{HOST}:{PORT}"
API = "https://open.maimemo.com/open/api/v1/memo/study/"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def study_request(token, action, body):
    request = Request(API + action, data=json.dumps(body).encode(), headers={
        "Authorization": "Bearer " + token, "Content-Type": "application/json"
    })
    with build_opener(NoRedirect()).open(request, timeout=12) as response:
        result = json.load(response)
    if result.get("success") is False or result.get("errors"):
        raise ValueError("Study API rejected request")
    return result["data"]


def progress(token):
    data = study_request(token, "get_study_progress", {})["progress"]
    return {"finished": int(data.get("finished", 0)), "total": int(data.get("total", 0))}


def today(token):
    # The API has no cursor. Subdivide a full response by its supported filters.
    limit = 1000
    by_id = {}
    capped = False

    def collect(filters):
        nonlocal capped
        items = study_request(token, "get_today_items", {"limit": limit, **filters})["today_items"]
        if not isinstance(items, list):
            raise ValueError("Invalid study list")
        if len(items) >= limit:
            field = next((k for k in ("is_finished", "is_new") if k not in filters), None)
            if field:
                for value in (False, True):
                    collect({**filters, field: value})
                return
            capped = True
        for item in items:
            spelling = item["voc_spelling"].strip()
            if not spelling or not isinstance(item["is_finished"], bool):
                raise ValueError("Invalid study item")
            by_id[item["voc_id"]] = {
                "word": spelling, "order": int(item["order"]),
                "finished": item["is_finished"], "first_response": item.get("first_response") or ""
            }

    collect({})
    return {"items": sorted(by_id.values(), key=lambda item: item["order"]), "capped": capped}



class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, status, body, kind="application/json"):
        if kind == "application/json":
            body = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.headers.get("Host") != f"{HOST}:{PORT}" or self.path != "/":
            return self.reply(404, {})
        self.reply(200, PAGE.read_bytes(), "text/html; charset=utf-8")

    def do_POST(self):
        if self.headers.get("Host") != f"{HOST}:{PORT}" or self.headers.get("Origin") != ORIGIN:
            return self.reply(403, {})
        if self.path not in ("/api/progress", "/api/today"):
            return self.reply(404, {})
        auth = self.headers.get("Authorization", "")
        token = auth.removeprefix("Bearer ")
        if token == auth or not re.fullmatch(r"[A-Za-z0-9._~+/=-]{1,2048}", token):
            return self.reply(401, {})
        try:
            result = today(token) if self.path == "/api/today" else progress(token)
        except HTTPError as error:
            return self.reply(error.code if error.code in (401, 403, 429) else 502, {})
        except (OSError, URLError, ValueError, KeyError, TypeError):
            return self.reply(502, {})
        self.reply(200, result)


if __name__ == "__main__":
    try:
        server = ThreadingHTTPServer((HOST, PORT), Handler)
    except OSError:
        sys.exit(f"本地端口 {PORT} 已占用。请返回已打开的练习窗口，或关闭占用端口的程序后重试。")
    print(f"墨墨拼写练习　{ORIGIN}　关闭本窗口可停止服务。", flush=True)
    webbrowser.open(ORIGIN)
    with server:
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
