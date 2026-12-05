"""各案を PC(1280・Chromium) と iPhone14(WebKit) で撮り、チェック3つ→進捗が増える／再読込で残る／横はみ出しなし／12px未満の文字なし を実測。usage: /usr/local/bin/python3 tools/shot.py"""
import pathlib, json
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent
MINF = "Math.min(...[...document.querySelectorAll('h1,h2,h3,p,span,b,small,td,li')].filter(e=>e.offsetParent&&e.textContent.trim()&&getComputedStyle(e).color!=='rgba(0, 0, 0, 0)').map(e=>parseFloat(getComputedStyle(e).fontSize)))"
res = {}
with sync_playwright() as p:
    for dev, eng, ctx in [('pc', p.chromium, dict(viewport={'width': 1280, 'height': 860})), ('sp', p.webkit, p.devices['iPhone 14'])]:
        b = eng.launch()
        for v in 'abcde':
            c = b.new_context(**ctx); pg = c.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto(f'file://{R}/{v}.html'); pg.wait_for_timeout(1200)
            pg.screenshot(path=str(R / f'shots/{dev}-{v}-0.jpg'), quality=82, type='jpeg')
            d0 = pg.evaluate("document.querySelector('[data-done]').textContent")
            labs = pg.locator('label[data-item]')
            for i in (0, 2, 3): labs.nth(i).click(); pg.wait_for_timeout(150)
            labs.nth(3).scroll_into_view_if_needed(); pg.evaluate("scrollBy(0,-120)"); pg.wait_for_timeout(500)
            pg.screenshot(path=str(R / f'shots/{dev}-{v}-1.jpg'), quality=82, type='jpeg')
            d1 = pg.evaluate("document.querySelector('[data-done]').textContent")
            pg.reload(); pg.wait_for_timeout(800)
            d2 = pg.evaluate("document.querySelector('[data-done]').textContent")
            m = dict(start=d0, after3=d1, afterReload=d2, total=pg.evaluate("document.querySelector('[data-total]').textContent"),
                     overflowX=pg.evaluate("document.documentElement.scrollWidth>innerWidth"), minFont=pg.evaluate(MINF), errors=errs)
            m['ok'] = d0 == '0' and d1 == '3' and d2 == '3' and not m['overflowX'] and m['minFont'] >= 12 and not errs
            res[f'{dev}-{v}'] = m; c.close()
        b.close()
(R / 'shots/metrics.json').write_text(json.dumps(res, ensure_ascii=False, indent=1))
for k, v in res.items(): print(k, v)
