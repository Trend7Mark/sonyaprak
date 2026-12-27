"""B03 yayın sürümü: kare planı (neon/B03-kare-plani.json, Astra) + efekt yatağı + altyazı.
Kullanım: python3 yayin_b03.py N   (N = 1, 2, 3)"""
import json, re, subprocess, os, sys
import numpy as np

N_ = sys.argv[1]
P = '/home/user/SonYaprak'
K = f'{P}/kareler/B03-P{N_}'
SFX = f'{P}/ses/sfx'
OUTD = f'{P}/yayin/B03-P{N_}'
os.makedirs(OUTD, exist_ok=True)
SP = '/tmp/claude-0/s/701792002554/scratchpad'
VOICE = f'{P}/ses/B03-P{N_}/B03-parca{N_}-ses.mp3'
SR = 44100

def load(path, sr=SR):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

voice = load(VOICE)
RZ = json.load(open(f'{P}/ses/B03-P{N_}/replik-zamanlari.json'))
# replikler arasına ek boşluk (Neon video raporu): P2 telefon çalma sesi için, P3 'Gece yarısı.' öncesi nefes
GAP = {'2': {15: 2.4}, '3': {16: 0.7}}.get(N_, {})
for k in sorted(GAP, reverse=True):
    cut = int((RZ[k - 1][2] + RZ[k][1]) / 2 * SR)
    voice = np.concatenate([voice[:cut], np.zeros(int(GAP[k] * SR), np.float32), voice[cut:]])
    for r in RZ[k:]: r[1] += GAP[k]; r[2] += GAP[k]
# replik seviyesi dengeleme: her replik medyana doğru, en fazla ±4 dB (fısıltı karakteri korunur)
def rms(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
lv = [rms(voice[int(r[1] * SR):int(r[2] * SR)]) for r in RZ]; med = float(np.median(lv))
for r, l in zip(RZ, lv):
    g = float(np.clip((med - l) * 0.6, -4, 4)); a, b = int(r[1] * SR), int(r[2] * SR)
    voice[a:b] *= 10 ** (g / 20)
DUR = len(voice) / SR
L = [(r[0], r[3]) for r in RZ]
starts = [r[1] + 0.06 for r in RZ]; ends = [r[2] - 0.06 for r in RZ]

# ---- kare planı (Astra), Claude düzeltmeleri
PLAN = {x[0]: x for x in json.load(open('/home/user/sonyaprak/neon/B03-kare-plani.json'))[N_]}
if N_ == '3':
    PLAN[20] = [20, 'B3-28']          # B3-29 dört replik üst üste (~21 sn) olmasın: titreşimde uyuyan Emre
    PLAN[4] = [4, 'B3-22']            # 1,5 sn'lik B3-21 ara kesmesi olmasın (Neon)
CROP = {'B3-10': (0.11, 0.0, 0.78)}   # ayakkabı rengi tutarsızlığı: alt kenar kadraj dışı
segs = []
for i in range(len(L)):
    st = 0.0 if i == 0 else starts[i] - 0.15
    en = (starts[i + 1] - 0.15) if i + 1 < len(L) else DUR
    p = PLAN[i + 1]; im = p[1]; cur = st
    if len(p) > 2:
        c = starts[i] + p[2][0] - 0.1
        segs.append((cur, c, im)); cur, im = c, p[2][1]
    segs.append((cur, en, im))
TAIL = 3.5 if N_ == '3' else 1.2
segs[-1] = (segs[-1][0], DUR + TAIL, segs[-1][2])
clean = []
for a, b, im in segs:
    if clean and (clean[-1][2] == im or b - a < 1.3):
        clean[-1] = (clean[-1][0], b, clean[-1][2])
    else:
        clean.append((a, b, im))
shots = clean
TOTAL = shots[-1][1]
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
    if loop: return      # sürekli fon (rüzgâr, saat, ortam) konuşmanın arkasında uğultu gibi duyuluyor: kullanılmıyor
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

if N_ == '1':
    put('bos-ev-ruzgar', 0, TOTAL, gain=-40, fade=1.0, loop=True)            # rezidans gece, camlara rüzgâr
    put('kapi-adim', first('B3-10')[0] + 1.0, gain=-30, fade=0.1)             # Defne odadan çıkıyor
elif N_ == '2':
    t_in = first('B3-12')[0]
    put('santiye-sokak', 0, t_in + 0.5, gain=-38, fade=0.8, loop=True)      # şube kapısı, sabah
    put('ofis-ortam', t_in - 0.3, TOTAL, gain=-43, fade=1.0, loop=True)      # boş şube, floresan
    put('ofis-saat', t_in, TOTAL, gain=-45, fade=1.0, loop=True)
    put('telefon-arama', ends[14] + 0.25, starts[15] - 0.3, gain=-32, fade=0.1)  # babasını arıyor: anlatıcıdan sonra, boşlukta
else:
    put('bos-ev-ruzgar', 0, TOTAL, gain=-39, fade=1.0, loop=True)            # rüzgâr, yaprak cama vuruyor
mix = bed.copy(); mix[:len(voice)] += voice
mix = mix[:int(TOTAL * SR)]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-',
                '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), '-ac', '2', '-c:a', 'pcm_s16le', f'{SP}/p{N_}mix.wav'],
               input=mix.astype(np.float32).tobytes(), check=True)
