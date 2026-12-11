"""B01 Parça 2 — yayın sürümü: 12 kare, efekt yatağı, altyazı."""
import json, re, difflib, subprocess, os
import numpy as np

P = '/home/user/SonYaprak'
K = f'{P}/kareler/B01-P2'
SFX = f'{P}/ses/sfx'
OUTD = f'{P}/yayin/B01-P2'
os.makedirs(OUTD, exist_ok=True)
SP = '/tmp/claude-0/s/701792002554/scratchpad'
VOICE = f'{P}/ses/B01-P2/B01-parca2-ses.mp3'
SR = 44100

def load(path, sr=SR):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

voice = load(VOICE); DUR = len(voice) / SR
words = json.load(open(f'{SP}/p2words_v2.json'))
NUM = {'otuz': '30', 'yüz': '100'}
def norm(t):
    t = t.lower().replace('i̇', 'i'); t = re.sub(r"[^\wçğıöşü]", '', t); return NUM.get(t, t)

L = []
for l in open(f'{P}/ses/B01-parca2.txt').read().split('\n'):
    if l.startswith('[') and not l.startswith('[ORTAK'):
        L.append((l[1:l.index(']')], re.sub(r'\[[^\]]+\]\s*', '', l).strip()))
stoks, owner = [], []
for i, (s, t) in enumerate(L):
    for w in t.split(): stoks.append(norm(w)); owner.append(i)
sm = difflib.SequenceMatcher(None, stoks, [norm(w[2]) for w in words], autojunk=False)
s2a = {}
for a, b, n in sm.get_matching_blocks():
    for k in range(n): s2a[a + k] = b + k
starts, ends = [], []
for i in range(len(L)):
    m = [s2a[j] for j, o in enumerate(owner) if o == i and j in s2a]
    starts.append(words[min(m)][0] if m else None); ends.append(words[max(m)][1] if m else None)
RZ = json.load(open(f'{P}/ses/B01-P2/replik-zamanlari.json'))
starts = [r[1] + 0.06 for r in RZ]; ends = [r[2] - 0.06 for r in RZ]

def word_time(i, prefix):
    return next(w[0] for w in words if starts[i] - 0.05 <= w[0] <= ends[i] and norm(w[2]).startswith(prefix))

# ---- çekim planı: replik -> kare
SH = {'NESRİN':'p02-nesrin','EMRE':'p03-emre','ALİ RIZA':'p04-ali-sofra','DEFNE':'p05-defne-foto-kirp','ADA':'p07-ada'}
PLAN = {0:'n01-bina-dis', 1:'n03-kapi-giris', 2:'n04-emre-defne', 5:'p06-aile-foto', 6:'n06-ada-yakin',
        8:'n07-nesrin-servis', 9:'n08-defne-alayci', 11:'n08-defne-alayci', 12:'n07-nesrin-servis',
        13:'p07-ada', 14:'p02-nesrin', 16:'p07-ada', 18:'p08-ali-kadeh', 19:'p09-nesrin-kirgin', 21:'p09-nesrin-kirgin',
        22:'n11-aile-sok', 25:'p10-ali-eller-kirp', 26:'n06-ada-yakin', 27:'n13-ali-saat', 28:'p11-emre-saat',
        29:'n08-defne-alayci', 30:'n08-defne-alayci', 33:'p12-gecmis-sofra', 34:'p07-ada', 35:'n13-ali-saat'}
SPLIT = {0: [('mumlar', 'p01-sofra-genel')]}
zi = 0
segs = []
for i, (s, t) in enumerate(L):
    st = 0.0 if i == 0 else starts[i] - 0.15
    en = (starts[i + 1] - 0.15) if i + 1 < len(L) else DUR
    if i in PLAN: im = PLAN[i]
    else: im = SH[s]
    cur = st
    for pref, im2 in SPLIT.get(i, []):
        c = word_time(i, pref) - 0.2
        segs.append((cur, c, im)); cur, im = c, im2
    segs.append((cur, en, im))
segs[-1] = (segs[-1][0], DUR + 0.4, segs[-1][2])
segs.append((DUR + 0.4, DUR + 3.2, 'n01-bina-dis'))   # kapanış: dışarıdan ev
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
    """kısa klibi çapraz geçişle döngüye al"""
    f = int(xf * SR); out = clip.copy()
    while len(out) < length:
        r = np.linspace(0, 1, f)
        out = np.concatenate([out[:-f], out[-f:] * (1 - r) + clip[:f] * r, clip[f:]])
    return out[:length]
def put(name, t0, t1=None, gain=-20, fade=0.6, loop=False):
    c = load(f'{SFX}/{name}.mp3')
    i0 = int(max(0, t0) * SR)
    if loop:
        c = tile(c, int((t1 - t0) * SR))
    c = c[:N - i0].copy() * db(gain)
    f = min(int(fade * SR), len(c) // 2)
    if f: c[:f] *= np.linspace(0, 1, f); c[-f:] *= np.linspace(1, 0, f)
    bed[i0:i0 + len(c)] += c

def shot_t(im):
    return [(a, b) for a, b, x in shots if x == im]
put('ofis-saat', 0, TOTAL, gain=-33, fade=1.5, loop=True)          # evdeki duvar saati
put('kapi-adim', shot_t('n03-kapi-giris')[0][0] - 0.3, gain=-20, fade=0.1)   # Ali eve giriyor
a, b = shot_t('p12-gecmis-sofra')[0]; put('bos-ev-ruzgar', a - 0.3, b + 0.3, gain=-27, fade=0.8, loop=True)
mix = bed.copy(); mix[:len(voice)] += voice
mix = mix[:int(TOTAL * SR)]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-',
                '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), '-ac', '2', '-c:a', 'pcm_s16le', f'{SP}/mix.wav'],
               input=mix.astype(np.float32).tobytes(), check=True)

