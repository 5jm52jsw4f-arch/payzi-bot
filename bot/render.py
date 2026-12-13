# -*- coding: utf-8 -*-
"""Bir içerik öğesini 1080x1350 JPEG görsele dönüştürür (Playwright + HTML)."""
import os, pathlib, math
from content import PAL

HERE = pathlib.Path(__file__).resolve().parent
LOGO_ROUND, LOGO_WIDE, PANDA = "assets/logo_round.png", "assets/logo_wide.png", "assets/panda.png"
FINE_TXT = "18+ | Başvuru koşulları geçerlidir."

def fit(text, base, width, k=0.86):
    return max(30, min(base, int(width / (len(text) * k))))

def brk(t):
    if " " not in t: return t
    w = t.split(" "); best, bd = 1, 10**9
    for i in range(1, len(w)):
        d = abs(len(" ".join(w[:i])) - len(" ".join(w[i:])))
        if d < bd: best, bd = i, d
    return " ".join(w[:best]) + "<br>" + " ".join(w[best:])

def gem(p, x, y, s, r):
    c1, c2, c3 = p["g"]
    return (f'<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 100 100" style="position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg);filter:drop-shadow(0 0 22px {p["frame"]})">'
            f'<path d="M25 12H75L96 38L50 92L4 38Z" fill="{c1}"/><path d="M25 12L35 38H4ZM75 12L65 38H96ZM35 38L50 92L65 38Z" fill="{c2}"/><path d="M25 12H75L65 38H35Z" fill="{c3}"/></svg>')

def rays(p, cy, v=0):
    """Arka plan deseni. v=0 klasik ışınlar; 1-9 farklı desenler (günlük döngüde değişir)."""
    c = p["ray"]
    def lay(css): return f'<div style="position:absolute;inset:0;{css}"></div>'
    if v == 1:   # nokta ızgarası
        return lay(f'background-image:radial-gradient(rgba({c},0.20) 3px,transparent 3.5px);background-size:46px 46px')
    if v == 2:   # çapraz şeritler
        return lay(f'background:repeating-linear-gradient(45deg,rgba({c},0.08) 0 26px,rgba({c},0) 26px 52px)')
    if v == 3:   # kareli
        return lay(f'background-image:linear-gradient(rgba({c},0.10) 2px,transparent 2px),linear-gradient(90deg,rgba({c},0.10) 2px,transparent 2px);background-size:60px 60px')
    if v == 4:   # halkalar
        return lay(f'background:repeating-radial-gradient(circle at 50% {cy}%,rgba({c},0.10) 0 4px,rgba({c},0) 4px 70px)')
    if v == 5:   # dikey çubuklar (canlı yayın ekolayzırı)
        return lay(f'background:repeating-linear-gradient(90deg,rgba({c},0.10) 0 34px,rgba({c},0) 34px 68px)')
    if v == 6:   # yıldız / parıltı serpmesi
        pts = [(70,120),(190,260),(860,200),(980,420),(120,560),(930,700),(60,900),(300,1180),(780,1100),(1000,1230),(540,70),(220,760),(820,880)]
        st = "".join(f'<svg aria-hidden="true" width="{22+(i*7)%26}" height="{22+(i*7)%26}" viewBox="0 0 24 24" style="position:absolute;left:{x}px;top:{y}px;opacity:.55"><path d="M12 0L14.6 9.4L24 12L14.6 14.6L12 24L9.4 14.6L0 12L9.4 9.4Z" fill="rgb({c})"/></svg>' for i,(x,y) in enumerate(pts))
        return lay('') + st
    if v == 7:   # çapraz iki ton + ince çizgiler
        return lay(f'background:linear-gradient(135deg,rgba({c},0.10) 0 50%,rgba({c},0) 50% 100%),repeating-linear-gradient(135deg,rgba({c},0.06) 0 3px,rgba({c},0) 3px 24px)')
    if v == 8:   # konfeti
        pts = [(90,200),(200,80),(900,140),(990,300),(60,470),(950,560),(130,820),(880,960),(990,1120),(70,1180),(500,1250),(760,1220),(300,70)]
        cf = "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{14+(i*5)%16}px;height:{30+(i*9)%26}px;border-radius:6px;background:rgba({c},.45);transform:rotate({(i*37)%180}deg)"></div>' for i,(x,y) in enumerate(pts))
        return lay('') + cf
    if v == 9:   # dalgalar
        w = f'<svg aria-hidden="true" width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;left:0;top:0"><g fill="none" stroke="rgb({c})" stroke-opacity=".14" stroke-width="5">' + "".join(f'<path d="M0 {260+i*110} Q 135 {200+i*110} 270 {260+i*110} T 540 {260+i*110} T 810 {260+i*110} T 1080 {260+i*110}"/>' for i in range(10)) + '</g></svg>'
        return w
    return f'<div style="position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 50% {cy}%,rgba({c},0.09) 0deg 6deg,rgba({c},0) 6deg 12deg)"></div>'

