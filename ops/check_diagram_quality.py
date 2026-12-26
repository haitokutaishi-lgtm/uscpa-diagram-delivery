#!/usr/bin/env python3
"""図解の原稿（topic-spec v2）が配信できる品質かを自動で確かめる。通らない原稿は配信予定に入らず、配信もされない。

使い方:
  python3 ops/check_diagram_quality.py <slug> [<slug> ...]   # 問題を一覧で出す（1つでもあれば終了コード1）

ここで確かめられるのは「必要なものがそろっているか」と「書かれた計算式の答えが合うか」まで。
説明や会計基準の正しさは、作る人が出典と照らして確かめる。
基準の考え方は .cursor/skills/uscpa-far-diagram-quality/SKILL.md を参照。
"""
from __future__ import annotations

import ast
import difflib
import html
import json
import operator
import re
import sys
from pathlib import Path

SPECS = Path("schedule/topic-specs")
MANIFEST = Path("ops/diagram-publish-manifest.json")
STYLES = Path("ops/diagram_v2_styles.css")

NEED_SECTIONS = {"map": "全体図", "read": "問題文の読み方", "points": "差がつく論点", "traps": "引っかけ", "mc": "確認問題", "check": "チェック"}
VISUALS = {"colbars", "splitbar", "matrix", "ruler", "timeline", "taccount_map"}
BANNED = ["頻出", "よく出る", "Becker", "ベッカー", "アビタス", "Abitus", "Gleim", "所要時間", "覚えろ", "しろ。"]
MIN_TEXT = 6500
# どの回にも使える案内文。毎回同じ文になるので使わない
GENERIC_POST = ["全体図で整理", "誤答の理由と処理の違い", "自動で答え合わせ", "復習しましょう", "確認しましょう", "このページでできること"]

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.USub: operator.neg}


def calc(expr: str) -> float:
    """四則演算だけを計算する。"""
    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return n.value
        if isinstance(n, ast.BinOp) and type(n.op) in OPS:
            return OPS[type(n.op)](ev(n.left), ev(n.right))
        if isinstance(n, ast.UnaryOp) and type(n.op) in OPS:
            return OPS[type(n.op)](ev(n.operand))
        raise ValueError(f"使えない式: {expr}")
    return ev(ast.parse(expr, mode="eval"))


def plain(s: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s or ""))).strip()


def post_lines(post: dict) -> list[str]:
    return [post.get("headline", ""), post.get("story", ""), *post.get("highlights", [])]


def check_post(spec: dict, slug: str, others: dict[str, dict]) -> list[str]:
    p, ng = spec.get("post") or {}, []
    for k in ("name", "headline", "story", "highlights", "start"):
        if not p.get(k):
            ng.append(f"案内文に {k} がない")
    if ng:
        return ng
    if not 12 <= len(p["headline"]) <= 60:
        ng.append(f"案内文の見出しは12〜60字（今 {len(p['headline'])}字）")
    if not 40 <= len(p["story"]) <= 160:
        ng.append(f"案内文の導入は40〜160字（今 {len(p['story'])}字）")
    if not 2 <= len(p["highlights"]) <= 3:
        ng.append("案内文の見どころは2〜3個")
    lines = post_lines(p)
    concrete = [x for x in lines if re.search(r"[\d$]|[A-Za-z]{4,}", x)]
    if len(concrete) < 2:
        ng.append("案内文に具体的な数字か問題文の英語が足りない（見出し・導入・見どころのうち2つ以上）")
    for x in lines:
        ng += [f"案内文がどの回にも使える文になっている: {x}" for g in GENERIC_POST if g in x]
        for o_slug, o in others.items():
            for y in post_lines(o.get("post") or {}):
                if len(x) >= 12 and len(y) >= 12 and difflib.SequenceMatcher(None, x, y).ratio() > 0.75:
                    ng.append(f"案内文が {o_slug} とほぼ同じ: {x}")
    return ng


