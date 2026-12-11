# -*- coding: utf-8 -*-
"""Payzi Live – haftalık hesap raporu. Çıktı: docs/rapor.html + docs/rapor.json (GitHub Pages)."""
import datetime as dt, html, json, os, pathlib, requests
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parent.parent
TR = ZoneInfo("Europe/Istanbul")
UID = os.environ.get("IG_USER_ID", "17841461669656021").strip()
TOKEN = "".join(os.environ.get("IG_TOKEN", "").split())
VER = os.environ.get("IG_API_VERSION", "v23.0")
BASE = ("https://graph.instagram.com" if TOKEN.startswith("IG") else "https://graph.facebook.com") + "/" + VER

def get(path, **params):
    params["access_token"] = TOKEN
    r = requests.get(f"{BASE}/{path}", params=params, timeout=40)
    try: j = r.json()
    except Exception: j = {"raw": r.text}
    return j

def stories_last_days(n=7):
    today = dt.datetime.now(TR).date(); c = 0
    for f in (ROOT / "posted").glob("*.done"):
        try:
            d = dt.date.fromisoformat(f.name[:10])
            if 0 <= (today - d).days < n: c += 1
        except ValueError: pass
    return c

def build_page(hist):
    rows = []
    for i, h in enumerate(reversed(hist)):
        j = len(hist) - 1 - i
        prev = hist[j - 1]["followers"] if j > 0 and hist[j - 1].get("followers") is not None else None
        d = "" if prev is None or h.get("followers") is None else f"{h['followers'] - prev:+d}"
        rows.append(f"<tr><td>{html.escape(h['date'])}</td><td>{h.get('followers','-')}</td><td>{d or '-'}</td>"
                    f"<td>{h.get('stories','-')}</td><td>{h.get('reach','-')}</td></tr>")
    last = hist[-1]
    note = "" if last.get("reach") is not None else "<p class='n'>Erişim sayısı gösterilemiyor: Meta uygulamasında istatistik izni kapalı.</p>"
    return f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Payzi haftalık rapor</title><style>
body{{margin:0;background:#12051f;color:#fff;font-family:system-ui,sans-serif;padding:16px;max-width:560px;margin:auto}}
h1{{font-size:20px}} .k{{display:flex;gap:10px}} .k div{{flex:1;background:#241036;border-radius:14px;padding:12px;text-align:center}}
.k b{{display:block;font-size:26px}} table{{width:100%;border-collapse:collapse;margin-top:18px;font-size:14px}}
td,th{{padding:8px 4px;border-bottom:1px solid #3a2057;text-align:center}} .n{{font-size:13px;opacity:.8}}</style></head><body>
<h1>Payzi haftalık rapor · payzilive</h1>
<div class="k"><div><b>{last.get('followers','-')}</b>takipçi</div><div><b>{last.get('stories','-')}</b>hikâye (son 7 gün)</div><div><b>{last.get('reach','-')}</b>erişim (7 gün)</div></div>
{note}
<table><tr><th>Tarih</th><th>Takipçi</th><th>Değişim</th><th>Hikâye</th><th>Erişim</th></tr>{"".join(rows)}</table>
<p class="n">Her pazartesi sabahı yenilenir.</p></body></html>'''

def main():
    if not TOKEN: raise SystemExit("IG_TOKEN yok")
    now = dt.datetime.now(TR)
    info = get(UID, fields="username,followers_count,media_count")
    if "error" in info: raise SystemExit(f"Instagram API hatası: {info['error'].get('message')}")
    entry = {"date": now.strftime("%d.%m.%Y"), "followers": info.get("followers_count"),
             "stories": stories_last_days(), "reach": None}
    until = int(now.timestamp()); since = until - 7 * 86400
    ins = get(f"{UID}/insights", metric="reach", period="day", since=since, until=until)
    try:
        entry["reach"] = sum(v["value"] for v in ins["data"][0]["values"])
    except Exception:
        print("Erişim alınamadı:", ins.get("error", {}).get("message", "veri yok"))
    out = ROOT / "docs"; out.mkdir(exist_ok=True)
    jf = out / "rapor.json"
    hist = json.loads(jf.read_text(encoding="utf-8")) if jf.exists() else []
    hist.append(entry); hist = hist[-26:]
    jf.write_text(json.dumps(hist, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "rapor.html").write_text(build_page(hist), encoding="utf-8")
    (out / ".nojekyll").write_text("")
    print("Rapor hazır:", entry)

if __name__ == "__main__":
    main()
