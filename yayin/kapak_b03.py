"""B03 Instagram kapakları (B01/B02 ile aynı düzen). Kullanım: python3 yayin/kapak_b03.py (SonYaprak klasöründen)"""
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
K = [('1', 'kareler/B03-P1/B3-07.jpg', 'Kart reddedildi.', "Emre'nin saati yine titriyor."),
     ('2', 'kareler/B03-P2/B3-17.jpg', 'Teftiş kapıda.', 'Emre aynada kendine bakamıyor.'),
     ('3', 'kareler/B03-P3/B3-30.jpg', 'Gece yarısı bir mesaj geldi.', 'Defne hiç tereddüt etmedi.')]
row = []
for n, src, l1, l2 in K:
    im = big(src); im = grad(im, 0, 700, 235, 0); im = grad(im, 1180, 1920, 0, 245)
    d = ImageDraw.Draw(im)
    ctext(d, 300, 'SON YAPRAK', font(118, b=True), cream)
    ctext(d, 440, f'Bölüm 3  ·  Parça {n}', font(46, i=True), gold)
    ctext(d, 1370, l1, font(56, i=True), cream); ctext(d, 1450, l2, font(56, i=True), cream)
    im.save(f'{O}B03-P{n}-kapak.png')
    g = im.crop((0, 240, 1080, 1680)).resize((450, 600)); f = im.resize((338, 600))
    pv = Image.new('RGB', (338 + 450 + 30, 620), 'white'); pv.paste(f, (10, 10)); pv.paste(g, (358, 10))
    pv.save(f'{O}B03-P{n}-kapak-onizleme.png'); row.append(pv)
S = Image.new('RGB', (sum(p.width for p in row), 620), 'white'); x = 0
for p in row: S.paste(p, (x, 0)); x += p.width
S.save('/tmp/claude-0/s/701792002554/scratchpad/b03-kapaklar.jpg', quality=85)