# ---- altyazı
def ts(x):
    return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 0", "",
       "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       "Style: Sub,DejaVu Sans,54,&H00FFFFFF,&H00FFFFFF,&H00101010,&H96000000,1,0,0,0,100,100,0,0,1,4,1,2,80,80,330,1",
       "Style: Nar,DejaVu Serif,52,&H00B8E6F5,&H00FFFFFF,&H00101010,&H96000000,0,1,0,0,100,100,0,0,1,4,1,2,80,80,330,1",
       "Style: Lbl,DejaVu Sans,34,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,3,0,0,9,0,30,40,1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
gi = 0
for i, (s, t) in enumerate(L):
    ws = t.split(); idxs = list(range(gi, gi + len(ws))); gi += len(ws)
    chunks, cur = [], []
    for k, w in enumerate(ws):
        cur.append(k); txt = ' '.join(ws[j] for j in cur)
        if re.search(r'[.?!…]$', w) and len(txt) > 25 or len(txt) > 55: chunks.append(cur); cur = []
    if cur:
        if chunks and len(' '.join(ws[j] for j in cur)) < 18: chunks[-1] += cur
        else: chunks.append(cur)
    line_end = min(ends[i] + 0.4, (starts[i + 1] - 0.05) if i + 1 < len(L) else TOTAL)
    for c, ch in enumerate(chunks):
        a = [s2a[idxs[j]] for j in ch if idxs[j] in s2a]
        st = starts[i] - 0.05 if c == 0 else ((words[min(a)][0] - 0.05) if a else starts[i])
        if c + 1 < len(chunks):
            nxt = [s2a[idxs[j]] for j in chunks[c + 1] if idxs[j] in s2a]
            en = words[min(nxt)][0] - 0.05 if nxt else line_end
        else: en = line_end
        st = max(0.0, st); txt = ' '.join(ws[j] for j in ch)
        if s == 'ANLATICI': ass.append(f"Dialogue: 0,{ts(st)},{ts(en)},Nar,,0,0,0,,{txt}")
        else: ass.append(f"Dialogue: 0,{ts(st)},{ts(en)},Sub,,0,0,0,,{{\\c&H7FC8F0&}}{s}:{{\\c&HFFFFFF&}} {txt}")
ass.append(f"Dialogue: 1,{ts(0)},{ts(4)},Nar,,0,0,0,,{{\\an8\\fs70\\pos(540,180)\\fad(400,600)}}SON YAPRAK")
open(f'{OUTD}/altyazi.ass', 'w').write('\n'.join(ass) + '\n')

# ---- görüntü: her çekim yavaş zoom / kaydırma, 0.3 s geçişler
FPS = 30; XF = 0.3
parts = []
for k, (a, b, im) in enumerate(shots):
    d = b - a + (XF if k + 1 < len(shots) else 0)
    n = int(round(d * FPS))
    mode = k % 3
    if mode == 0: z, x, y = f"'1+0.08*on/{n}'", "'iw/2-(iw/zoom/2)'", "'ih/2-(ih/zoom/2)'"
    elif mode == 1: z, x, y = f"'1.08-0.08*on/{n}'", "'iw/2-(iw/zoom/2)'", "'ih/2-(ih/zoom/2)'"
    else: z, x, y = "'1.06'", f"'(iw-iw/zoom)*on/{n}'", "'ih/2-(ih/zoom/2)'"
    out = f'{SP}/seg{k:02d}.mp4'
    vf = (f"scale=1080:1935,crop=1080:1920,scale=2160:3840,"
          f"zoompan=z={z}:x={x}:y={y}:d={n}:s=1080x1920:fps={FPS},format=yuv420p")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', f'{K}/{im}.png', '-vf', vf,
                    '-frames:v', str(n), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', out], check=True)
    parts.append((out, d))
# xfade zinciri
inputs, flt, off, last = [], [], 0.0, '0:v'
for k, (p, d) in enumerate(parts):
    inputs += ['-i', p]
for k in range(1, len(parts)):
    off += parts[k - 1][1] - XF
    lab = f'v{k}'
    flt.append(f"[{last}][{k}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}[{lab}]")
    last = lab
flt.append(f"[{last}]subtitles={OUTD}/altyazi.ass,fade=t=out:st={TOTAL - 1.2:.2f}:d=1.2[vout]")
na = len(parts)
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-i', f'{SP}/mix.wav',
                '-filter_complex', ';'.join(flt), '-map', '[vout]', '-map', f'{na}:a',
                '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                '-movflags', '+faststart', f'{OUTD}/B01-parca2-yayin.mp4'], check=True)
for p, _ in parts: os.remove(p)
print('ok', round(TOTAL, 2))
