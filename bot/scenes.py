# -*- coding: utf-8 -*-
"""İçerik öğesinden SAHNELİ dikey video (1080x1920, 13-20 sn) üretir.
Poster yok: açılış -> büyük başlık -> (adım/ipucu/soru sahneleri veya etiketler) -> final çağrı.
Sahneler arası geçiş, kamera yakınlaşması, parçacıklar, zıplayan karakter. Kareler Playwright ile alınır, ffmpeg'e boru ile verilir."""
import json, pathlib, subprocess
from content import PAL
from render import rays, frame, gem, brk, HERE, LOGO_ROUND, LOGO_WIDE, PANDA, FINE_TXT

FPS = 20
GOLD = "color:{hi};text-shadow:0 8px 0 #6b4200,0 16px 0 #2a1500,0 0 70px {hi}"
WHITE = "text-shadow:0 8px 0 #00000077,0 0 60px {fr}"

def t(txt, size, style="", anim="up", k=0, color=None):
    c = f"color:{color};" if color else ""
    return f'<div class="t fit" data-in="{anim}" data-k="{k}" style="font-size:{size}px;{c}{style}">{txt}</div>'

def im(src, w, anim="pop", k=0, idle="float", extra=""):
    return f'<img src="{src}" data-in="{anim}" data-k="{k}" data-idle="{idle}" style="width:{w}px;filter:drop-shadow(0 0 50px var(--fr));{extra}">'

def clean(s):
    return (s.replace("DM’den LİNK yaz, linki gönderelim", "Linki profilde bulabilirsin")
             .replace("DM’den LİNK yaz, gönderelim", "Linki profilde bulabilirsin")
             .replace("için DM’den LİNK yaz", "için profildeki linke bak")
             .replace("DM’den LİNK yaz", "Profildeki linke bak"))

def clean_item(it):
    it = dict(it)
    for k in ("l1", "l2", "sub"):
        if it.get(k): it[k] = clean(it[k])
    if it.get("cards"): it["cards"] = [(clean(a), clean(b)) for a, b in it["cards"]]
    if it.get("pills"): it["pills"] = [clean(x) for x in it["pills"]]
    return it

def build(it):
    it = clean_item(it)
    p = PAL[it["pal"]]; L = it["layout"]; l1, l2 = it["l1"], it["l2"]
    W = WHITE.format(fr=p["frame"]); G = GOLD.format(hi=p["hi"])
    sc = []  # (dur, html)
    logo = LOGO_WIDE if L in ("steps", "tips") else LOGO_ROUND
    # 1) açılış
    sc.append((2.8, im(logo, 700 if logo == LOGO_ROUND else 820) + t(brk(l1) if len(l1) > 14 else l1, 128, W + ";font-style:italic", "zoom", 2)))
    # 2) büyük başlık + karakter
    s2 = t(brk(l2) if len(l2) > 12 else l2, 190, G + ";font-style:italic", "zoom", 0) + im(PANDA, 520, "pop", 2)
    if it.get("sub"): s2 += t(brk(it["sub"]), 54, W, "up", 4)
    sc.append((3.2, s2))
    # 3) içerik sahneleri
    if L in ("steps", "tips"):
        lab = "ADIM" if L == "steps" else "İPUCU"
        for i, (a, b) in enumerate(it["cards"], 1):
            sc.append((3.2,
                t(f"{lab} {i}/{len(it['cards'])}", 64, f"color:{p['sub']};letter-spacing:6px", "up", 0)
                + f'<div class="num" data-in="zoom" data-k="1" style="width:260px;height:260px;line-height:260px;border-radius:50%;background:{p["numbg"]};color:{p["numfg"]};font-size:170px;font-weight:900;box-shadow:0 0 70px {p["numbg"]}">{i}</div>'
                + t(brk(a) if len(a) > 16 else a, 100, W, "up", 2)
                + t(brk(b) if len(b) > 22 else b, 56, f"color:{p['sub']};font-weight:700", "up", 3)))
    elif L == "faq":
        for i, (a, b) in enumerate(it["cards"], 1):
            sc.append((3.6,
                f'<div class="num" data-in="zoom" data-k="0" style="width:200px;height:200px;line-height:200px;border-radius:50%;background:{p["numbg"]};color:{p["numfg"]};font-size:150px;font-weight:900;box-shadow:0 0 60px {p["numbg"]}">?</div>'
                + t(brk(a) if len(a) > 14 else a, 110, G + ";font-style:italic", "up", 1)
                + f'<div class="card" data-in="pop" data-k="5" style="background:{p["card"]};border:4px solid {p["frame"]};border-radius:36px;padding:34px 40px;box-shadow:0 0 40px {p["frame"]}">'
                  + t(brk(b) if len(b) > 22 else b, 66, "font-weight:800", "none") + '</div>'))
    else:  # hero / panda: etiketler
        pl = "".join(f'<div class="pill" data-in="{"left" if j % 2 == 0 else "right"}" data-k="{j+1}" style="background:{p["card"]};border:4px solid {p["frame"]};border-radius:40px;padding:34px 10px;box-shadow:0 0 40px {p["frame"]};width:940px">'
                      + t(x, 76, "font-weight:900", "none") + '</div>' for j, x in enumerate(it["pills"]))
        sc.append((4.0, im(PANDA, 430, "pop", 0) + pl))
    # 4) final
    sc.append((3.6, im(LOGO_WIDE, 760, "pop", 0)
        + im(PANDA, 700, "pop", 1)
        + t(FINE_TXT, 34, f"color:{p['sub']};font-weight:600;font-style:normal", "up", 5)))
    return p, sc