if os.environ.get('SADECE_SES'):     # görüntüye dokunmadan yalnız sesi değiştir
    for ek in ('yayin', 'yayin-hafif'):
        v = f'{OUTD}/B03-parca{N_}-{ek}.mp4'; t = v.replace('.mp4', '-temiz.mp4')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', v, '-i', f'{SP}/p{N_}mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', t], check=True)
    sys.exit()

# ---- altyazı (replik içinde parçalar karakter oranıyla zamanlanır)
def ts(x): return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 0", "",
       "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       "Style: Sub,DejaVu Sans,54,&H00FFFFFF,&H00FFFFFF,&H00101010,&H96000000,1,0,0,0,100,100,0,0,1,4,1,2,80,80,330,1",
       "Style: Nar,DejaVu Serif,52,&H00B8E6F5,&H00FFFFFF,&H00101010,&H96000000,0,1,0,0,100,100,0,0,1,4,1,2,80,80,330,1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
# sesteki duraklamalar (parça sınırlarını bunlara oturtmak için)
fr = int(0.02 * SR); en_ = np.sqrt(np.convolve(voice ** 2, np.ones(fr) / fr, 'same')[::fr]); sil = en_ < 0.006
pauses, k0 = [], None
for k, v in enumerate(np.append(sil, False)):
    if v and k0 is None: k0 = k
    elif not v and k0 is not None:
        if (k - k0) * 0.02 >= 0.22: pauses.append((k0 + k) / 2 * 0.02)
        k0 = None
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
            sc = abs(len(a) - len(b)) - (15 if a.endswith(',') else 0) + (25 if len(ws[j-1]) < 4 or len(ws[j]) < 3 else 0)
            if best is None or sc < best[0]: best = (sc, a, b)
        res += [(best[1], 0), (best[2], 0)]
    ch, full = [], []   # kısa tam cümleleri birleştir (en fazla ~44 karakter); bölünmüş yarılar ayrı kalır
    for x, f in res:
        if ch and f and full[-1] and len(ch[-1]) + len(x) < 44: ch[-1] += ' ' + x
        else: ch.append(x); full.append(f)
    return ch
