# -*- coding: utf-8 -*-
"""Payzi Live – TikTok için SADE ve PROFESYONEL video şablonu (koyu zemin, cam kartlar, ince tipografi, ilerleme çubuğu).
render_pro_videos([(item, mp4_path, poster_jpg_path)]) -> 1080x1920 dikey video."""
import pathlib, subprocess
from content import PAL
from render import brk, HERE, LOGO_ROUND, LOGO_WIDE, PANDA, FINE_TXT
from scenes import clean_item, FPS

def T(txt, size, color="#fff", weight=800, anim="up", k=0, extra=""):
    return (f'<div class="t fit" data-in="{anim}" data-k="{k}" '
            f'style="font-size:{size}px;font-weight:{weight};color:{color};{extra}">{txt}</div>')

def IMG(src, w, k=0, idle="float", extra=""):
    return f'<img src="{src}" data-in="pop" data-k="{k}" data-idle="{idle}" style="width:{w}px;{extra}">'

def kicker(txt, p, k=0):
    return (f'<div data-in="up" data-k="{k}" style="display:flex;align-items:center;gap:22px;color:{p["hi"]};'
            f'font-weight:800;font-size:40px;letter-spacing:10px">'
            f'<span style="width:70px;height:4px;background:{p["hi"]};border-radius:2px"></span>{txt}'
            f'<span style="width:70px;height:4px;background:{p["hi"]};border-radius:2px"></span></div>')

def glass(inner, p, k=1, pad="44px 48px"):
    return (f'<div class="glass" data-in="up" data-k="{k}" style="width:900px;box-sizing:border-box;padding:{pad};'
            f'background:linear-gradient(160deg,rgba(255,255,255,.10),rgba(255,255,255,.04));'
            f'border:2px solid rgba(255,255,255,.16);border-radius:44px;box-shadow:0 30px 80px rgba(0,0,0,.45)">{inner}</div>')

def build(it):
    it = clean_item(it)
    p = PAL[it["pal"]]; L = it["layout"]; l1, l2 = it["l1"], it["l2"]
    sc = []
    # 1) açılış
    sc.append((2.8, IMG(PANDA, 620, 0) + kicker("PAYZI LIVE", p, 1)
               + T(brk(l1) if len(l1) > 16 else l1, 96, "#fff", 800, "up", 2, "line-height:1.12")))
    # 2) ana başlık
    s2 = kicker("SENİ BEKLİYOR", p, 0) if L in ("hero", "panda") else kicker("REHBER", p, 0)
    s2 += T(brk(l2) if len(l2) > 12 else l2, 150, p["hi"], 900, "up", 1, "line-height:1.06;font-style:italic")
    if it.get("sub"): s2 += T(brk(it["sub"]), 52, "rgba(255,255,255,.82)", 600, "up", 3)
    sc.append((3.2, s2))
    # 3) içerik
    if L in ("steps", "tips"):
        lab = "ADIM" if L == "steps" else "İPUCU"; n = len(it["cards"])
        for i, (a, b) in enumerate(it["cards"], 1):
            inner = (f'<div style="font-size:200px;font-weight:900;line-height:1;color:{p["hi"]};opacity:.95">{i:02d}</div>'
                     + T(brk(a) if len(a) > 18 else a, 84, "#fff", 800, "none", 0, "margin-top:10px;line-height:1.12")
                     + T(brk(b) if len(b) > 26 else b, 48, "rgba(255,255,255,.78)", 600, "none", 0, "margin-top:22px"))
            sc.append((3.2, kicker(f"{lab} {i} / {n}", p, 0) + glass(inner, p, 1, "40px 48px")))
    elif L == "faq":
        for i, (a, b) in enumerate(it["cards"], 1):
            inner = T(brk(b) if len(b) > 24 else b, 62, "#fff", 700, "none", 0, "line-height:1.25")
            sc.append((3.6, kicker("SIKÇA SORULAN", p, 0)
                       + T(brk(a) if len(a) > 16 else a, 96, p["hi"], 900, "up", 1, "line-height:1.08;font-style:italic")
                       + glass(inner, p, 3)))
    else:
        rows = "".join(
            f'<div data-in="up" data-k="{j+1}" class="glass" style="width:900px;box-sizing:border-box;display:flex;align-items:center;gap:30px;'
            f'padding:36px 44px;border-radius:40px;background:linear-gradient(160deg,rgba(255,255,255,.10),rgba(255,255,255,.04));'
            f'border:2px solid rgba(255,255,255,.16)"><span style="flex:none;width:26px;height:26px;border-radius:50%;background:{p["hi"]};'
            f'box-shadow:0 0 24px {p["hi"]}"></span><span class="fit" style="font-size:62px;font-weight:800;text-align:left;white-space:nowrap">{x}</span></div>'
            for j, x in enumerate(it["pills"]))
        sc.append((4.0, IMG(PANDA, 400, 0) + rows))
    # 4) final
    sc.append((3.6, IMG(PANDA, 560, 0) + IMG(LOGO_WIDE, 700, 1, "none")
               + T("Linki profilde bulabilirsin", 54, p["hi"], 800, "up", 2)
               + T(FINE_TXT, 32, "rgba(255,255,255,.6)", 600, "up", 3)))
    return p, sc

