"""Son Yaprak parçalarını Meta API ile Instagram'a Reels olarak yükler.

    python3 yayin/instagram.py hesap                bağlantıyı dener (yalnızca okur)
    python3 yayin/instagram.py onizle  B04-P1       ne gideceğini gösterir (internete bir şey göndermez)
    python3 yayin/instagram.py yukle   B04-P1       videoyu yükler, YAYINLAMAZ; kap numarası verir (24 saat geçerli)
    python3 yayin/instagram.py durum   <kap>
    python3 yayin/instagram.py yayinla B04-P1 <kap> PAYLAŞIR + ilk yorumu yazar: yalnızca kullanıcı onayından sonra
    python3 yayin/instagram.py sayilar [n]          son n paylaşımın sayıları

Hesap adı yayin/instagram-hesap.txt dosyasından okunur. Anahtar burada tutulmaz; ortamın ağ sırları ekler.
Kapak, herkese açık GitHub deposundaki JPG'den alınır: önce commit + push gerekir.
"""
import datetime, json, os, re, subprocess, sys, time
V = "v27.0"; API = f"https://graph.facebook.com/{V}"
Y = os.path.dirname(os.path.abspath(__file__)); KOK = os.path.dirname(Y)
KAYIT = Y + "/instagram-kayit.json"
HAM = "https://raw.githubusercontent.com/Trend7Mark/sonyaprak/main/kapaklar/instagram/"
YASAK = r"yaprak\s*dökümü|yaprakdökümü|reşat\s*nuri|reşatnuri|güntekin"   # 1 Ocak 2027'ye kadar


def curl(*a, limit=60):
    r = subprocess.run(["curl", "-sS", "-m", str(limit), *a], capture_output=True, text=True)
    if r.returncode: sys.exit("curl: " + r.stderr.strip())
    try: return json.loads(r.stdout)
    except ValueError: sys.exit("beklenmeyen yanıt: " + r.stdout[:300])


def ok(d):
    if "error" in d: sys.exit("Meta: " + json.dumps(d["error"], ensure_ascii=False)[:500])
    return d


def hesap():
    f = Y + "/instagram-hesap.txt"; ad = open(f).read().strip().lstrip("@") if os.path.exists(f) else ""
    l = ok(curl(f"{API}/me/assigned_instagram_accounts?fields=id,username"))["data"]
    print("anahtarın gördüğü hesaplar:", ", ".join("@" + a["username"] for a in l) or "yok")
    if not ad: sys.exit("Son Yaprak hesabının adı yayin/instagram-hesap.txt dosyasına yazılmamış")
    for a in l:
        if a["username"].lower() == ad.lower(): return a["id"]
    sys.exit(f"@{ad} bu anahtara bağlı değil")


def paket(kod):
    m = re.fullmatch(r"(B\d\d)-P(\d)", kod) or sys.exit("kod B04-P1 gibi olmalı")
    d = f"{Y}/{kod}"; b = open(d + "/instagram-aciklama.txt", encoding="utf-8").read()
    p = re.split(r"^=+ (.+?) =+\s*$", b, flags=re.M); s = {p[i].split(" (")[0]: p[i + 1].strip() for i in range(1, len(p), 2)}
    a, y = s["AÇIKLAMA"], s["İLK YORUM"].replace("📌 ", "")
    if datetime.date.today() < datetime.date(2027, 1, 1) and re.search(YASAK, (a + y).lower()): sys.exit("açıklamada yasaklı ad var")
    if len(a) > 2200 or a.count("#") > 30: sys.exit("açıklama Instagram sınırını aşıyor")
    return dict(video=f"{d}/{m[1]}-parca{m[2]}-yayin-hafif.mp4", kapak=f"{kod}-kapak.jpg", aciklama=a, yorum=y)


def kayit(): return json.load(open(KAYIT)) if os.path.exists(KAYIT) else {}


