"""見比べボード index.html。各案の名前・モチーフ元・説明は build.py の V から。usage: python3 tools/board.py"""
import pathlib, json, importlib.util
R = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('b', R / 'tools/build.py'); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
M = json.loads((R / 'shots/metrics.json').read_text())
cards = ''
for n, (k, (name, site, rid, note)) in enumerate(b.V.items(), 1):
    ok = all(M[f'{d}-{k}']['ok'] for d in ('pc', 'sp'))
    cards += f"""<section><div class="h"><span class="no">{n}</span><h2>{name}</h2><a class="go" href="{k}.html">開いてチェックしてみる →</a></div>
<p class="src">モチーフ元：<a href="https://styles.refero.design/style/{rid}">{site}（Refero）</a></p><p>{note}</p>
<div class="g"><figure class="sp"><figcaption>スマホ 開いた所</figcaption><img src="shots/sp-{k}-0.jpg" alt="" loading="lazy"></figure><figure class="sp"><figcaption>スマホ 3つチェック後</figcaption><img src="shots/sp-{k}-1.jpg" alt="" loading="lazy"></figure>
<figure><figcaption>PC 開いた所</figcaption><img src="shots/pc-{k}-0.jpg" alt="" loading="lazy"></figure></div>
<small>{'✓' if ok else '✗'} 実測：チェックで進捗が増える／再読込しても残る／横はみ出しなし／12px未満の文字なし（PC Chromium・iPhone WebKit）</small></section>"""
(R / 'index.html').write_text(f"""<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>確定申告スターターガイド 見た目5案</title><link rel="icon" href="favicon.svg">
<meta property="og:title" content="確定申告スターターガイド 見た目5案"><meta property="og:image" content="https://yukitchy.github.io/mina-kakutei-guide-01/shots/pc-c-0.jpg">
<style>body{{margin:0;background:#f6f4f3;color:#202020;font-family:"Hiragino Sans",sans-serif}}main{{max-width:1180px;margin:0 auto;padding:40px 24px 80px}}
h1{{font-size:26px;margin:0 0 8px}}.lead{{color:#6b6563;font-size:14px;line-height:1.8;margin:0 0 36px}}
section{{border-top:3px solid #202020;padding:18px 0 44px}}.h{{display:flex;align-items:center;gap:12px}}.no{{font:800 13px ui-monospace,monospace;background:#202020;color:#fff;border-radius:6px;padding:4px 9px}}
h2{{font-size:20px;margin:0}}.go{{margin-left:auto;font-weight:800;font-size:14px;color:#fff;background:#e5382b;padding:10px 16px;border-radius:999px;text-decoration:none}}
section p{{font-size:14px;color:#3d3830;margin:8px 0 14px;line-height:1.8;max-width:760px}}.src{{font-size:13px!important;color:#6b6563!important;margin-bottom:0!important}}.src a{{color:#e5382b}}
.g{{display:grid;grid-template-columns:200px 200px 1fr;gap:16px;align-items:start}}
figure{{margin:0}}figcaption{{font:700 11px ui-monospace,monospace;color:#6b6563;margin-bottom:6px;letter-spacing:.06em}}figure img{{width:100%;display:block;border:1px solid #e0dad8}}
small{{display:block;margin-top:12px;color:#1f6f78;font-size:12px}}
@media(max-width:800px){{.g{{grid-template-columns:1fr 1fr}}.g figure:not(.sp){{grid-column:1/-1}}.h{{flex-wrap:wrap}}.go{{margin-left:0}}}}</style></head><body><main>
<h1>確定申告スターターガイド 見た目5案</h1>
<p class="lead">ゆりやさんがスマホで見て、そのままチェックリストとして使うページの見た目5案です。配色は白地にトマトレッド1色で固定し、Refero から取ったモチーフで骨組みを変えています。どの案もチェックした状態がその端末に残り、進み具合が数字と形で分かります。本文は仮置きの要約版なので、案が決まったら改訂版の本文と合わせて本番にします。</p>
{cards}</main></body></html>""")
print('ok')
