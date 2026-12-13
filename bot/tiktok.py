# -*- coding: utf-8 -*-
"""Payzi Live – günlük TikTok paketi: 5 hareketli video + açıklama metni + telefonda açılan indirme sayfası.
TikTok'a otomatik paylaşım YOK (TikTok onayı gerekir); bu betik her sabah paketi hazırlar, paylaşımı kişi yapar.
Çıktı: docs/index.html (GitHub Pages), docs/img/*.jpg ve docs/vid/*.mp4 (13-20 sn sahneli dikey video)
"""
import datetime as dt, html, os, pathlib, re, shutil, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from post import pick, check_safe, texts_of, TR
from scenes_pro import render_pro_videos as render_scene_videos

TIMES = ["11:00", "13:30", "16:00", "19:00", "21:30"]
TAGS = "#PayziLive #canlıyayın #yayıncı #payzi #canlıyayıncı"

def tiktok_caption(it):
    cap = re.sub(r"Linki almak için DM['’]den LİNK yazman yeterli\.", "Linki profilde bulabilirsin.", it["cap"])
    cap = re.sub(r"DM['’]den LİNK yaz\w*", "profildeki linke bak", cap)
    return f"{cap}\n\nDetaylar için profildeki linke bak.\n18+ | Başvuru koşulları geçerlidir.\n\n{TAGS}"

def main():
    date = dt.datetime.now(TR).date()
    if len(sys.argv) > 1: date = dt.date.fromisoformat(sys.argv[1])
    out = ROOT / "docs"; img = out / "img"
    if img.exists(): shutil.rmtree(img)
    img.mkdir(parents=True, exist_ok=True)
    vid = out / "vid"
    if vid.exists(): shutil.rmtree(vid)
    vid.mkdir(parents=True, exist_ok=True)
    jobs, cards = [], []
    for s in range(5):
        it = pick(date, s)
        cap = tiktok_caption(it)
        check_safe(texts_of(it) + " " + cap)
        fn = f"tiktok_{s+1}.jpg"
        jobs.append((it, img / fn))
        cards.append((s, fn, cap))
    render_scene_videos([(it, vid / (jpg.stem + ".mp4"), jpg) for it, jpg in jobs])
    h = []
    for s, fn, cap in cards:
        c = html.escape(cap)
        h.append(f'''<section class="c"><div class="t">{s+1}. gönderi · önerilen saat {TIMES[s]}</div>
<video src="vid/{fn[:-4]}.mp4?v={date}" poster="img/{fn}" controls playsinline loop muted preload="metadata"></video>
<a class="b" href="vid/{fn[:-4]}.mp4" download="payzi_{date}_{s+1}.mp4">Videoyu indir</a>
<textarea id="t{s}" readonly rows="7">{c}</textarea>
<button class="b" onclick="cp({s})">Metni kopyala</button></section>''')
    page = f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Payzi TikTok paketi</title><style>
body{{margin:0;background:#12051f;color:#fff;font-family:system-ui,sans-serif;padding:16px;max-width:520px;margin:auto}}
h1{{font-size:20px}} .c{{background:#241036;border-radius:16px;padding:14px;margin:18px 0}} .t{{font-weight:700;margin-bottom:8px}}
video{{width:100%;border-radius:12px;display:block;background:#000}} textarea{{width:100%;box-sizing:border-box;margin-top:10px;border-radius:10px;border:0;padding:10px;font:14px system-ui}}
.b{{display:block;width:100%;box-sizing:border-box;text-align:center;background:#c24bff;color:#fff;border:0;border-radius:10px;padding:12px;margin-top:10px;font:600 15px system-ui;text-decoration:none}}
.n{{font-size:13px;opacity:.8}}</style></head><body>
<h1>Payzi TikTok paketi · {date.strftime("%d.%m.%Y")}</h1>
<p class="n">Her sabah yenilenir. Videoyu indir, TikTok'ta yükle, metni kopyalayıp açıklamaya yapıştır. Müziği TikTok'tan sen seç.</p>
{"".join(h)}
<script>function cp(i){{var t=document.getElementById("t"+i);t.select();t.setSelectionRange(0,99999);
try{{navigator.clipboard.writeText(t.value)}}catch(e){{document.execCommand("copy")}}alert("Kopyalandı")}}</script></body></html>'''
    (out / "index.html").write_text(page, encoding="utf-8")
    (out / ".nojekyll").write_text("")
    print("TikTok paketi hazır:", out / "index.html")

if __name__ == "__main__":
    main()
