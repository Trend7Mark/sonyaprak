"""B04 yayın sürümü: kare planı (neon/B04-kare-plani.json, Astra) + efekt yatağı + altyazı.
Kullanım: python3 yayin_b03.py N   (N = 1, 2, 3)"""
import json, re, subprocess, os, sys
import numpy as np

N_ = sys.argv[1]
P = '/home/user/SonYaprak'
K = f'{P}/kareler/B04-P{N_}'
SFX = f'{P}/ses/sfx'
OUTD = f'{P}/yayin/B04-P{N_}'
os.makedirs(OUTD, exist_ok=True)
SP = '/tmp/claude-0/s/701792002554/scratchpad'
VOICE = f'{P}/ses/B04-P{N_}/B04-parca{N_}-ses.mp3'
SR = 44100

def load(path, sr=SR):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

voice = load(VOICE)
RZ = json.load(open(f'{P}/ses/B04-P{N_}/replik-zamanlari.json'))
# replikler arasına ek boşluk (Neon video raporu): P2 telefon çalma sesi için, P3 'Gece yarısı.' öncesi nefes
GAP = {}
# açılış: en güçlü replik öne (metin eksilmez). P1: 2,3,4,1 · P2: 4. repliğin 2. cümlesi kanca olarak başta · P3: 2,1
for i, r in enumerate(RZ): r.append(i + 1)
def dilim(a, b): return voice[int(max(0, a) * SR):int(b * SR)].copy()
def sus(t): return np.zeros(int(t * SR), np.float32)
SIRA = {'1': [2, 3, 4, 1], '2': [0], '3': [2, 1]}[N_]; par, yeni, t = [sus(0.12)], [], 0.12
for k in SIRA:
    if k: a, b, ad, tx = RZ[k - 1][1], RZ[k - 1][2], RZ[k - 1][0], RZ[k - 1][3]
    else:      # P2 kancası: cümle arasındaki sessizlikten kes
        r = RZ[3]; f = int(.02 * SR); x = dilim(r[1] + .8, r[2] - 1.5); e = [float((x[q:q + 5 * f] ** 2).mean()) for q in range(0, len(x) - 5 * f, f)]
        a, b, ad, tx = r[1] + .8 + int(np.argmin(e)) * .02 + .05, r[2], r[0], r[3].split('. ', 1)[1]
    c = dilim(a - .02, b + .04); q = int(.015 * SR); c[:q] *= np.linspace(0, 1, q); c[-q:] *= np.linspace(1, 0, q)
    par += [c, sus(.45)]; yeni.append([ad, t + .02, t + .02 + b - a, tx, k]); t += len(c) / SR + .45
son = max(SIRA); ks = max(RZ[son][1] - .5, RZ[son - 1][2] + .08 if son else 0) if son else 0   # önceki repliğin sonu sızmasın
if N_ == '2': par.append(sus(.45)); t += .45   # kancadan sonra nefes
ks = ks; kay = t - ks - (0 if N_ != '1' else -.4)
if N_ == '1': par.append(sus(.4))
par.append(dilim(ks, len(voice) / SR)); voice = np.concatenate(par)
RZ = yeni + [[r[0], r[1] + kay, r[2] + kay, r[3], r[4]] for r in RZ[son:]]
for k in sorted(GAP, reverse=True):
    cut = int((RZ[k - 1][2] + RZ[k][1]) / 2 * SR)
    voice = np.concatenate([voice[:cut], np.zeros(int(GAP[k] * SR), np.float32), voice[cut:]])
    for r in RZ[k:]: r[1] += GAP[k]; r[2] += GAP[k]
