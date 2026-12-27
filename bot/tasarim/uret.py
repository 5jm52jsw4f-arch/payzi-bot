# -*- coding: utf-8 -*-
"""Payzi tasarım motoru: bir içerik kaydından (plan.json) dikey video üretir."""
import os, pathlib, subprocess, wave
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
R = 44100
def ses(v,tot,cuts,fn):
    no=sum(map(ord,v['id'])); ton=(0,2,-3,5,-1,3)[no%6]
    n=int(tot*R); x=np.zeros(n+R); rng=np.random.default_rng(3)
    def ek(t,s,g):
        a=int(t*R)
        if a<n: s=s[:len(x)-a]; x[a:a+len(s)]+=s*g
    def nota(f,d): t=np.arange(int(d*R))/R; return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t))*np.exp(-t*(5 if d<.6 else 2.5))*np.minimum(1,t*200)
    def kick(): t=np.arange(int(.22*R))/R; return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*30))/1))*np.exp(-t*16)
    def hat(): t=np.arange(int(.06*R))/R; return np.diff(rng.normal(size=len(t)+1))*np.exp(-t*70)
    m=v['tip'] in 'ms'; bpm=((112,118,124) if m else (92,100,106))[no%3]; b=60/bpm
    ak=[[60,64,67,71],[57,60,64,67],[62,65,69,72],[55,59,62,65]] if m else [[57,60,64,67],[53,57,60,64],[60,64,67,71],[55,59,62,67]]
    hz=lambda k:440*2**((k+ton-69)/12); i=0
    while i*b/2<tot:
        t=i*b/2; a=ak[(i//8)%4]
        if i%4==0: ek(t,kick(),.5)
        if i%2: ek(t,hat(),.05)
        if i%8==0: ek(t,nota(hz(a[0]-24),1.2),.22)
        if m: 
            if i%8 in(0,3,4,6): ek(t,nota(hz(a[(i*3)%4]+12),.35),.13)
        else: ek(t,nota(hz(a[i%4]),.8),.09)
        i+=1
    for c in cuts[1:]:
        t=np.arange(int(.12*R))/R; ek(c,np.sin(2*np.pi*(500*t+2600*t*t))*np.sin(np.pi*t/.12),.22)
    x=x[:n]; f=int(.5*R); x[-f:]*=np.linspace(1,0,f); x=np.tanh(x*1.2); x*=.6/np.abs(x).max()
    w=wave.open(fn,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()

def _sayfa(p):
    br = p.chromium.launch(args=["--allow-file-access-from-files"]); pg = br.new_page(viewport=dict(width=1080, height=1920))
    pg.goto((HERE / "sayfa.html").as_uri())
    res = [f.name for f in HERE.iterdir() if f.suffix in (".png", ".jpg")]
    pg.evaluate("""async(r)=>{for(const q of ['800 100px B','600 50px O'])await document.fonts.load(q,'Aığşöçüİ');window.K=[];for(const k of r){const i=new Image();i.src=k;await i.decode();K.push(i)}}""", res)
    return br, pg

def render(v, mp4, kapak=None, fps=30):
    from playwright.sync_api import sync_playwright
    mp4 = str(mp4); wav = mp4[:-4] + ".wav"
    with sync_playwright() as p:
        br, pg = _sayfa(p); z = pg.evaluate("v=>init(v)", v); tot = z["tot"]
        ses(v, tot, z["cuts"], wav)
        ff = subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(fps),"-c:v","mjpeg","-i","-","-i",wav,"-c:v","libx264","-preset","veryfast","-crf","21","-pix_fmt","yuv420p","-c:a","aac","-b:a","128k","-shortest","-movflags","+faststart",mp4], stdin=subprocess.PIPE)
        for f in range(int(tot*fps)):
            pg.evaluate("t=>draw(t)", f/fps); im = pg.screenshot(type="jpeg", quality=90)
            if f == 0 and kapak: open(kapak, "wb").write(im)
            ff.stdin.write(im)
        ff.stdin.close()
        if ff.wait(): raise SystemExit("ffmpeg hatası")
        br.close()
    os.remove(wav)

def kareler(vs, klasor, sahne=True):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br, pg = _sayfa(p)
        for v in vs:
            z = pg.evaluate("v=>init(v)", v); c = z["cuts"] + [z["tot"]]
            for j in range(len(c)-1 if sahne else 1):
                pg.evaluate("t=>draw(t)", 0 if j == 0 else c[j+1]-.12); pg.screenshot(path=f"{klasor}/{v['id']}_{j}.jpg", type="jpeg", quality=82)
        br.close()
