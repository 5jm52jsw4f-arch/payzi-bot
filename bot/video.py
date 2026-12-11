# -*- coding: utf-8 -*-
"""Bir içerik öğesini hareketli dikey videoya (1080x1920, MP4) dönüştürür.
Aynı HTML posteri kullanılır; öğeler sırayla animasyonla girer, sonra süzülme/nabız döngüsüne geçer.
Kareler Playwright ile deterministik alınır (Web Animations currentTime), ffmpeg'e boru ile verilir."""
import pathlib, subprocess
from render import page_html, FIT_JS, HERE

FPS = 24
SURE = 8.0  # saniye

SETUP_JS = """() => {
  const poster = document.querySelector('body > div > div > div');
  const A = [];
  const add = (el, kf, opt) => { const a = el.animate(kf, Object.assign({fill: 'both', easing: 'ease-out'}, opt)); a.pause(); A.push(a); return a; };
  const POP = 'cubic-bezier(.34,1.56,.64,1)';
  const kids = [...poster.children];
  const frameCol = getComputedStyle(kids[1] || poster).borderTopColor || '#fff';
  // parçacıklar (rays'in hemen arkasına)
  for (let i = 0; i < 18; i++) {
    const d = document.createElement('div');
    const sz = 8 + (i * 7) % 16;
    d.style.cssText = `position:absolute;left:${(i * 137) % 1040 + 10}px;top:${300 + (i * 211) % 1000}px;width:${sz}px;height:${sz}px;border-radius:50%;background:#fff;box-shadow:0 0 ${sz * 2}px ${sz / 2}px ${frameCol};pointer-events:none`;
    poster.insertBefore(d, kids[1] || null);
    add(d, [{translate: '0 0', opacity: 0}, {opacity: .9, offset: .3}, {translate: `${(i % 2 ? 1 : -1) * 40}px -380px`, opacity: 0}],
        {duration: 3200 + (i % 5) * 600, iterations: Infinity, delay: -(i * 417), easing: 'linear'});
  }
  let t = 0.3;
  kids.forEach((el, i) => {
    const tag = el.tagName.toLowerCase();
    const txt = el.textContent || '';
    if (i === 0) { add(el, [{rotate: '0deg', opacity: 0}, {opacity: 1, offset: .08}, {rotate: '40deg', opacity: 1}], {duration: 9000, easing: 'linear'}); return; }
    if (i === 1) { add(el, [{opacity: .5}, {opacity: 1}, {opacity: .5}], {duration: 2400, iterations: Infinity, easing: 'ease-in-out'}); return; }
    if (tag === 'svg') {
      const dl = 0.2 + (i % 6) * 0.25;
      add(el, [{scale: 0, opacity: 0}, {scale: 1, opacity: 1}], {duration: 600, delay: dl * 1000, easing: POP});
      add(el, [{translate: '0 0', rotate: '0deg'}, {translate: `0 ${i % 2 ? -22 : 22}px`, rotate: `${i % 2 ? 8 : -8}deg`}], {duration: 1800 + (i % 3) * 300, iterations: Infinity, direction: 'alternate', easing: 'ease-in-out'});
      return;
    }
    if (tag === 'img') {
      const isPanda = (el.getAttribute('src') || '').includes('panda');
      add(el, [{scale: .1, opacity: 0}, {scale: 1, opacity: 1}], {duration: 800, delay: t * 1000, easing: POP});
      add(el, [{translate: '0 0', rotate: isPanda ? '-3deg' : '0deg'}, {translate: '0 -16px', rotate: isPanda ? '3deg' : '0deg'}], {duration: 1500, iterations: Infinity, direction: 'alternate', easing: 'ease-in-out', delay: (t + .8) * 1000});
      t += 0.5; return;
    }
    if (txt.includes('LİNK yaz') && el.children.length === 0) {
      add(el, [{translate: '0 120px', opacity: 0}, {translate: '0 0', opacity: 1}], {duration: 700, delay: t * 1000, easing: POP});
      add(el, [{scale: 1}, {scale: 1.07}], {duration: 700, iterations: Infinity, direction: 'alternate', easing: 'ease-in-out', delay: (t + .8) * 1000});
      t += 0.6; return;
    }
    if (txt.includes('18+') && el.children.length === 0) {
      add(el, [{opacity: 0}, {opacity: 1}], {duration: 600, delay: t * 1000}); return;
    }
    if (el.children.length >= 3 && /flex/.test(el.getAttribute('style') || '')) {
      const horiz = /flex-direction:column/.test(el.getAttribute('style') || '');
      [...el.children].forEach((c, j) => {
        add(c, horiz ? [{translate: `${j % 2 ? 160 : -160}px 0`, opacity: 0}, {translate: '0 0', opacity: 1}]
                     : [{scale: .5, translate: '0 60px', opacity: 0}, {scale: 1, translate: '0 0', opacity: 1}],
            {duration: 650, delay: (t + j * 0.5) * 1000, easing: POP});
      });
      t += el.children.length * 0.5 + 0.2; return;
    }
    // başlık / metin
    add(el, [{translate: '0 70px', opacity: 0}, {translate: '0 0', opacity: 1}], {duration: 650, delay: t * 1000, easing: POP});
    t += 0.55;
  });
  window.__A = A;
  return A.length;
}"""

def render_videos(jobs):
    """jobs: [(item, mp4_path, poster_jpg_path)]"""
    from playwright.sync_api import sync_playwright
    n = int(FPS * SURE)
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(viewport={"width": 1080, "height": 1920})
        for it, mp4, poster in jobs:
            tmp = HERE / "_tmpv.html"; tmp.write_text(page_html(it, True), encoding="utf-8")
            pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle")
            try: pg.evaluate("async()=>{await document.fonts.ready}")
            except Exception: pass
            pg.evaluate(FIT_JS)
            pg.evaluate(SETUP_JS)
            pathlib.Path(mp4).parent.mkdir(parents=True, exist_ok=True)
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                                   "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", str(SURE),
                                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
                                   "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(mp4)], stdin=subprocess.PIPE)
            for f in range(n):
                ms = f * 1000.0 / FPS
                pg.evaluate("ms=>window.__A.forEach(a=>{a.currentTime=ms})", ms)
                img = pg.screenshot(type="jpeg", quality=88)
                if f == int(5.5 * FPS): pathlib.Path(poster).write_bytes(img)
                ff.stdin.write(img)
            ff.stdin.close()
            if ff.wait() != 0: raise RuntimeError("ffmpeg başarısız")
            tmp.unlink(missing_ok=True)
        br.close()