def onizle(kod):
    p = paket(kod); v = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_name,width,height,pix_fmt", "-of", "json", p["video"]], capture_output=True, text=True, check=True).stdout)
    s = v["streams"][0]; sn = float(v["format"]["duration"])
    if s["pix_fmt"] != "yuv420p" or (s["width"], s["height"]) != (1080, 1920) or sn > 180: sys.exit("video uygun değil: " + str(s))
    if not os.path.exists(f"{KOK}/kapaklar/instagram/{p['kapak']}"): sys.exit("kapak yok: " + p["kapak"])
    print(f"{kod} | {sn:.0f} sn | {os.path.getsize(p['video'])/1e6:.1f} MB | kapak {p['kapak']}\n---\n{p['aciklama']}\n--- ilk yorum\n{p['yorum']}\n---")
    return p


def yukle(kod):
    if kod in kayit(): sys.exit("zaten paylaşılmış: " + kayit()[kod])
    p = onizle(kod); h = hesap(); k = HAM + p["kapak"]
    if subprocess.run(["curl", "-sfIL", "-m", "30", "-o", "/dev/null", k]).returncode: sys.exit("kapak GitHub'da görünmüyor: " + k)
    c = ok(curl("-X", "POST", f"{API}/{h}/media", "--form-string", "upload_type=resumable", "--form-string", "media_type=REELS", "--form-string", "share_to_feed=true",
                "--form-string", "cover_url=" + k, "--form-string", "caption=" + p["aciklama"]))["id"]
    print("kap", c, flush=True)
    for n in range(1, 6):   # ilk gönderim çoğu kez reddediliyor; aynı kaba yeniden göndermek yeterli (paylaşım yapmaz)
        r = curl("-X", "POST", f"https://rupload.facebook.com/ig-api-upload/{V}/{c}", "-H", "offset: 0", "-H", f"file_size: {os.path.getsize(p['video'])}",
                 "-H", "Content-Type: application/octet-stream", "--data-binary", "@" + p["video"], limit=300)
        print(f"gönderim {n}:", json.dumps(r)[:160], flush=True)
        if r.get("success"): break
        time.sleep(8)
    for _ in range(50):
        s = durum(c)
        if s["status_code"] != "IN_PROGRESS": break
        time.sleep(6)
    print("kap", c, "->", s)
    if s["status_code"] != "FINISHED": sys.exit(1)


def durum(c): return ok(curl(f"{API}/{c}?fields=status_code,status"))


def yayinla(kod, c):
    k = kayit()
    if kod in k: sys.exit("zaten paylaşılmış: " + k[kod])
    s = durum(c)
    if s["status_code"] != "FINISHED": sys.exit("hazır değil: " + str(s))
    p = paket(kod); m = ok(curl("-X", "POST", f"{API}/{hesap()}/media_publish", "--form-string", "creation_id=" + c, limit=120))["id"]
    k[kod] = m; json.dump(k, open(KAYIT, "w"), indent=1)   # önce kaydet: ikinci kez paylaşılmasın
    print("yorum:", curl("-X", "POST", f"{API}/{m}/comments", "--form-string", "message=" + p["yorum"]))
    print("paylaşıldı:", curl(f"{API}/{m}?fields=permalink").get("permalink"))


def sayilar(n=12):
    for m in ok(curl(f"{API}/{hesap()}/media?fields=id,timestamp,caption,permalink,like_count,comments_count&limit={int(n)}"))["data"]:
        v = {x["name"]: x["values"][0]["value"] for x in curl(f"{API}/{m['id']}/insights?metric=views,reach,saved,shares,ig_reels_avg_watch_time").get("data", [])}
        print(m["timestamp"][:16], v, "beğeni", m.get("like_count"), "yorum", m.get("comments_count"), "|", (m.get("caption") or "").split("\n")[0][:60], m["permalink"])


if __name__ == "__main__":
    isler = dict(hesap=lambda: print("bağlı:", hesap()), onizle=onizle, yukle=yukle, durum=lambda c: print(durum(c)), yayinla=yayinla, sayilar=sayilar)
    if len(sys.argv) < 2 or sys.argv[1] not in isler: sys.exit(__doc__)
    isler[sys.argv[1]](*sys.argv[2:])
