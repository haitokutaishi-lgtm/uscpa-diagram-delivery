#!/usr/bin/env python3
"""図解のページをブラウザで開き、答え合わせ・誤答の説明・スマホ幅の表示を確かめる（playwright と Chrome が必要）。
使い方: python3 ops/verify_diagram_page.py [--out=画像の保存先] <slug> ...
「はみ出し [0]」「エラー []」で、途中で止まらなければ合格。--out を付けると 375px 幅の全体画像を保存する。"""
import json
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
D=Path(__file__).resolve().parent.parent
args=sys.argv[1:];out=Path(args.pop(0)[6:]) if args and args[0].startswith("--out=") else None
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome')
    for slug in args:
        sp=json.loads((D/f"schedule/topic-specs/{slug}.json").read_text());bl=[x for s in sp["sections"] for x in s["blocks"]]
        mcs=[x for x in bl if x["type"]=="mcq"];t=[x for x in bl if x["type"]=="tbs"][0]
        for w in (375,900):
            g=b.new_page(viewport={'width':w,'height':850});errs=[];g.on('pageerror',lambda e:errs.append(str(e)));g.goto((D/f"publish-html/{slug}.html").as_uri());g.wait_for_timeout(1200)
            el=g.locator('table.tbs input, table.tbs select')
            def put(i,v):
                if "options" in t["rows"][i]: el.nth(i).select_option(str(v))
                else: el.nth(i).fill(str(v))
            n=0
            if w==375:
                for i,r in enumerate(t["rows"]):
                    for v,m in r["wrong"].items():
                        for j,q in enumerate(t["rows"]): put(j,v if j==i else q["ans"])
                        g.click('.tbs-check');assert m in g.inner_text('.tbs-msg'),(slug,r["label"],v);n+=1
            for j,q in enumerate(t["rows"]): put(j,q["ans"])
            g.click('.tbs-check');res=g.inner_text('.tbs-result')
            for i,m in enumerate(mcs):
                bt=g.locator('.pick').nth(i).locator('button')
                for k in range(4): bt.nth(k).click()
                assert g.locator('.pick').nth(i).locator('button.ok').count()==1 and bt.nth(m["ok"]).get_attribute('class')=='ok'
            g.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
            ov=g.evaluate("[document.documentElement.scrollWidth-innerWidth,...[...document.querySelectorAll('main *')].filter(e=>e.scrollWidth-e.clientWidth>1&&getComputedStyle(e).display!='inline'&&!e.closest('svg')).map(e=>e.className+':'+(e.scrollWidth-e.clientWidth))]")
            print(slug,w,res,'誤答',n,'はみ出し',ov,'エラー',errs,len(g.inner_text('body')))
            if w==375 and out:
                g.screenshot(path=str(out/f"{slug}.png"),full_page=True)
            g.close()
    b.close()
