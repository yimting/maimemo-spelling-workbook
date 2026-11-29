#!/usr/bin/env python3
"""MaiMemo Spelling Workbook - Local & Docker HTTP Service."""
import json
import os
import re
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

PAGE = Path(__file__).with_name("maimemo_spelling_check.html")
HOST = os.environ.get("HOST", "127.0.0.1")
PORT = int(os.environ.get("PORT", "18736"))
MAIMEMO_TOKEN = os.environ.get("MAIMEMO_TOKEN", "").strip()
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
        if self.path == "/api/config":
            return self.reply(200, {"has_server_token": bool(MAIMEMO_TOKEN)})
        if self.path != "/":
            return self.reply(404, {})
        self.reply(200, PAGE.read_bytes(), "text/html; charset=utf-8")

    def do_POST(self):
        if self.path not in ("/api/progress", "/api/today"):
            return self.reply(404, {})
        # CSRF 防御：验证请求 Origin 是否匹配当前的 Host
        origin = self.headers.get("Origin", "")
        host = self.headers.get("Host", "")
        if origin and host and origin not in (f"http://{host}", f"https://{host}"):
            return self.reply(403, {})
        auth = self.headers.get("Authorization", "")
        token = auth.removeprefix("Bearer ").strip()
        if not token or token == "env":
            token = MAIMEMO_TOKEN
        if not token or not re.fullmatch(r"[A-Za-z0-9._~+/=-]{1,2048}", token):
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
        sys.exit(f"端口 {PORT} 已被占用，请关闭冲突程序或修改端口环境变量后重试。")
    display_host = "127.0.0.1" if HOST in ("0.0.0.0", "") else HOST
    origin = f"http://{display_host}:{PORT}"
    print(f"墨墨拼写练习服务已启动：{origin}（按 Ctrl+C 可停止）", flush=True)
    if not os.environ.get("NO_BROWSER"):
        try:
            webbrowser.open(origin)
        except Exception:
            pass
    with server:
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