def frame(p, v=0):
    f = p["frame"]
    if v in (2, 5, 8):   # çift çerçeve
        return (f'<div style="position:absolute;inset:26px;border:4px solid {f};border-radius:46px;box-shadow:0 0 36px {f}"></div>'
                f'<div style="position:absolute;inset:46px;border:2px solid {f};border-radius:34px;opacity:.7"></div>')
    if v in (3, 6, 9):   # kesik köşeli çerçeve
        return f'<div style="position:absolute;inset:26px;border:5px solid {f};border-radius:12px;box-shadow:0 0 36px {f},inset 0 0 36px {f}"></div>'
    if v in (1, 4, 7):   # kesikli, yumuşak parlak çerçeve
        return f'<div style="position:absolute;inset:30px;border:3px dashed {f};border-radius:60px;box-shadow:0 0 44px {f}"></div>'
    return f'<div style="position:absolute;inset:26px;border:5px solid {f};border-radius:46px;box-shadow:0 0 36px {f},inset 0 0 36px {f}"></div>'

def cta(p, l=150, r=150, b=80, size=40):
    return (f'<div style="position:absolute;left:{l}px;right:{r}px;bottom:{b}px;font-size:{size}px;font-weight:900;font-style:italic;color:{p["btnfg"]};'
            f'background:{p["btn"]};border:4px solid {p["btnb"]};border-radius:70px;padding:22px 10px;box-shadow:0 0 40px {p["btnb"]}">DM’den LİNK yaz</div>')

def fine(l=60, r=60):
    return f'<div style="position:absolute;left:{l}px;right:{r}px;bottom:22px;font-size:23px;font-weight:600;color:#e6dcf5">{FINE_TXT}</div>'

GOLD = "color:{hi};text-shadow:0 5px 0 #6b4200,0 11px 0 #2a1500,0 0 50px {hi}"

def card_rows(p, cards, top, h, gap, num=True, faq=False):
    out = f'<div style="position:absolute;left:60px;right:60px;top:{top}px;display:flex;flex-direction:column;gap:{gap}px">'
    for i, (a, b) in enumerate(cards, 1):
        if faq:
            out += (f'<div style="text-align:left;background:{p["card"]};border:3px solid {p["frame"]};border-radius:28px;box-sizing:border-box;padding:18px 34px;height:{h}px;box-shadow:0 0 24px {p["frame"]}">'
                    f'<div data-fw="880" style="font-size:{fit(a,42,880,0.66)}px;font-weight:900;color:{p["hi"]}">{a}</div><div data-fw="880" style="font-size:{fit(b,31,880,0.66)}px;font-weight:700;line-height:1.3">{b}</div></div>')
        else:
            out += (f'<div style="display:flex;align-items:center;gap:26px;text-align:left;background:{p["card"]};border:3px solid {p["frame"]};border-radius:28px;padding:0 28px;box-sizing:border-box;height:{h}px;box-shadow:0 0 26px {p["frame"]}">'
                    f'<div style="flex:none;width:{h-42}px;height:{h-42}px;border-radius:50%;background:{p["numbg"]};color:{p["numfg"]};font-size:{int((h-42)*0.66)}px;font-weight:900;line-height:{h-42}px;text-align:center">{i}</div>'
                    f'<div><div data-fw="680" style="font-size:{fit(a,40,680,0.66)}px;font-weight:900">{a}</div><div data-fw="680" style="font-size:{fit(b,29,680,0.66)}px;font-weight:600;color:{p["sub"]}">{b}</div></div></div>')
    return out + "</div>"

def pills(p, items, top):
    s = f'<div style="position:absolute;left:60px;right:60px;top:{top}px;display:flex;gap:18px">'
    for t in items:
        s += f'<div style="flex:1;font-size:28px;font-weight:800;background:{p["card"]};border:3px solid {p["frame"]};border-radius:24px;padding:20px 8px;box-shadow:0 0 24px {p["frame"]}">{brk(t)}</div>'
    return s + "</div>"

