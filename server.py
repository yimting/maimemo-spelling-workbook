#!/usr/bin/env python3
"""MaiMemo & Eudic Spelling Workbook - Local & Docker HTTP Service."""
import html
import json
import os
import re
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener

PAGE = Path(__file__).with_name("maimemo_spelling_check.html")
HOST = os.environ.get("HOST", "127.0.0.1")
PORT = int(os.environ.get("PORT", "18736"))
MAIMEMO_TOKEN = os.environ.get("MAIMEMO_TOKEN", "").strip()
EUDIC_TOKEN = os.environ.get("EUDIC_TOKEN", "").strip()
EUDIC_LANGUAGE = os.environ.get("EUDIC_LANGUAGE", "en").strip() or "en"
API = "https://open.maimemo.com/open/api/v1/memo/study/"
EUDIC_API = "https://api.frdic.com/api/open/v1/studylist/"
POS_RE = re.compile(r"^((?:n|v|vt|vi|adj|adv|prep|conj|pron|int|art|num|aux|pl)\.(?:\s*/\s*(?:n|v|vt|vi|adj|adv|prep|conj|pron|int|art|num|aux|pl)\.)*)\s*(.*)$", re.I)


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
    return {"source": "maimemo", "items": sorted(by_id.values(), key=lambda item: item["order"]), "capped": capped}


def normalize_eudic_auth(token):
    token = token.strip()
    if not token:
        return ""
    if token.startswith("NIS ") or token.startswith("Bearer "):
        return token
    return "NIS " + token


def eudic_request(token, path, params=None):
    query = ("?" + urlencode(params)) if params else ""
    request = Request(EUDIC_API + path + query, headers={
        "Authorization": normalize_eudic_auth(token),
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0 (compatible; SpellingWorkbook/1.0)",
    })
    with build_opener(NoRedirect()).open(request, timeout=15) as response:
        result = json.load(response)
    if not isinstance(result, dict):
        raise ValueError("Invalid Eudic API response")
    return result


def clean_eudic_exp(raw_exp):
    if not raw_exp:
        return "", ""
    text = re.sub(r"<br\s*/?>", "；", str(raw_exp), flags=re.I)
    text = html.unescape(re.sub(r"<[^>]+>", "", text))
    text = re.sub(r"\s+", " ", text).strip(" ；;,\n\r\t")
    match = POS_RE.match(text)
    if match:
        pos = match.group(1).strip()
        zh = match.group(2).strip(" ；;:") or text
        return pos, zh
    return "", text


def make_cloze(word, context_line):
    if not context_line or not word:
        return ""
    text = html.unescape(re.sub(r"<[^>]+>", "", str(context_line))).strip()
    if not text:
        return ""
    cloze, count = re.subn(r"\b" + re.escape(word) + r"\b", "___", text, flags=re.I)
    return cloze if count else ""


def eudic_categories(token, language="en"):
    lang = (language or EUDIC_LANGUAGE).strip() or "en"
    result = eudic_request(token, "category", {"language": lang})
    raw = result.get("data")
    if not isinstance(raw, list):
        raise ValueError("Invalid Eudic category list")
    cats = []
    seen = set()
    for item in raw:
        if not isinstance(item, dict):
            continue
        cid = str(item.get("id", "")).strip()
        name = str(item.get("name", "")).strip() or ("我的生词本" if cid == "0" else f"单词本 {cid}")
        if not cid or cid in seen:
            continue
        seen.add(cid)
        cats.append({"id": cid, "name": name, "language": str(item.get("language") or lang)})
    if "0" not in seen:
        cats.insert(0, {"id": "0", "name": "我的生词本", "language": lang})
    return {"categories": cats, "language": lang}


def _fetch_eudic_category_page(token, category_id, language, page, page_size=100):
    try:
        return eudic_request(token, "words", {
            "category_id": category_id,
            "language": language,
            "page": page,
            "page_size": page_size,
        })
    except HTTPError as err:
        if err.code not in (404, 405):
            raise
        return eudic_request(token, "words/" + quote(str(category_id), safe=""), {
            "language": language,
            "page": page,
            "page_size": page_size,
        })