LOWSUB = {'B3-08': 150, 'B3-09': 230, 'B3-23': 150, 'B3-30': 100, 'B3-11': 640}  # el/nesne/yaprak üstüne binmesin
def shot_at(t): return [im for a, b, im in shots if a <= t < b][0] if t < TOTAL else shots[-1][2]
for i, (s, t) in enumerate(L):
    chunks = sentences(t.replace('Pos ', 'POS '))
    a0, a1 = starts[i] - 0.05, ends[i]
    line_end = min(ends[i] + 0.4, (starts[i + 1] - 0.05) if i + 1 < len(L) else TOTAL)
    tot = sum(len(c) for c in chunks); acc = 0; bounds = [a0]
    for txt in chunks[:-1]:
        acc += len(txt); est = a0 + (a1 - a0) * acc / tot
        near = [p for p in pauses if a0 + 0.4 < p < a1 - 0.3 and abs(p - est) < 1.5 and p > bounds[-1] + 0.6]
        bounds.append(min(near, key=lambda p: abs(p - est)) + 0.05 if near else est)
    bounds.append(line_end)
    for c, txt in enumerate(chunks):
        st, en = bounds[c], bounds[c + 1]
        mv = LOWSUB.get(shot_at(st + 0.2), 0)
        if s == 'ANLATICI': ass.append(f"Dialogue: 0,{ts(max(0, st))},{ts(en)},Nar,,0,0,{mv},,{txt}")
        elif c == 0: ass.append(f"Dialogue: 0,{ts(max(0, st))},{ts(en)},Sub,,0,0,{mv},,{{\\c&H7FC8F0&}}{s}:{{\\c&HFFFFFF&}} {txt}")
        else: ass.append(f"Dialogue: 0,{ts(max(0, st))},{ts(en)},Sub,,0,0,{mv},,{txt}")
ass.append(f"Dialogue: 1,{ts(0)},{ts(4)},Nar,,0,0,0,,{{\\an8\\fs70\\pos(540,180)\\fad(400,600)}}SON YAPRAK")
ass.append(f"Dialogue: 1,{ts(0.3)},{ts(4)},Nar,,0,0,0,,{{\\an8\\fs46\\bord6\\shad3\\pos(540,270)\\fad(400,600)}}3. Bölüm · Açık")
if N_ == '3':   # bölüm sonu sorusu
    ass.append(f"Dialogue: 1,{ts(DUR + 0.3)},{ts(TOTAL)},Nar,,0,0,0,,{{\\an8\\fs54\\bord5\\pos(540,50)\\fad(500,500)}}Defne yarın saat ikide\\Nkiminle buluşacak?")
open(f'{OUTD}/altyazi.ass', 'w').write('\n'.join(ass) + '\n')

# ---- görüntü: yavaş zoom / kaydırma, 0.3 s geçişler
FPS = 30; XF = 0.3
parts = []
for k, (a, b, im) in enumerate(shots):
    d = b - a + (XF if k + 1 < len(shots) else 0)
    n = int(round(d * FPS))
    mode = k % 3
    if mode == 0: z, x, y = f"'1+0.08*on/{n}'", "'iw/2-(iw/zoom/2)'", "'ih/2-(ih/zoom/2)'"
    elif mode == 1: z, x, y = f"'1.08-0.08*on/{n}'", "'iw/2-(iw/zoom/2)'", "'ih/2-(ih/zoom/2)'"
    else: z, x, y = "'1.06'", f"'(iw-iw/zoom)*on/{n}'", "'ih/2-(ih/zoom/2)'"
    pre = ''
    if im in CROP:
        cx, cy, s = CROP[im]; pre = f"crop=iw*{s}:ih*{s}:iw*{cx}:ih*{cy},"
    out = f'{SP}/seg{k:02d}.mp4'
    vf = (f"{pre}scale=1080:1920,setsar=1,scale=2160:3840,"
          f"zoompan=z={z}:x={x}:y={y}:d={n}:s=1080x1920:fps={FPS},format=yuv420p")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', f'{K}/{im}.jpg', '-vf', vf,
                    '-frames:v', str(n), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', out], check=True)
    parts.append((out, d))
inputs, flt, off, last = [], [], 0.0, '0:v'
for p, d in parts: inputs += ['-i', p]
for k in range(1, len(parts)):
    off += parts[k - 1][1] - XF
    flt.append(f"[{last}][{k}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}[v{k}]"); last = f'v{k}'
flt.append(f"[{last}]subtitles={OUTD}/altyazi.ass,fade=t=out:st={TOTAL - 1.2:.2f}:d=1.2[vout]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-i', f'{SP}/p{N_}mix.wav',
                '-filter_complex', ';'.join(flt), '-map', '[vout]', '-map', f'{len(parts)}:a',
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-preset', 'medium', '-crf', '21', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                '-movflags', '+faststart', f'{OUTD}/B03-parca{N_}-yayin.mp4'], check=True)
for p, _ in parts: os.remove(p)
print('ok', round(TOTAL, 2))