def body(it):
    p = PAL[it["pal"]]; L = it["layout"]; l1, l2 = it["l1"], it["l2"]; v = it.get("v", 0)
    if L == "hero":
        return (rays(p, 28, v) + frame(p, v) + gem(p,70,300,120,-18) + gem(p,880,330,110,18) + gem(p,930,90,70,20) + gem(p,70,90,70,-12) + gem(p,80,925,80,14) + gem(p,920,925,80,-14)
          + f'<img src="{LOGO_ROUND}" style="position:absolute;left:260px;top:50px;width:560px;filter:drop-shadow(0 0 50px {p["frame"]})">'
          + f'<div data-fw="980" style="position:absolute;left:0;right:0;top:670px;font-size:{fit(l1,92,980)}px;line-height:1.1;font-weight:900;font-style:italic;text-shadow:0 5px 0 #00000066,0 0 40px {p["frame"]}">{l1}</div>'
          + f'<h1 data-fw="960" style="position:absolute;left:0;right:0;top:780px;margin:0;font-size:{fit(l2,116,960)}px;line-height:1.1;font-weight:900;font-style:italic;{GOLD.format(hi=p["hi"])}">{l2}</h1>'
          + f'<div data-fw="980" style="position:absolute;left:0;right:0;top:950px;font-size:{fit(it["sub"],42,980)}px;font-weight:800;font-style:italic;text-shadow:0 3px 8px #000">{it["sub"]}</div>'
          + pills(p, it["pills"], 1030) + cta(p) + fine())
    if L == "steps":
        return (rays(p, 35, v) + frame(p, v) + gem(p,50,320,80,-15) + gem(p,940,300,80,15)
          + f'<img src="{LOGO_WIDE}" style="position:absolute;left:220px;top:60px;width:640px;filter:drop-shadow(0 0 40px {p["frame"]})">'
          + f'<h1 style="position:absolute;left:40px;right:40px;top:330px;margin:0;line-height:1.08;font-weight:900;font-style:italic;text-shadow:0 6px 0 #00000066,0 0 40px {p["frame"]}"><span data-fw="980" style="font-size:{fit(l1,110,980)}px">{l1}</span><br><span data-fw="980" style="font-size:{fit(l2,145,980)}px;color:{p["hi"]}">{l2}</span></h1>'
          + card_rows(p, it["cards"], 640, 116, 14)
          + f'<img src="{PANDA}" style="position:absolute;left:20px;bottom:28px;width:280px;filter:drop-shadow(0 0 30px {p["frame"]})">'
          + cta(p, 330, 50, 130) + f'<div style="position:absolute;left:330px;right:50px;bottom:62px;font-size:22px;font-weight:600;color:{p["sub"]}">{FINE_TXT}</div>')
    if L == "tips":
        return (rays(p, 30, v) + frame(p, v) + gem(p,930,120,90,18) + gem(p,50,130,80,-16)
          + f'<img src="{LOGO_WIDE}" style="position:absolute;left:250px;top:60px;width:580px;filter:drop-shadow(0 0 36px {p["frame"]})">'
          + f'<h1 style="position:absolute;left:40px;right:40px;top:310px;margin:0;line-height:1.08;font-weight:900;font-style:italic;text-shadow:0 6px 0 #00000066,0 0 40px {p["frame"]}"><span data-fw="980" style="font-size:{fit(l1,104,980)}px">{l1}</span><br><span data-fw="980" style="font-size:{fit(l2,150,980)}px;{GOLD.format(hi=p["hi"])}">{l2}</span></h1>'
          + card_rows(p, it["cards"], 690, 128, 18) + cta(p, 190, 190) + fine())
    if L == "faq":
        return (rays(p, 22, v) + frame(p, v) + gem(p,80,170,100,-18) + gem(p,890,180,100,18)
          + f'<img src="{LOGO_ROUND}" style="position:absolute;left:410px;top:50px;width:260px;filter:drop-shadow(0 0 40px {p["frame"]})">'
          + f'<h1 style="position:absolute;left:0;right:0;top:350px;margin:0;line-height:1.08;font-weight:900;font-style:italic;text-shadow:0 6px 0 #00000066,0 0 40px {p["frame"]}"><span data-fw="980" style="font-size:{fit(l1,112,980)}px">{l1}</span><br><span data-fw="980" style="font-size:{fit(l2,112,980)}px;{GOLD.format(hi=p["hi"])}">{l2}</span></h1>'
          + card_rows(p, it["cards"], 650, 132, 16, faq=True) + cta(p) + fine())
    if L == "panda":
        s = min(fit(l1, 84, 800), fit(l2, 84, 800))
        tags = "".join(f'<div style="position:absolute;{pos};width:215px;background:{p["card"]};border:3px solid {p["frame"]};border-radius:24px;padding:20px 8px;font-size:29px;font-weight:900;line-height:1.25;box-shadow:0 0 28px {p["frame"]}">{brk(t)}</div>'
                       for pos, t in zip(("left:22px;top:640px", "right:22px;top:760px", "left:22px;top:880px"), it["pills"]))
        return (rays(p, 50, v) + frame(p, v) + gem(p,870,250,110,16) + gem(p,60,330,90,-18) + gem(p,850,1000,100,12) + gem(p,100,1010,80,-10)
          + f'<img src="{LOGO_ROUND}" style="position:absolute;left:50px;top:50px;width:190px;filter:drop-shadow(0 0 30px {p["frame"]})">'
          + f'<h1 style="position:absolute;left:0;right:0;top:80px;margin:0;padding-left:220px;font-size:{s}px;line-height:1.08;font-weight:900;font-style:italic;{GOLD.format(hi=p["hi"])}"><span data-fw="800">{l1}</span><br><span data-fw="800">{l2}</span></h1>'
          + f'<div style="position:absolute;left:120px;right:120px;top:410px;font-size:38px;line-height:1.35;font-weight:800;text-shadow:0 3px 8px #000">{brk(it["sub"])}</div>'
          + f'<img src="{PANDA}" style="position:absolute;left:270px;top:560px;width:540px;filter:drop-shadow(0 0 40px {p["frame"]})">'
          + tags + cta(p, 150, 150, 75) + fine())
    raise ValueError(L)

