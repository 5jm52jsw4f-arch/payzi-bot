# -*- coding: utf-8 -*-
"""Payzi Live – otomatik Reels paylaşımı (günde 2). Sahneli dikey video üretir, Instagram'a Reels olarak yükler."""
import datetime as dt, json, os, pathlib, shutil, sys, time
import requests
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import post
from post import pick, check_safe, texts_of, TR, ig, sh
from scenes_pro import render_pro_videos as render_scene_videos

TAGS = ("#PayziLive #canlıyayın #yayıncı #canlıyayıncı #payzi #reels #keşfet #yayıncılık "
        "#içerikÜretici #canlıyayınTürkiye #yayıncıOl #tiktokturkiye")
SLOTS = {"0": 2, "1": 4}   # Reels, hangi içerik sırasını kullanır

SAAT = {"0": "18:30", "1": "21:00"}   # Türkiye saati; içerik kaydındaki "saat" varsa o geçerli

def bekle(saat):
    """GitHub zamanlayıcısı gecikebildiği için iş erken başlar, burada tam saate kadar beklenir."""
    h, m = map(int, saat.split(":")); now = dt.datetime.now(TR)
    sn = (now.replace(hour=h, minute=m, second=0, microsecond=0) - now).total_seconds()
    if sn > 0: print(f"{saat} bekleniyor ({sn/60:.0f} dk)", flush=True); time.sleep(sn)

def main():
    rs = sys.argv[1] if len(sys.argv) > 1 else "0"
    now = dt.datetime.now(TR); date = now.date()
    it = pick(date, SLOTS.get(rs, 2))
    cap = f"{it['cap']}\n\nDetaylar için DM’den LİNK yaz 📩\n18+ | Başvuru koşulları geçerlidir.\n\n{TAGS}"
    name = f"{date}_reel{rs}"
    # planli/ klasöründe bu gün ve sıra için hazır video varsa o paylaşılır, yoksa eski düzen sürer
    plan = ROOT / "planli" / "icerik.json"; hazir = ROOT / "planli" / f"{name}.mp4"
    kayit = json.loads(plan.read_text(encoding="utf-8")).get(name) if plan.exists() and hazir.exists() else None
    # 3 aylık plan: içerik planli/uc_ay.json'da, video paylaşım günü bot/tasarim ile üretilir
    uc = ROOT / "planli" / "uc_ay.json"; tasarim = None
    if not kayit and uc.exists():
        tasarim = json.loads(uc.read_text(encoding="utf-8")).get(name)
        if tasarim: kayit = {"cap": tasarim["metin"], "kanca": json.dumps(tasarim, ensure_ascii=False), "saat": tasarim["saat"]}
    if kayit: cap = kayit["cap"]; check_safe(kayit["kanca"] + " " + cap)
    else: check_safe(texts_of(it) + " " + cap)
    d = ROOT / "reels"; d.mkdir(exist_ok=True)
    mp4 = d / f"{name}.mp4"; done = d / f"{name}.done"
    if done.exists(): print("Zaten paylaşılmış:", name); return
    token = os.environ.get("IG_TOKEN", "").strip()
    if not token: raise SystemExit("IG_TOKEN yok")
    post.GRAPH = f"https://graph.instagram.com/{post.API_VER}" if token.startswith("IG") else f"https://graph.facebook.com/{post.API_VER}"
    if tasarim:
        from tasarim.uret import render
        render(tasarim, mp4)
    elif kayit: shutil.copyfile(hazir, mp4)
    else: render_scene_videos([(it, mp4, d / f"{name}.jpg")])
    (d / f"{name}.jpg").unlink(missing_ok=True)
    # eski videoları temizle (7 gün)
    for f in d.glob("*"):
        try:
            if (date - dt.date.fromisoformat(f.name[:10])).days > 7: f.unlink()
        except Exception: pass
    repo = os.environ["GITHUB_REPOSITORY"]; branch = os.environ.get("GITHUB_REF_NAME", "main")
    sh("git", "config", "user.name", "payzi-bot"); sh("git", "config", "user.email", "payzi-bot@users.noreply.github.com")
    sh("git", "add", "-A", "reels"); sh("git", "commit", "-m", f"reel {name}", check=False)
    sh("git", "pull", "--rebase", "origin", branch, check=False); sh("git", "push", "origin", f"HEAD:{branch}")
    url = f"https://raw.githubusercontent.com/{repo}/{branch}/reels/{name}.mp4"
    for _ in range(24):
        r = requests.head(url, timeout=15, allow_redirects=True)
        if r.status_code == 200: break
        time.sleep(5)
    else: raise SystemExit("Video adresi açılmıyor: " + url)
    if token.startswith("IG"):
        me = ig("GET", "me", params={"fields": "user_id,username", "access_token": token}); uid = me.get("user_id") or me.get("id")
    else:
        uid = post.IG_USER_ID
    params = {"media_type": "REELS", "video_url": url, "caption": cap, "share_to_feed": "true", "access_token": token}
    c = ig("POST", f"{uid}/media", data=params); cid = c["id"]
    for _ in range(60):
        st = ig("GET", cid, params={"fields": "status_code", "access_token": token}).get("status_code")
        if st == "FINISHED": break
        if st in ("ERROR", "EXPIRED"): raise SystemExit(f"Reel hazırlanamadı: {st}")
        time.sleep(5)
    if os.environ.get("GITHUB_EVENT_NAME") == "schedule": bekle((kayit or {}).get("saat") or SAAT.get(rs, "21:00"))
    p = ig("POST", f"{uid}/media_publish", data={"creation_id": cid, "access_token": token})
    print("REEL PAYLAŞILDI:", p.get("id"), name)
    done.write_text(str(p.get("id"))); sh("git", "add", "-A", "reels")
    sh("git", "commit", "-m", f"reel paylaşıldı {name}", check=False)
    sh("git", "pull", "--rebase", "origin", branch, check=False); sh("git", "push", "origin", f"HEAD:{branch}", check=False)

if __name__ == "__main__":
    main()