def page(it):
    p, sc = build(it)
    start, tl, body = 0.0, [], ""
    for d, h in sc:
        body += f'<div class="sc" data-start="{start}" data-dur="{d}">{h}</div>'
        tl.append((start, d)); start += d
    total = start
    gems = "".join(gem(p, x, y, s, r) for x, y, s, r in [(70, 180, 110, -18), (900, 210, 120, 18), (60, 1560, 100, 14), (910, 1580, 110, -14), (880, 820, 80, 20), (80, 900, 80, -20)])
    html = f'''<!doctype html><html lang="tr"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,600;0,800;0,900;1,800;1,900&display=swap">
<style>body{{margin:0}} :root{{--fr:{p["frame"]}}}
.sc{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px;text-align:center;padding:0 60px;box-sizing:border-box;opacity:0}}
.t{{font-weight:900;line-height:1.08;white-space:nowrap}} .sc>*{{opacity:0}}</style></head><body>
<div id="stage" style="position:relative;width:1080px;height:1920px;overflow:hidden;color:#fff;font-family:Montserrat,sans-serif;text-align:center;background:{p["bg"]}">
<div id="cam" style="position:absolute;inset:0">{rays(p, 45)}{gems}{frame(p).replace("inset:26px", "inset:40px")}{body}</div></div></body></html>'''
    return html, tl, total, p["frame"]