def page(it):
    p, sc = build(it)
    start, tl, body = 0.0, [], ""
    for d, h in sc:
        body += f'<div class="sc" data-start="{start}" data-dur="{d}">{h}</div>'
        tl.append((start, d)); start += d
    total = start; n = len(tl)
    segw = (1080 - 120 - (n - 1) * 10) / n
    prog = "".join(f'<div class="seg" data-i="{i}" style="position:absolute;left:{60 + i * (segw + 10)}px;top:64px;width:{segw}px;height:8px;border-radius:4px;background:rgba(255,255,255,.22);overflow:hidden">'
                   f'<div class="fill" style="width:100%;height:100%;background:#fff;transform-origin:left;transform:scaleX(0)"></div></div>' for i in range(n))
    html = f'''<!doctype html><html lang="tr"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,600;0,700;0,800;0,900;1,800;1,900&display=swap">
<style>body{{margin:0}}
.sc{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:44px;text-align:center;padding:150px 60px 250px;box-sizing:border-box;opacity:0}}
.t{{line-height:1.1;white-space:nowrap}} .sc>*{{opacity:0}} .glass>*{{opacity:1}}</style></head><body>
<div id="stage" style="position:relative;width:1080px;height:1920px;overflow:hidden;color:#fff;font-family:Montserrat,sans-serif;background:#07040f">
<div id="g1" style="position:absolute;left:-300px;top:-250px;width:1500px;height:1500px;border-radius:50%;background:radial-gradient(circle,{p["frame"]}66 0%,transparent 62%)"></div>
<div id="g2" style="position:absolute;left:-200px;top:950px;width:1400px;height:1400px;border-radius:50%;background:radial-gradient(circle,{p["hi"]}30 0%,transparent 60%)"></div>
<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:90px 90px"></div>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,transparent 45%,rgba(0,0,0,.55) 100%)"></div>
{prog}
<img src="{LOGO_ROUND}" style="position:absolute;left:60px;top:100px;width:110px;height:110px;filter:drop-shadow(0 4px 18px rgba(0,0,0,.5))">
<div style="position:absolute;right:60px;top:128px;font-size:30px;font-weight:700;letter-spacing:4px;color:rgba(255,255,255,.7)">18+</div>
<div id="cam" style="position:absolute;inset:0">{body}</div></div></body></html>'''
    return html, tl, total, p["frame"]

SETUP_JS = """(cfg) => {
  const A = []; const EASE = 'cubic-bezier(.2,.8,.2,1)';
  const add = (el, kf, opt) => { const a = el.animate(kf, Object.assign({fill: 'both', easing: 'ease-out'}, opt)); a.pause(); A.push(a); return a; };
  document.querySelectorAll('.fit').forEach(el => { let fs = parseFloat(el.style.fontSize); while (el.getBoundingClientRect().width > 820 && fs > 24) { fs -= 2; el.style.fontSize = fs + 'px'; } });
  add(document.getElementById('cam'), [{scale: 1}, {scale: 1.035}], {duration: cfg.total * 1000, easing: 'linear'});
  add(document.getElementById('g1'), [{translate: '0 0'}, {translate: '120px 80px'}], {duration: cfg.total * 1000, easing: 'linear'});
  add(document.getElementById('g2'), [{translate: '0 0'}, {translate: '-120px -60px'}], {duration: cfg.total * 1000, easing: 'linear'});
  const scs = [...document.querySelectorAll('.sc')];
  document.querySelectorAll('.fill').forEach((f, i) => {
    const s = scs[i], T = parseFloat(s.dataset.start) * 1000, D = parseFloat(s.dataset.dur) * 1000;
    add(f, [{transform: 'scaleX(0)'}, {transform: 'scaleX(1)'}], {duration: D, delay: T, easing: 'linear'});
  });
  scs.forEach(s => {
    const T = parseFloat(s.dataset.start) * 1000, D = parseFloat(s.dataset.dur) * 1000, X = 350;
    add(s, [{opacity: 0}, {opacity: 1, offset: .08}, {opacity: 1, offset: 1 - X / D}, {opacity: 0}], {duration: D, delay: T, easing: 'ease-in-out'});
    s.querySelectorAll(':scope > *').forEach(el => {
      const k = parseFloat(el.dataset.k || 0), dl = T + 120 + k * 240, m = el.dataset.in || 'up';
      if (m === 'none') { el.style.opacity = 1; return; }
      const kf = m === 'pop' ? [{scale: .85, opacity: 0}, {scale: 1, opacity: 1}] : [{translate: '0 70px', opacity: 0}, {translate: '0 0', opacity: 1}];
      add(el, kf, {duration: 750, delay: dl, easing: EASE});
      if (el.dataset.idle === 'float') add(el, [{translate: '0 0'}, {translate: '0 -16px'}], {duration: 1800, iterations: Infinity, direction: 'alternate', easing: 'ease-in-out', delay: dl + 750});
    });
  });
  window.__A = A; return A.length;
}"""

def render_pro_videos(jobs):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(viewport={"width": 1080, "height": 1920})
        for it, mp4, poster in jobs:
            html, tl, total, fr = page(it)
            tmp = HERE / "_tmpp.html"; tmp.write_text(html, encoding="utf-8")
            pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle")
            try: pg.evaluate("async()=>{await document.fonts.ready}")
            except Exception: pass
            pg.evaluate(SETUP_JS, {"total": total, "fr": fr})
            pathlib.Path(mp4).parent.mkdir(parents=True, exist_ok=True)
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                                   "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", f"{total:.2f}",
                                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                                   "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(mp4)], stdin=subprocess.PIPE)
            n = int(total * FPS); pf = int((tl[1][0] + 2.0) * FPS)
            for f in range(n):
                pg.evaluate("ms=>window.__A.forEach(a=>{a.currentTime=ms})", f * 1000.0 / FPS)
                img = pg.screenshot(type="jpeg", quality=90)
                if f == pf: pathlib.Path(poster).write_bytes(img)
                ff.stdin.write(img)
            ff.stdin.close()
            if ff.wait() != 0: raise RuntimeError("ffmpeg başarısız")
            tmp.unlink(missing_ok=True)
        br.close()
