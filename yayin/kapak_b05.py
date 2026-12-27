"""B05 Instagram kapakları (önceki bölümlerle aynı düzen). Kullanım: python3 yayin/kapak_b05.py (SonYaprak klasöründen)"""
from PIL import Image, ImageDraw, ImageFont
O = 'kapaklar/instagram/'
F = '/usr/share/fonts/truetype/freefont/FreeSerif'
def font(s, b=False, i=False): return ImageFont.truetype(F + ('Bold' if b else '') + ('Italic' if i else '') + '.ttf', s)
def big(path, W=1080, H=1920):
    im = Image.open(path).convert('RGB'); r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    return im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
def grad(im, y0, y1, a0, a1):
    ov = Image.new('L', im.size, 0); d = ImageDraw.Draw(ov)
    for y in range(y0, y1): d.line([(0, y), (im.width, y)], fill=int(a0 + (a1 - a0) * (y - y0) / (y1 - y0)))
    return Image.composite(Image.new('RGB', im.size, (28, 20, 14)), im, ov)
def ctext(d, y, t, f, fill, W=1080):
    w = d.textlength(t, font=f); d.text(((W - w) / 2 + 3, y + 3), t, font=f, fill=(0, 0, 0)); d.text(((W - w) / 2, y), t, font=f, fill=fill)
cream, gold = (246, 236, 214), (226, 176, 92)
K = [('1', 'kareler/B05-P3/B5-34.png', '“Birini makasla kesmişler.', 'Sadece elleri kalmış.”'),
     ('2', 'kareler/B05-P2/B5-14.png', '“İşten kendi isteğinle', 'ayrılmadın, baba.”'),
     ('3', 'kareler/B05-P3/B5-32.png', 'Babası yalan söylerken', 'hep saatine bakar.')]
row = []
for n, src, l1, l2 in K:
    im = big(src); k = {'1': 95, '2': 120, '3': 100}[n]     # görüntü aşağı: 'Bölüm 5' satırı yüzün/kartın üstüne binmesin
    a = im.crop((0, 0, 1080, k)).transpose(Image.FLIP_TOP_BOTTOM); b = im.crop((0, 0, 1080, 1920 - k)); im.paste(a, (0, 0)); im.paste(b, (0, k)); im = grad(im, 0, 300, 90, 90); im = grad(im, 300, 820, 90, 0); im = grad(im, 0, 700, 245, 0)
    if n == '3': im = grad(im, 250, 420, 0, 150); im = grad(im, 420, 640, 150, 0)
    if n == '2': im = grad(im, 0, 130, 255, 235); im = grad(im, 130, 300, 235, 0)     # aynalanan tavan görünmesin
    im = grad(im, 1050, 1500, 0, 205)     # üç kapakta da: yoksa 1500'de sert çizgi kalıyor
    im = grad(im, 1500, 1920, 205, 245)
    d = ImageDraw.Draw(im)
    ctext(d, 300, 'SON YAPRAK', font(118, b=True), cream)
    ctext(d, 440, f'Bölüm 5  ·  Parça {n}', font(46, i=True), gold)
    y = {'1': 1480, '2': 1550, '3': 1490}[n]
    ctext(d, y, l1, font(56, i=True), cream); ctext(d, y + 80, l2, font(56, i=True), cream)
    im.save(f'{O}B05-P{n}-kapak.png'); im.save(f'{O}B05-P{n}-kapak.jpg', quality=93)
    g = im.crop((0, 240, 1080, 1680)).resize((450, 600)); f = im.resize((338, 600))
    pv = Image.new('RGB', (338 + 450 + 30, 620), 'white'); pv.paste(f, (10, 10)); pv.paste(g, (358, 10))
    pv.save(f'{O}B05-P{n}-kapak-onizleme.png'); row.append(pv)
S = Image.new('RGB', (sum(p.width for p in row), 620), 'white'); x = 0
for p in row: S.paste(p, (x, 0)); x += p.width
S.save('/tmp/claude-0/s/701792002554/scratchpad/b05-kapaklar.jpg', quality=85)