SETUP_JS = """(cfg) => {
  const A = []; const POP = 'cubic-bezier(.34,1.56,.64,1)';
  const add = (el, kf, opt) => { const a = el.animate(kf, Object.assign({fill: 'both', easing: 'ease-out'}, opt)); a.pause(); A.push(a); return a; };
  // yazı sığdırma
  document.querySelectorAll('.fit').forEach(el => { let fs = parseFloat(el.style.fontSize); while (el.getBoundingClientRect().width > 860 && fs > 24) { fs -= 2; el.style.fontSize = fs + 'px'; } });
  const cam = document.getElementById('cam');
  add(cam, [{scale: 1}, {scale: 1.07}], {duration: cfg.total * 1000, easing: 'linear'});
  // arka plan ışınları + parçacıklar
  const rays = cam.children[0]; add(rays, [{rotate: '0deg'}, {rotate: '60deg'}], {duration: cfg.total * 1000, easing: 'linear'});
  for (let i = 0; i < 22; i++) {
    const d = document.createElement('div'); const sz = 8 + (i * 7) % 18;
    d.style.cssText = `position:absolute;left:${(i * 137) % 1040 + 10}px;top:${400 + (i * 251) % 1300}px;width:${sz}px;height:${sz}px;border-radius:50%;background:#fff;box-shadow:0 0 ${sz * 2}px ${sz / 2}px ${cfg.fr};pointer-events:none`;
    cam.insertBefore(d, cam.children[1]);
    add(d, [{translate: '0 0', opacity: 0}, {opacity: .9, offset: .3}, {translate: `${(i % 2 ? 1 : -1) * 50}px -480px`, opacity: 0}], {duration: 3400 + (i % 5) * 700, iterations: Infinity, delay: -(i * 391), easing: 'linear'});
  }
  cam.querySelectorAll(':scope > svg').forEach((g, i) => {
    add(g, [{scale: 0, opacity: 0}, {scale: 1, opacity: 1}], {duration: 700, delay: 150 + i * 200, easing: POP});
    add(g, [{translate: '0 0', rotate: '0deg'}, {translate: `0 ${i % 2 ? -26 : 26}px`, rotate: `${i % 2 ? 9 : -9}deg`}], {duration: 1900 + (i % 3) * 300, iterations: Infinity, direction: 'alternate', easing: 'ease-in-out'});
  });
  // sahneler
  document.querySelectorAll('.sc').forEach(s => {
    const T = parseFloat(s.dataset.start) * 1000, D = parseFloat(s.dataset.dur) * 1000, X = 380;
    add(s, [{opacity: 0, scale: .92}, {opacity: 1, scale: 1, offset: .08}, {opacity: 1, scale: 1, offset: 1 - X / D}, {opacity: 0, scale: 1.18}], {duration: D, delay: T, easing: 'ease-in-out'});
    s.querySelectorAll(':scope > *').forEach(el => {
      const k = parseFloat(el.dataset.k || 0), dl = T + 160 + k * 260, m = el.dataset.in || 'up';
      const kf = { up: [{translate: '0 140px', opacity: 0}, {translate: '0 0', opacity: 1}], left: [{translate: '-900px 0', opacity: 0}, {translate: '0 0', opacity: 1}],
        right: [{translate: '900px 0', opacity: 0}, {translate: '0 0', opacity: 1}], pop: [{scale: .15, opacity: 0}, {scale: 1, opacity: 1}],
        zoom: [{scale: 2.6, opacity: 0}, {scale: 1, opacity: 1}], none: [{opacity: 1}, {opacity: 1}] }[m];
      if (m === 'none') { el.style.opacity = 1; return; }
      add(el, kf, {duration: 650, delay: dl, easing: (m === 'zoom' || m === 'pop' || m === 'left' || m === 'right') ? POP : 'cubic-bezier(.2,.9,.3,1.2)'});
      if (el.dataset.idle === 'float') add(el, [{translate: '0 0', rotate: '-3deg'}, {translate: '0 -18px', rotate: '3deg'}], {duration: 1400, iterations: Infinity, direction: 'alternate', easing: 'ease-in-out', delay: dl + 650});
      if (el.dataset.idle === 'pulse') add(el, [{scale: 1}, {scale: 1.07}], {duration: 650, iterations: Infinity, direction: 'alternate', easing: 'ease-in-out', delay: dl + 650});
    });
    s.querySelectorAll('.card > *, .pill > *').forEach(c => { c.style.opacity = 1; });
  });
  window.__A = A; return A.length;
}"""

def render_scene_videos(jobs):
    """jobs: [(item, mp4_path, poster_jpg_path)]"""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(viewport={"width": 1080, "height": 1920})
        for it, mp4, poster in jobs:
            html, tl, total, fr = page(it)
            tmp = HERE / "_tmps.html"; tmp.write_text(html, encoding="utf-8")
            pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle")
            try: pg.evaluate("async()=>{await document.fonts.ready}")
            except Exception: pass
            pg.evaluate(SETUP_JS, {"total": total, "fr": fr})
            pathlib.Path(mp4).parent.mkdir(parents=True, exist_ok=True)
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                                   "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", f"{total:.2f}",
                                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
                                   "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(mp4)], stdin=subprocess.PIPE)
            n = int(total * FPS); pf = int((tl[1][0] + 2.0) * FPS)
            for f in range(n):
                pg.evaluate("ms=>window.__A.forEach(a=>{a.currentTime=ms})", f * 1000.0 / FPS)
                img = pg.screenshot(type="jpeg", quality=88)
                if f == pf: pathlib.Path(poster).write_bytes(img)
                ff.stdin.write(img)
            ff.stdin.close()
            if ff.wait() != 0: raise RuntimeError("ffmpeg başarısız")
            tmp.unlink(missing_ok=True)
        br.close()
