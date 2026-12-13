# -*- coding: utf-8 -*-
"""Payzi Live – günlük otomatik Instagram paylaşımı.

Kullanım:
  python bot/post.py --slot 0            # sıradaki gönderiyi hazırla ve paylaş
  python bot/post.py --slot all --dry-run  # 5 görseli sadece 'preview/' klasörüne üret, paylaşma
Ortam değişkenleri: IG_TOKEN (zorunlu, paylaşım için), GITHUB_REPOSITORY, GITHUB_REF_NAME (Actions verir).
"""
import argparse, datetime as dt, os, pathlib, re, subprocess, sys, time
from zoneinfo import ZoneInfo
import requests

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from content import BANK
from render import render_many

STORY = os.environ.get("POST_FORMAT", "story") == "story"  # varsayılan: hikaye (1080x1920); "feed" = normal gönderi
API_VER = os.environ.get("IG_API_VERSION", "v23.0")
IG_USER_ID = os.environ.get("IG_USER_ID", "17841461669656021").strip()  # payzilive hesap numarası (gizli değil)
GRAPH = f"https://graph.facebook.com/{API_VER}"  # main() içinde anahtar türüne göre ayarlanır
START = dt.date(2026, 12, 12)          # içerik döngüsünün başladığı gün
TR = ZoneInfo("Europe/Istanbul")
# GitHub Actions cron (UTC) -> gönderi sırası. Türkiye saati: 11:00, 13:30, 16:00, 19:00, 21:30
CRON_SLOT = {"0 8 * * *": 0, "30 10 * * *": 1, "0 13 * * *": 2, "0 16 * * *": 3, "30 18 * * *": 4}
HASHTAGS = "#PayziLive #canlıyayın #yayıncı #payzi #canlıyayıncı"

# --- Güvenlik filtresi: para / kazanç dili asla paylaşılmaz ----------------------------------------
BANNED = [r"\$", r"₺", r"€", r"£", r"(?<!\w)tl(?!\w)", r"(?<!\w)usd(?!\w)", r"dolar", r"euro", r"avro", r"maaş",
          r"kazan", r"(?<!\w)gelir(?!\w)", r"(?<!\w)para(?!\w*lel)\w*", r"zengin", r"bonus", r"ödeme", r"ücret(?!li mi)", r"nakit"]
def check_safe(text):
    low = text.replace("İ", "i").replace("I", "ı").lower()
    for pat in BANNED:
        m = re.search(pat, low)
        if m:
            raise SystemExit(f"GÜVENLİK DURDURMASI: yasak ifade bulundu ({m.group(0)!r}). Paylaşım yapılmadı.")

def pick(date, slot):
    n = (date - START).days
    n = n if n >= 0 else 0
    it = BANK[(n * 5 + slot) % len(BANK)]
    return dict(it, v=(n + slot * 2) % 10)   # v: arka plan deseni (10 farklı görünüm)

def caption_of(it):
    return (f"{it['cap']}\n\nDetaylar için DM’den LİNK yaz 📩\n18+ | Başvuru koşulları geçerlidir.\n\n{HASHTAGS}")

def texts_of(it):
    t = [it["l1"], it["l2"], it["cap"], it.get("sub", "")] + list(it.get("pills", []))
    for c in it.get("cards", []): t += list(c)
    return " ".join(t) + " " + caption_of(it)

def sh(*a, check=True):
    return subprocess.run(a, cwd=ROOT, check=check, capture_output=True, text=True)

def wait_url(url, tries=24):
    for _ in range(tries):
        r = requests.head(url, timeout=15, allow_redirects=True)
        if r.status_code == 200 and r.headers.get("content-type", "").startswith("image"):
            return True
        time.sleep(5)
    return False

def ig(method, path, **kw):
    r = requests.request(method, f"{GRAPH}/{path}", timeout=60, **kw)
    try: j = r.json()
    except Exception: j = {"raw": r.text}
    if r.status_code >= 400 or "error" in j:
        raise SystemExit(f"Instagram API hatası ({path}): {j}")
    return j

def refresh_token(token):
    if not token.startswith("IG"):
        print("Süresiz sistem anahtarı: yenileme gerekmiyor."); return token
    try:
        r = requests.get("https://graph.instagram.com/refresh_access_token",
                         params={"grant_type": "ig_refresh_token", "access_token": token}, timeout=30).json()
        if "access_token" in r:
            days = int(r.get("expires_in", 0)) // 86400
            print(f"Anahtar yenilendi, ~{days} gün geçerli.")
            out = os.environ.get("TOKEN_OUT")
            if out: pathlib.Path(out).write_text(r["access_token"])
            return r["access_token"]
        print("Anahtar yenilenemedi (24 saatten yeni olabilir):", r.get("error", r))
    except Exception as e:
        print("Anahtar yenileme atlandı:", e)
    return token