def eudic_words(token, category_id="0", language="en", category_name=""):
    lang = (language or EUDIC_LANGUAGE).strip() or "en"
    cid = str(category_id if category_id is not None else "0").strip() or "0"
    if cid == "__all__":
        targets = eudic_categories(token, lang)["categories"]
        label = "全部词本"
    else:
        label = (category_name or "").strip() or ("我的生词本" if cid == "0" else f"单词本 {cid}")
        targets = [{"id": cid, "name": label}]

    seen = {}
    items_out = []
    capped = False
    order = 0

    for target in targets:
        tid = target["id"]
        tname = target["name"]
        for page in range(51):
            result = _fetch_eudic_category_page(token, tid, lang, page, 100)
            batch = result.get("data")
            if not isinstance(batch, list):
                raise ValueError("Invalid Eudic words list")
            for entry in batch:
                if not isinstance(entry, dict):
                    continue
                word = str(entry.get("word") or "").strip()
                if not word:
                    continue
                norm = word.lower()
                if norm in seen:
                    continue
                seen[norm] = True
                order += 1
                pos, zh = clean_eudic_exp(entry.get("exp") or "")
                phon = str(entry.get("phon") or "").strip()
                cloze_en = make_cloze(word, entry.get("context_line") or "")
                items_out.append({
                    "word": word,
                    "order": order,
                    "finished": False,
                    "first_response": "",
                    "pos": pos,
                    "zh": zh,
                    "phon": phon,
                    "cloze_en": cloze_en,
                    "category_name": tname,
                })
            if len(batch) < 100:
                break
            if page == 50:
                capped = True

    return {
        "source": "eudic",
        "category_id": cid,
        "category_name": label,
        "language": lang,
        "items": items_out,
        "capped": capped,
    }


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, status, body, kind="application/json"):
        if kind == "application/json":
            body = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def read_json_body(self):
        length = int(self.headers.get("Content-Length") or "0")
        if length <= 0:
            return {}
        if length > 65536:
            raise ValueError("Body too large")
        raw = self.rfile.read(length)
        return json.loads(raw.decode("utf-8")) if raw else {}

    def do_GET(self):
        if self.path == "/api/config":
            return self.reply(200, {
                "has_server_token": bool(MAIMEMO_TOKEN),
                "has_eudic_server_token": bool(EUDIC_TOKEN),
                "eudic_language": EUDIC_LANGUAGE,
            })
        if self.path != "/":
            return self.reply(404, {})
        self.reply(200, PAGE.read_bytes(), "text/html; charset=utf-8")

    def do_POST(self):
        if self.path not in ("/api/progress", "/api/today", "/api/eudic/categories", "/api/eudic/words"):
            return self.reply(404, {})
        # CSRF 防御：验证请求 Origin 是否匹配当前的 Host
        origin = self.headers.get("Origin", "")
        host = self.headers.get("Host", "")
        if origin and host and origin not in (f"http://{host}", f"https://{host}"):
            return self.reply(403, {})

        is_eudic = self.path.startswith("/api/eudic/")
        auth = self.headers.get("Authorization", "").strip()
        if auth.startswith("Bearer "):
            token = auth.removeprefix("Bearer ").strip()
        else:
            token = auth
        if not token or token == "env":
            token = EUDIC_TOKEN if is_eudic else MAIMEMO_TOKEN
        pattern = r"[A-Za-z0-9._~+/= -]{1,2048}" if is_eudic else r"[A-Za-z0-9._~+/=-]{1,2048}"
        if not token or not re.fullmatch(pattern, token):
            return self.reply(401, {})

        try:
            if self.path == "/api/today":
                result = today(token)
            elif self.path == "/api/progress":
                result = progress(token)
            elif self.path == "/api/eudic/categories":
                body = self.read_json_body()
                result = eudic_categories(token, body.get("language", EUDIC_LANGUAGE))
            else:
                body = self.read_json_body()
                result = eudic_words(
                    token,
                    category_id=body.get("category_id", "0"),
                    language=body.get("language", EUDIC_LANGUAGE),
                    category_name=body.get("category_name", ""),
                )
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
    print(f"拼写练习服务已启动：{origin}（按 Ctrl+C 可停止）", flush=True)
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
