#!/usr/bin/env python3
"""解き方解説を、専用チャンネルへ月・木に1本ずつ投稿する。

順番は tokikata/schedule.json の並びどおり（解説版→復習版→次のテーマ）。どこまで出したかは tokikata/state.json。
投稿しない条件：schedule.json が無い／enabled が false／start_date より前／今日すでに投稿済み／全部投稿済み。
使い方:
  python ops/tokikata_post.py                 # 次の1本を投稿（定期実行）
  python ops/tokikata_post.py --mode preview  # 次の1本の文面を表示するだけ
  python ops/tokikata_post.py --mode check    # ウェブフックの接続だけ確認（投稿しない）
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

JST = timezone(timedelta(hours=9))
UA = "camp-tokikata-delivery/1.0"
BASE = "https://haitokutaishi-lgtm.github.io/diagram-site/topics"
WEBHOOK_RE = re.compile(r"https://((ptb|canary)\.)?discord(app)?\.com/api/(v\d+/)?webhooks/\d+/[\w-]+$")
REACTIONS = {
    "full": "✅ 自力で解けた　🤔 途中で止まった　📌 あとで解く",
    "review": "✅ 3問とも正解　🤔 間違えた問題あり　📌 あとで解く",
}


def sequence(data: dict) -> list[tuple[dict, str]]:
    return [(t, kind) for t in data["topics"] for kind in ("full", "review")]


def key(topic: dict, kind: str) -> str:
    return f"{topic['slug']}:{kind}"


def page_slug(topic: dict, kind: str) -> str:
    return f"tokikata-{topic['slug']}" + ("-review" if kind == "review" else "")


def build(topic: dict, kind: str) -> dict:
    p = topic[kind]
    if kind == "full":
        lines = [f"🧩 **FAR解き方解説｜{topic['name']}**", "", f"**{p['headline']}**", p["story"], "", "**今回の見どころ**"]
        lines += [f"・{h}" for h in p["highlights"]]
        lines += ["", "先に自分で解いてから、解説を開いてみてください。"]
        title, desc = "問題を解いてみる", "答えを入力すると、解き方の手順と、間違えやすいところが見られます。"
    else:
        lines = [f"🔁 **FAR解き方解説 復習版｜{topic['name']}**", "", f"**{p['headline']}**", "", "**今回の3問**"]
        lines += [f"{i}. {h}" for i, h in enumerate(p["highlights"], 1)]
        lines += ["", f"手順を忘れていたら、先に解説版へ：<{BASE}/{page_slug(topic, 'full')}/>"]
        title, desc = "復習版の3問を解く", "数字も条件も、解説版とは違う問題です。"
    lines += ["", REACTIONS[kind]]
    content = "\n".join(lines)
    if len(content) > 1900:
        raise SystemExit(f"文面が長すぎます: {len(content)}字")
    return {
        "content": content,
        "embeds": [{
            "title": f"{topic['name']}｜{title}",
            "description": desc,
            "url": f"{BASE}/{page_slug(topic, kind)}/",
            "color": 0xF5B921,
        }],
        "allowed_mentions": {"parse": []},
    }


def http_get(url: str) -> tuple[int, bytes]:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except urllib.error.URLError:
        return 0, b""


def send(webhook: str, payload: dict, image: Path) -> None:
    import requests

    body = json.loads(json.dumps(payload))
    files = None
    if image.is_file():
        body["embeds"][0]["image"] = {"url": "attachment://problem.png"}
        files = {"file1": ("problem.png", image.read_bytes(), "image/png")}
    try:
        r = requests.post(webhook, params={"wait": "true"}, data={"payload_json": json.dumps(body, ensure_ascii=False)},
                          files=files, timeout=60, headers={"User-Agent": UA})
    except requests.RequestException as e:
        # 例外の本文にはURLが入るので、種類だけ出す
        raise SystemExit(f"::error::Discord への投稿に失敗しました（{type(e).__name__}）") from None
    if not 200 <= r.status_code < 300:
        raise SystemExit(f"::error::Discord への投稿に失敗しました（HTTP {r.status_code}）")


def check(webhook: str) -> int:
    if not WEBHOOK_RE.fullmatch(webhook):
        print("::error::DISCORD_WEBHOOK_URL_TOKIKATA が空か、Discord のウェブフックURLの形ではありません")
        return 1
    code, raw = http_get(webhook)
    if code != 200:
        print(f"::error::ウェブフックに接続できません（HTTP {code}）")
        return 1
    d = json.loads(raw)
    print(f"接続OK 名前={d.get('name')} アイコン={'あり' if d.get('avatar') else 'なし'}（投稿はしていません）")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("post", "preview", "check"), default="post")
    ap.add_argument("--dir", type=Path, default=Path("tokikata"))
    args = ap.parse_args()
    webhook = os.environ.get("DISCORD_WEBHOOK_URL_TOKIKATA", "").strip()
    if args.mode == "check":
        return check(webhook)

    sched = args.dir / "schedule.json"
    if not sched.is_file():
        print("schedule.json がまだ無いので、何もしません。")
        return 0
    data = json.loads(sched.read_text(encoding="utf-8"))
    state_path = args.dir / "state.json"
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.is_file() else {"posted": []}
    done = {p["key"] for p in state["posted"]}
    item = next(((t, k) for t, k in sequence(data) if key(t, k) not in done), None)

    if args.mode == "preview":
        print(build(*item)["content"] if item else "全部投稿済みです。")
        return 0
    if not data.get("enabled"):
        print("enabled が false なので、投稿しません。")
        return 0
    if item is None:
        print("::warning::解き方解説は全部投稿済みです。次のテーマを足すか、定期実行を止めてください。")
        return 0

    now = datetime.now(JST)
    today = now.date().isoformat()
    scheduled = os.environ.get("GITHUB_EVENT_NAME") == "schedule"
    if today < data["start_date"]:
        print(f"開始日 {data['start_date']} の前なので、投稿しません。")
        return 0
    if scheduled and now.weekday() not in (0, 3):
        print("月・木ではないので、投稿しません（実行が日付をまたいで遅れた場合）。")
        return 0
    if any(p["date"] == today for p in state["posted"]):
        print("今日の分は投稿済みです。")
        return 0
    nine = now.replace(hour=9, minute=0, second=0, microsecond=0)
    if scheduled and now < nine:
        wait = (nine - now).total_seconds()
        print(f"9:00 まで {int(wait)} 秒待ちます。", flush=True)
        time.sleep(wait)

    topic, kind = item
    payload = build(topic, kind)
    slug = page_slug(topic, kind)
    code, _ = http_get(f"{BASE}/{slug}/")
    if code != 200:
        print(f"::error::ページが開けないので投稿しません（HTTP {code}）: {slug}")
        return 1
    if not WEBHOOK_RE.fullmatch(webhook):
        print("::error::DISCORD_WEBHOOK_URL_TOKIKATA が未設定か、形が違います")
        return 1
    send(webhook, payload, args.dir / "images" / f"{slug}.png")
    state["posted"].append({"key": key(topic, kind), "date": today})
    state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"投稿しました: {topic['name']}（{'解説版' if kind == 'full' else '復習版'}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