BG_POS = ["50% 28%", "20% 15%", "80% 20%", "50% 85%", "15% 70%", "85% 75%", "50% 10%", "30% 40%", "70% 45%", "50% 55%"]

def page_html(it, story=False):
    p = dict(PAL[it["pal"]])
    v = it.get("v", 0)
    if v:  # her desende degrade merkezi de farklı yerde olsun
        import re as _re
        p["bg"] = _re.sub(r"circle at [0-9]+% [0-9]+%", "circle at " + BG_POS[v % 10], p["bg"], count=1)
    inner = ('<!doctype html><html lang="tr"><head><meta charset="utf-8">'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,600;0,800;0,900;1,800;1,900&display=swap">'
            '<style>body{margin:0}</style></head><body>'
            f'<div style="position:relative;overflow:hidden;width:1080px;height:1350px;color:#fff;font-family:Montserrat,sans-serif;text-align:center;background:{p["bg"]}">{body(it)}</div>')
    head, tail = inner.split("<body>", 1)
    poster = tail.replace("</body></html>", "")
    if not story: return head + "<body>" + poster + "</body></html>"
    # Hikaye: 1080x1920 tuval, poster ortada (üst/alt arayüz boşlukları korunur)
    return (head + "<body>" + f'<div style="position:relative;width:1080px;height:1920px;overflow:hidden;background:{p["bg"]}"><div style="position:absolute;left:0;top:285px">{poster}</div></div></body></html>')

FIT_JS = """() => { document.querySelectorAll('[data-fw]').forEach(el => {
  const fw = parseFloat(el.dataset.fw); const cs = getComputedStyle(el);
  el.style.whiteSpace = 'nowrap';
  if (el.tagName === 'SPAN') { el.style.display = 'inline-block'; }
  else { el.style.width = 'max-content';
    if (cs.position === 'absolute') { el.style.right = 'auto'; el.style.left = '50%'; el.style.transform = 'translateX(-50%)'; } }
  let fs = parseFloat(getComputedStyle(el).fontSize);
  while (el.getBoundingClientRect().width > fw && fs > 16) { fs -= 2; el.style.fontSize = fs + 'px'; }
}); }"""

def render_many(jobs, story=False):
    """jobs: [(item, out_path_jpg)]"""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(viewport={"width": 1080, "height": 1920 if story else 1350})
        for it, out in jobs:
            tmp = HERE / "_tmp.html"; tmp.write_text(page_html(it, story), encoding="utf-8")
            pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle")
            try: pg.evaluate("async()=>{await document.fonts.ready}")
            except Exception: pass
            pg.evaluate(FIT_JS)
            pg.wait_for_timeout(300)
            pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
            pg.screenshot(path=str(out), type="jpeg", quality=92)
            tmp.unlink(missing_ok=True)
        br.close()