def prune(keep_days=14):
    today = dt.datetime.now(TR).date(); removed = 0
    for f in (ROOT / "posted").glob("*"):
        m = re.match(r"(\d{4}-\d{2}-\d{2})_", f.name)
        if m and (today - dt.date.fromisoformat(m.group(1))).days > keep_days:
            f.unlink(); removed += 1
    return removed

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slot", default=os.environ.get("SLOT", ""))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--date", default="")
    a = ap.parse_args()
    now = dt.datetime.now(TR)
    date = dt.date.fromisoformat(a.date) if a.date else now.date()

    if a.slot == "" and os.environ.get("SCHEDULE_CRON"):
        a.slot = str(CRON_SLOT.get(os.environ["SCHEDULE_CRON"].strip(), ""))
    if a.slot == "":
        raise SystemExit("slot belirlenemedi (--slot 0-4 veya all verin)")

    if a.slot == "all":
        jobs = []
        for s in range(5):
            it = pick(date, s); check_safe(texts_of(it))
            jobs.append((it, ROOT / "preview" / f"{date}_slot{s}.jpg"))
            (ROOT / "preview" / f"{date}_slot{s}.txt").parent.mkdir(exist_ok=True)
            (ROOT / "preview" / f"{date}_slot{s}.txt").write_text(caption_of(it), encoding="utf-8")
        render_many(jobs, story=STORY); print("5 görsel preview/ klasörüne yazıldı."); return

    slot = int(a.slot); it = pick(date, slot)
    cap = caption_of(it); check_safe(texts_of(it))
    name = f"{date}_slot{slot}"
    img = ROOT / "posted" / f"{name}.jpg"; done = ROOT / "posted" / f"{name}.done"

    if a.dry_run:
        out = ROOT / "preview" / f"{name}.jpg"; render_many([(it, out)], story=STORY)
        (ROOT / "preview" / f"{name}.txt").write_text(cap, encoding="utf-8")
        print("Önizleme hazır:", out); return

    if done.exists():
        print("Bu gönderi zaten paylaşılmış, atlanıyor:", name); return

    token = os.environ.get("IG_TOKEN", "").strip()
    if not token: raise SystemExit("IG_TOKEN tanımlı değil.")
    token = "".join(token.split())
    print(f"Anahtar kontrolü: uzunluk={len(token)}, başlangıç={token[:3]}")
    global GRAPH
    GRAPH = f"https://graph.instagram.com/{API_VER}" if token.startswith("IG") else f"https://graph.facebook.com/{API_VER}"
    token = refresh_token(token)

    render_many([(it, img)], story=STORY)
    repo = os.environ["GITHUB_REPOSITORY"]; branch = os.environ.get("GITHUB_REF_NAME", "main")
    sh("git", "config", "user.name", "payzi-bot"); sh("git", "config", "user.email", "payzi-bot@users.noreply.github.com")
    prune(); sh("git", "add", "-A", "posted")
    if sh("git", "status", "--porcelain", "posted").stdout.strip():
        sh("git", "commit", "-m", f"görsel {name}"); sh("git", "pull", "--rebase", "origin", branch, check=False); sh("git", "push", "origin", f"HEAD:{branch}")
    url = f"https://raw.githubusercontent.com/{repo}/{branch}/posted/{name}.jpg"
    if not wait_url(url): raise SystemExit(f"Görsel adresi açılmıyor (depo herkese açık mı?): {url}")

    if token.startswith("IG"):
        me = ig("GET", "me", params={"fields": "user_id,username", "access_token": token})
        uid = me.get("user_id") or me.get("id")
    else:
        uid = IG_USER_ID; me = ig("GET", uid, params={"fields": "username", "access_token": token})
    print("Hesap:", me.get("username"))
    params = {"image_url": url, "access_token": token}
    if STORY: params["media_type"] = "STORIES"
    else: params["caption"] = cap
    if os.environ.get("AI_LABEL") == "1": params["is_ai_generated"] = "true"
    try:
        c = ig("POST", f"{uid}/media", data=params)
    except SystemExit as e:
        if "is_ai_generated" in params:
            params.pop("is_ai_generated"); c = ig("POST", f"{uid}/media", data=params)
        else: raise
    cid = c["id"]
    for _ in range(30):
        st = ig("GET", cid, params={"fields": "status_code", "access_token": token}).get("status_code")
        if st == "FINISHED": break
        if st in ("ERROR", "EXPIRED"): raise SystemExit(f"Medya hazırlanamadı: {st}")
        time.sleep(4)
    p = ig("POST", f"{uid}/media_publish", data={"creation_id": cid, "access_token": token})
    print("PAYLAŞILDI:", p.get("id"), name)
    done.write_text(str(p.get("id"))); sh("git", "add", "-A", "posted")
    sh("git", "commit", "-m", f"paylaşıldı {name}", check=False); sh("git", "pull", "--rebase", "origin", branch, check=False); sh("git", "push", "origin", f"HEAD:{branch}", check=False)

if __name__ == "__main__":
    main()