# replik seviyesi dengeleme: her replik medyana doğru, en fazla ±4 dB (fısıltı karakteri korunur)
def rms(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
lv = [rms(voice[int(r[1] * SR):int(r[2] * SR)]) for r in RZ]; med = float(np.median(lv))
for r, l in zip(RZ, lv):
    g = float(np.clip((med - l) * 0.75, -4, 4)) + (1.5 if r[0] == 'ALİ RIZA' else 0); a, b = int(r[1] * SR), int(r[2] * SR)
    voice[a:b] *= 10 ** (g / 20)
DUR = len(voice) / SR
L = [(r[0], r[3]) for r in RZ]
starts = [r[1] + 0.06 for r in RZ]; ends = [r[2] - 0.06 for r in RZ]

# sesteki duraklamalar (parça sınırlarını bunlara oturtmak için)
fr = int(0.02 * SR); en_ = np.sqrt(np.convolve(voice ** 2, np.ones(fr) / fr, 'same')[::fr]); sil = en_ < 0.006
pauses, k0 = [], None
for k, v in enumerate(np.append(sil, False)):
    if v and k0 is None: k0 = k
    elif not v and k0 is not None:
        if (k - k0) * 0.02 >= 0.22: pauses.append((k0 + k) / 2 * 0.02)
        k0 = None
BAG = {'kasım', 'ikimizin', 'paltosunun', 'yarın', 'elimi', 'çınar', 'mum', 'altın', 'yüz', 'yıllık', 'sarı', 'yüzüklü', 'babasının'}
def sentences(t):
    out, cur = [], []
    for w in t.split():
        cur.append(w)
        if re.search(r'[.?!…]["”]?$', w): out.append(' '.join(cur)); cur = []
    if cur: out.append(' '.join(cur))
    res = []
    for x in out:   # uzun cümle: virgülden ya da ortadan iki dengeli parça
        if len(x) <= 50: res.append((x, 1)); continue
        ws = x.split(); best = None
        for j in range(2, len(ws) - 1):
            a, b = ' '.join(ws[:j]), ' '.join(ws[j:])
            sc = abs(len(a) - len(b)) - (15 if a.endswith(',') else 0) + (60 if ws[j-1].lower() in BAG else 0) + (25 if len(ws[j-1]) < 4 or len(ws[j]) < 3 else 0)
            if best is None or sc < best[0]: best = (sc, a, b)
        res += [(best[1], 0), (best[2], 0)]
    ch, full = [], []   # kısa tam cümleleri birleştir (en fazla ~44 karakter); bölünmüş yarılar ayrı kalır
    for x, f in res:
        if ch and f and full[-1] and len(ch[-1]) + len(x) < 44: ch[-1] += ' ' + x
        else: ch.append(x); full.append(f)
    return ch
KART = []
for i, (sp, tx) in enumerate(L):
    ch = sentences(tx); a0, a1 = starts[i] - 0.05, ends[i]; tot = sum(map(len, ch)); acc = 0; bn = [a0]
    for x in ch[:-1]:
        acc += len(x); est = a0 + (a1 - a0) * acc / tot
        near = [p for p in pauses if bn[-1] + 0.5 < p < a1 - 0.3 and abs(p - est) < 0.9]
        bn.append(max(min(near, key=lambda p: abs(p - est)) + 0.05 if near else est, bn[-1] + 0.6))
    bn.append(min(ends[i] + 0.4, (starts[i + 1] - 0.05) if i + 1 < len(L) else DUR + 0.5)); KART.append((ch, bn))
def bas(r, m=None):
    i = [q[4] for q in RZ].index(r)
    if not m: return max(0, starts[i] - 0.15) if i else 0.0
    ch, bn = KART[i]; return bn[[k for k, x in enumerate(ch) if m in x][0]]
# ---- kare planı: Astra'nın planı + Claude ve Neon düzeltmeleri. (replik, kare, hareket, kırpım, kart metni)
PL = {'1': [(2, '02', 'in'), (3, '03', 'left'), (4, '02', 'in'), (1, '01', 'out', (.2, .13, .66)), (5, '04', 'down'), (6, '05', 'down'), (7, '06', 'in'),
            (8, '05', 'right'), (9, '06', 'in'), (9, '05', 'out', None, 'Evde kimse'), (10, '07', 'in'), (11, '08', 'in'), (14, '07', 'right'), (15, '08', 'in'),
            (16, '07', 'in'), (17, '09', 'left'), (17, '24', 'in', None, 'Annem'), (18, '06', 'in'), (19, '09', 'out'), (20, '07', 'in'), (21, '08', 'in'), (22, '10', 'down')],
      '2': [(0, '13', 'in'), (1, '11', 'derin'), (2, '12', 'derin'), (4, '13', 'in'), (5, '14', 'right'), (6, '13', 'left'),
            (7, '14', 'in'), (8, '13', 'in'), (9, '14', 'in'), (10, '15', 'down'), (11, '16', 'in'), (13, '15', 'out'), (14, '17', 'derin'), (16, '19', 'in'),
            (17, '18', 'in'), (18, '19', 'down'), (19, '18', 'left'), (20, '17', 'in'), (20, '18', 'in', None, 'Baban bugün'), (21, '20', 'down'), (22, '18', 'in'), (22, '19', 'in', None, 'Ama beş')],
      '3': [(2, '21', 'in'), (1, '23', 'in'), (3, '22', 'in'), (4, '21', 'in', None, 'Sonra'), (5, '23', 'out'), (6, '22', 'in'), (6, '21', 'down', None, 'Hepinizin'),
            (7, '24', 'down', None, 'Ama annem'), (8, '25', 'in'), (10, '27', 'in'), (11, '22', 'in'), (12, '26', 'down'), (13, '25', 'right'), (15, '27', 'in'),
            (17, '28', 'derin'), (21, '29', 'down'), (22, '30', 'in'), (22, '17', 'in', None, 'Bir yanda babasının'), (22, '30', 'out', None, 'bir yanda yeni')]}[N_]
TAIL = 3.5 if N_ == '3' else 1.2
PL = [tuple(p) + (None,) * (5 - len(p)) for p in PL]; T0 = [bas(p[0], p[4]) for p in PL]; assert T0 == sorted(T0), T0
TOTAL = DUR + TAIL
shots = [(T0[k], T0[k + 1] if k + 1 < len(PL) else TOTAL, 'B4-' + PL[k][1]) for k in range(len(PL))]
HAR = [p[2] for p in PL]; CROP = {k: p[3] for k, p in enumerate(PL)}
for a, b, im in shots: print(f'{a:6.1f}-{b:6.1f} {im}')

# ---- efekt yatağı
N = int(TOTAL * SR) + SR
bed = np.zeros(N, np.float32)
def db(x): return 10 ** (x / 20)
def tile(clip, length, xf=0.08):
    f = int(xf * SR); out = clip.copy()
    while len(out) < length:
        r = np.linspace(0, 1, f)
        out = np.concatenate([out[:-f], out[-f:] * (1 - r) + clip[:f] * r, clip[f:]])
    return out[:length]
def put(name, t0, t1=None, gain=-20, fade=0.6, loop=False):
    if loop: return      # sürekli fon (rüzgâr, saat) konuşmanın arkasında uğultu gibi duyuluyor: kullanılmıyor
    c = load(f'{SFX}/{name}.mp3')
    nz = c[np.abs(c) > 1e-4]
    c = c / (np.sqrt(np.mean(nz ** 2)) + 1e-9)     # ham dosyalar çok farklı seviyede: önce RMS 0 dBFS'e, gain = hedef RMS
    i0 = int(max(0, t0) * SR)
    if loop: c = tile(c, int((t1 - t0) * SR))
    elif t1: c = c[:int((t1 - t0) * SR)]
    c = c[:N - i0].copy() * db(gain)
    f = min(int(fade * SR), len(c) // 2)
    if f: c[:f] *= np.linspace(0, 1, f); c[-f:] *= np.linspace(1, 0, f)
    bed[i0:i0 + len(c)] += c
def first(im): return [(a, b) for a, b, x in shots if x == im][0]

W = 'bos-ev-ruzgar'
if N_ == '1':
    put(W, 0, bas(5) + 0.3, gain=-42, fade=0.8, loop=True)                       # restoran: camın dışında poyraz
    put('ofis-saat', bas(5), TOTAL, gain=-44, fade=0.8, loop=True)   # Kadıköy dairesi: duvar saati
    put('kapi-adim', ends[-2] + 0.1, gain=-33, fade=0.1)                      # Lara kapıya yürüyor
elif N_ == '2':
    put(W, 0, bas(2), gain=-36, fade=0.8, loop=True)                       # dışarıda poyraz
    put(W, bas(2) - 0.6, TOTAL, gain=-43, fade=0.8, loop=True)
else:
    put(W, 0, bas(17), gain=-43, fade=0.8, loop=True)
    put(W, bas(17) - 0.8, TOTAL, gain=-33, fade=1.0, loop=True)            # rıhtım
mix = bed.copy(); mix[:len(voice)] += voice
mix = mix[:int(TOTAL * SR)]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-',
                '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), '-ac', '2', '-c:a', 'pcm_s16le', f'{SP}/p{N_}mix.wav'],
               input=mix.astype(np.float32).tobytes(), check=True)
if os.environ.get('SADECE_SES'):     # görüntüye dokunmadan yalnız sesi değiştir
    for ek in ('yayin', 'yayin-hafif'):
        v = f'{OUTD}/B04-parca{N_}-{ek}.mp4'; t = v.replace('.mp4', '-temiz.mp4')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', v, '-i', f'{SP}/p{N_}mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', t], check=True)
    sys.exit()

# ---- altyazı (replik içinde parçalar karakter oranıyla zamanlanır)
def ts(x): return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 0", "",
       "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       "Style: Sub,DejaVu Sans,54,&H00FFFFFF,&H00FFFFFF,&H00101010,&H96000000,1,0,0,0,100,100,0,0,1,4,1,2,80,80,330,1",
       "Style: Nar,DejaVu Serif,52,&H00B8E6F5,&H00FFFFFF,&H00101010,&H96000000,1,1,0,0,100,100,0,0,1,5,1,2,80,80,330,1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
LOWSUB = {'B4-07': 150, 'B4-12': 130, 'B4-13': 110, 'B4-20': 160, 'B4-23': 150, 'B4-16': 1500, 'B4-18': 480, 'B4-24': 130, 'B4-26': 1250, 'B4-28': 130, 'B4-29': 130, 'B4-30': 130}
def shot_at(t): return [im for a, b, im in shots if a <= t < b][0] if t < TOTAL else shots[-1][2]
for (s, _), (chunks, bounds) in zip(L, KART):
    for c, txt in enumerate(chunks):
        st, en = bounds[c], bounds[c + 1]; mv = LOWSUB.get(shot_at(st + 0.2), 0)
        ad = f"{{\\c&H7FC8F0&}}{s}:{{\\c&HFFFFFF&}} " if s != 'ANLATICI' and c == 0 else ''
        ass.append(f"Dialogue: 0,{ts(max(0, st))},{ts(en)},{'Nar' if s == 'ANLATICI' else 'Sub'},,0,0,{mv},,{ad}{txt}")
ass.append(f"Dialogue: 1,{ts(0)},{ts(4)},Nar,,0,0,0,,{{\\an8\\fs70\\pos(540,180)\\fad(400,600)}}SON YAPRAK")
ass.append(f"Dialogue: 1,{ts(0.3)},{ts(4)},Nar,,0,0,0,,{{\\an8\\fs46\\bord6\\shad3\\pos(540,270)\\fad(400,600)}}4. Bölüm · Boğaz ({N_}/3)")
if N_ == '3':   # bölüm sonu sorusu
    ass.append(f"Dialogue: 1,{ts(DUR + 0.3)},{ts(TOTAL)},Nar,,0,0,0,,{{\\an8\\fs54\\bord5\\pos(540,520)\\fad(500,500)}}Lara'nın yerinde olsan\\Nbabanla konuşur muydun?")
open(f'{OUTD}/altyazi.ass', 'w').write('\n'.join(ass) + '\n')

# ---- görüntü: yavaş zoom / kaydırma, 0.3 s geçişler
FPS = 30; UZUN = {'B4-04', 'B4-11', 'B4-17', 'B4-20', 'B4-24', 'B4-28', 'B4-29', 'B4-30'}
def xf(k): return 0.4 if shots[k][2] in UZUN or shots[k + 1][2] in UZUN else 0.1
parts = []
for k, (a, b, im) in enumerate(shots):
    d = b - a + (xf(k) if k + 1 < len(shots) else 0)
    n = int(round(d * FPS))
    e = f"(on/{n})"; cx, cy = "'iw/2-(iw/zoom/2)'", "'ih/2-(ih/zoom/2)'"
    z, x, y = {'derin': (f"'1+0.38*{e}'", cx, f"'(ih-ih/zoom)*{ {'B4-11': .55, 'B4-12': .22, 'B4-17': .62, 'B4-28': .7}.get(im, .5) }'"),
               'in': (f"'1+0.09*{e}'", cx, cy), 'out': (f"'1.09-0.09*{e}'", cx, cy),
               'right': ("'1.07'", f"'(iw-iw/zoom)*{e}'", cy), 'left': ("'1.07'", f"'(iw-iw/zoom)*(1-{e})'", cy),
               'down': ("'1.07'", cx, f"'(ih-ih/zoom)*{e}'"), 'up': ("'1.07'", cx, f"'(ih-ih/zoom)*(1-{e})'")}[HAR[k]]
    pre = ''
    if CROP.get(k):
        cx, cy, s = CROP[k]; pre = f"crop=iw*{s}:ih*{s}:iw*{cx}:ih*{cy},"
    out = f'{SP}/p{N_}seg{k:02d}.mp4'
    vf = (f"{pre}crop=iw*0.965:ih*0.965,scale=2160:3840:flags=lanczos,setsar=1,"
          f"zoompan=z={z}:x={x}:y={y}:d={n}:s=1080x1920:fps={FPS},format=yuv420p")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', f'{P}/kareler/B04-P{(int(im[3:]) - 1) // 10 + 1}/{im}.png', '-vf', vf,
                    '-frames:v', str(n), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', out], check=True)
    parts.append((out, d))
inputs, flt, off, last = [], [], 0.0, '0:v'
for p, d in parts: inputs += ['-i', p]
for k in range(1, len(parts)):
    off += parts[k - 1][1] - xf(k - 1)
    flt.append(f"[{last}][{k}:v]xfade=transition=fade:duration={xf(k - 1)}:offset={off:.3f}[v{k}]"); last = f'v{k}'
flt.append(f"[{last}]subtitles={OUTD}/altyazi.ass,fade=t=out:st={TOTAL - 1.2:.2f}:d=1.2[vout]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-i', f'{SP}/p{N_}mix.wav',
                '-filter_complex', ';'.join(flt), '-map', '[vout]', '-map', f'{len(parts)}:a',
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-preset', 'medium', '-crf', '21', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                '-movflags', '+faststart', f'{OUTD}/B04-parca{N_}-yayin.mp4'], check=True)
for p, _ in parts: os.remove(p)
print('ok', round(TOTAL, 2))