def check(slug: str, specs_dir: Path = SPECS, check_html: bool = True) -> list[str]:
    path = specs_dir / f"{slug}.json"
    if not path.is_file():
        return ["topic-spec がない"]
    spec = json.loads(path.read_text(encoding="utf-8"))
    ng: list[str] = []
    if spec.get("version") != 2:
        return ["v2 の原稿ではない"]
    if not spec.get("rich"):
        return ["2026-12 の品質基準で作られていない（\"rich\": true がない）"]
    secs = {s["id"]: s for s in spec["sections"]}
    ng += [f"「{v}」の章（id: {k}）がない" for k, v in NEED_SECTIONS.items() if k not in secs]
    if ng:
        return ng
    blocks = [b for s in spec["sections"] for b in s.get("blocks", [])]
    of = lambda t: [b for b in blocks if b["type"] == t]
    raw = json.dumps(spec["sections"], ensure_ascii=False)

    # 図と、理由の説明
    kinds = {b["type"] for b in blocks if b["type"] in VISUALS} | ({"svg"} if "<svg" in raw else set())
    if len(kinds) < 2:
        ng.append(f"論点に合う図が足りない（棒グラフ・帯・2軸の表・時系列・SVGなどを2種類以上。今 {sorted(kinds)}）")
    first = "".join(plain(b.get("html", "")) for b in secs["map"]["blocks"] if b["type"] == "html" and "<svg" not in b["html"])
    if len(first) < 60:
        ng.append("全体図に、なぜそうなるかの説明がない（60字以上）")
    if not of("read") or any(len(b["keys"]) < 3 for b in of("read")):
        ng.append("問題文の読み方に、色で示す言葉が3つ以上必要")
    for b in of("read"):
        for n, w, _ in b["keys"]:
            if f'class="k{n}"' not in b["stem"]:
                ng.append(f"問題文に色 k{n}（{w}）がない")

    # 差がつく論点・引っかけ
    pts = of("point")
    if len(pts) < 3:
        ng.append(f"差がつく論点は3つ以上（今 {len(pts)}）")
    if any(not b.get("rule_html") or not b.get("calc_html") for b in pts):
        ng.append("差がつく論点に、ルールか具体例がないものがある")
    if raw.count("こう間違える") + sum(bool(b.get("miss_html")) for b in pts) < len(pts):
        ng.append("「こう間違える」がない論点がある")
    rows = sum(len(b["rows"]) for b in of("traps"))
    if not 6 <= rows <= 9:
        ng.append(f"引っかけは6〜9行（今 {rows}）")

    # 確認問題
    mcs = of("mcq")
    if len(mcs) < 4:
        ng.append(f"英語MCは4問以上（今 {len(mcs)}）")
    need: list[tuple[str, float]] = []
    for b in mcs:
        lab = b["label"]
        if len(b.get("why") or []) != 4 or len(b["choices"]) != 4 or b.get("ok") not in range(4):
            ng.append(f"{lab}: 選択肢ごとの理由（why 4つ）と正解の番号（ok）が必要")
            continue
        if not b["why"][b["ok"]].startswith("正解です") or f"正解：{'ABCD'[b['ok']]}" not in b["answer_html"]:
            ng.append(f"{lab}: 正解の番号と解説が合っていない")
        if any(len(plain(w)) < 15 for w in b["why"]):
            ng.append(f"{lab}: 理由が一言だけの選択肢がある（15字以上）")
        if len(plain(b["stem"])) < 70 or not b.get("ja_html"):
            ng.append(f"{lab}: 問題文が短すぎるか、和訳がない")
        need += [(lab, float(x.replace(",", ""))) for x in re.findall(r"\$([\d,]+)", b["choices"][b["ok"]])]
    if mcs and len({b.get("ok") for b in mcs}) < 3:
        ng.append("正解の記号が偏っている（4問で3種類以上に散らす）")
    if not any("複合" in b["label"] for b in mcs):
        ng.append("複合問題がない（label に「複合」）")
    if not of("tbs"):
        ng.append("TBS形式の問題がない")
    for b in of("tbs"):
        for r in b["rows"]:
            if "ans" not in r:
                continue
            if not r.get("wrong"):
                ng.append(f"TBS「{r['label']}」: よくある間違いごとの説明（wrong）がない")
            if "options" in r and set(r["options"]) != {r["ans"], *(r.get("wrong") or {})}:
                ng.append(f"TBS「{r['label']}」: 選択肢と説明が一致しない")
            if not isinstance(r["ans"], str):
                need.append((r["label"], float(r["ans"])))

    # 計算
    got = []
    for expr, want in (spec.get("knowledge") or {}).get("calc_checks") or []:
        v = calc(expr)
        got.append(float(want))
        if abs(v - want) > 0.5:
            ng.append(f"計算が合わない: {expr} = {v:g}（原稿は {want:g}）")
    for lab, v in need:
        if v and not any(abs(v - g) < 0.5 for g in got):
            ng.append(f"{lab}: 正解 {v:,.0f} の計算式が knowledge.calc_checks にない")
    if "$" in plain(json.dumps([b["stem"] for b in mcs])) and spec.get("subject", "FAR") == "FAR" and len(got) < 8:
        ng.append(f"計算の確認は8つ以上（今 {len(got)}）")

    # チェック・全体
    if raw.count("whyq") < 3 or not of("checklist") or len(of("checklist")[0]["items"]) < 4:
        ng.append("最後の章に、理由を説明させる問いが3つと、チェック項目が4つ以上必要")
    if not (spec.get("knowledge") or {}).get("sources"):
        ng.append("出典（knowledge.sources）がない")
    whole = json.dumps({k: spec[k] for k in ("meta", "post", "sections")}, ensure_ascii=False)
    ng += [f"使わない言葉がある: {w}" for w in BANNED if w in whole]

    others = {}
    for p in specs_dir.glob("*.json"):
        if p.stem != slug and not p.name.startswith("_"):
            others[p.stem] = json.loads(p.read_text(encoding="utf-8"))
    ng += check_post(spec, slug, others)

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from generate_diagram_v2 import build_html
    page = build_html(spec, STYLES.read_text(encoding="utf-8"))
    text = plain(re.sub(r"<(style|script)\b.*?</\1>", "", page, flags=re.S))
    if len(text) < MIN_TEXT:
        ng.append(f"内容が薄い（本文 {len(text):,}字。{MIN_TEXT:,}字以上）")
    if check_html:
        src = {r["slug"]: r["source"] for r in json.loads(MANIFEST.read_text(encoding="utf-8"))}.get(slug)
        if not src:
            ng.append("ops/diagram-publish-manifest.json に登録がない")
        elif not Path(src).is_file() or Path(src).read_text(encoding="utf-8") != page:
            ng.append(f"{src} が原稿の内容と違う（generate_diagram_v2.py で作り直す）")
    return ng


def main() -> int:
    bad = 0
    for slug in sys.argv[1:]:
        ng = check(slug)
        bad += bool(ng)
        print(f"{'NG' if ng else 'OK'} {slug}")
        for x in ng:
            print(f"   - {x}")
    return 1 if bad or len(sys.argv) < 2 else 0


if __name__ == "__main__":
    raise SystemExit(main())
