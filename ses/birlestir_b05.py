"""B05 kurgu: ElevenLabs kelime zamanlarıyla replikleri keser, sırayla birleştirir. python3 birlestir_b04.py"""
import re,json,subprocess,numpy as np
SR=44100; F={'ANLATICI':'anlatici','ADA':'ada','ZEYNEP':'zeynep','LARA':'lara','NESRİN':'nesrin','ALİ RIZA':'ali','ALİ RIZA BEY':'dede'}
norm=lambda w:re.sub(r"[^\wçğıöşü]",'',w.replace('İ','i').replace('I','ı').lower())
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
def rms(x): x=x[np.abs(x)>0.01]; return float(np.sqrt(np.mean(x**2))) if len(x) else 1
def quiet(s,a,b,win=0.03):
    a=max(0,a); b=min(len(s)/SR,b)
    if b-a<win*2: return (a+b)/2
    n=int(win*SR); i0=int(a*SR); e=np.convolve(s[i0:int(b*SR)]**2,np.ones(n),'valid'); return (i0+int(np.argmin(e))+n//2)/SR
def artik(c,win=0.01,thr=0.006,ada=0.09,bos=0.15):
    # uçtaki kısa ses adası (komşu replikten sızan harf) atılır
    n=int(win*SR); e=np.array([np.abs(c[i:i+n]).max()>thr for i in range(0,len(c),n)]); k=len(e)
    while k and not e[k-1]: k-=1
    j=k
    while j and e[j-1]: j-=1
    q=j
    while q and not e[q-1]: q-=1
    if q and (k-j)*win<=ada and (j-q)*win>=bos: print('  artık atıldı',round((k-j)*win,2),'sn'); return c[:(q+6)*n]
    return c
def tight(s,a,b,pad=0.06,thr=0.006):
    i0=int(a*SR); idx=np.where(np.abs(s[i0:int(b*SR)])>thr)[0]
    return (max(a,(i0+idx[0])/SR-pad),min(b,(i0+idx[-1])/SR+pad)) if len(idx) else (a,b)
KES='Kadıköy dairesi. Mutfak kapısı kapalı. '      # kayıtta var, kurguda atılır (fısıltı gibi okunmuş)
degis=lambda t,geri=False:(KES+t if t.startswith('Ali Rıza pencereden') else t) if geri else t.removeprefix(KES)
YENI={'Sesini alçalt':'B05-P1/ali-fisilti.mp3','Hoş geldin abla':'B05-P2/ada-hosgeldin.mp3'}   # yeniden kaydedilen replikler
P={1:[],2:[],3:[]}; part=0
for l in open('../B05-ABONE-ETIKETLI.txt'):
    if l.startswith('PARÇA'): part+=1
    m=re.match(r'\[([A-ZİĞÜŞÖÇ ]+)\] (.*)',l)
    if part and m: P[part].append((m[1],degis(re.sub(r'\s*\[[^\]]+\]\s*',' ',m[2]).strip(),True)))
cache={}
# Neon'un dinleme raporuna göre seviye düzeltmeleri (dB)
DB={'Sesini alçalt':1.5,'Hayırlısı, Nesrin':1.5,'Dedemin babası o evi':-1.5,'Sat diyorlar':-1,'Nereden çıktı şimdi':-1.5,'Hayır kızım. Görmedim':1.5,'Babam onu biliyor':3}
for n,L in P.items():
    d=f'B05-P{n}'; tab={}
    for spk in dict.fromkeys(s for s,_ in L):
        mine=[t for s,t in L if s==spk and (s,t) not in cache]
        if spk=='ALİ RIZA BEY': mine=[mine[0],mine[2],mine[1]]      # kayıt sırası: deneme (1,3), sonra 2
        s=load(f'{d}/{F[spk]}.mp3'); s=np.clip(s*(0.12/rms(s)),-1,1)
        W=[w for w in json.load(open(f'{d}/{F[spk]}-words.json')) if not w['text'].startswith('[') and norm(w['text'])]
        j=0; T=[]
        for t in mine:
            toks=[norm(x) for x in t.split() if norm(x)]; got=[norm(w['text']) for w in W[j:j+len(toks)]]
            assert got==toks,(n,spk,toks,got)
            T.append((W[j]['start'],W[j+len(toks)-1]['end'])); j+=len(toks)
        assert j==len(W),(n,spk,j,len(W)); tab[spk]=T
        for i,(a,b) in enumerate(T):
            A=quiet(s,T[i-1][1]-0.05,a+0.03) if i else 0.0
            B=quiet(s,b-0.03,T[i+1][0]+0.05) if i+1<len(T) else len(s)/SR
            if mine[i].startswith(KES): A=quiet(s,W[sum(len(t.split()) for t in mine[:i])+4]['end']-0.03,W[sum(len(t.split()) for t in mine[:i])+5]['start']+0.03)
            A,B=tight(s,A,B); c=artik(s[int(A*SR):int(B*SR)])
            g=np.clip(20*np.log10(0.12/rms(c))*0.8,-3,10)      # çok kısık fısıltılar duyulsun (fark kısmen korunur)
            cache[(spk,mine[i])]=np.clip(c*10**(g/20),-1,1)
    for k,v in cache.items():
        y=next((f for q,f in YENI.items() if k[1].startswith(q)),None)
        if y and y.startswith(d):
            z=load(y); a,e=tight(z,0,len(z)/SR); z=z[int(a*SR):int(e*SR)]; cache[k]=np.clip(z*(rms(v)/rms(z)),-1,1)
    json.dump(tab,open(d+'/tablo.json','w'),ensure_ascii=False)
    out=[];tim=[];t=0
    for i,(s,x) in enumerate(L):
        c=cache[(s,x)].copy()
        db=next((v for k,v in DB.items() if x.startswith(k)),0); c=np.clip(c*10**(db/20),-1,1)
        if out:
            g=0.6 if 'ANLATICI' in (s,L[i-1][0]) else 0.35
            if x.startswith(('Yüz yıl önce','Bugün. Ada')) or (s,x[:14])==('NESRİN','Defne aradı. B'): g=1.0
            if x.startswith('Makas ellerine'): g=0.7
            out.append(np.zeros(int(g*SR),np.float32)); t+=g
        f=min(int(0.01*SR),len(c)//2); c[:f]*=np.linspace(0,1,f); c[-f:]*=np.linspace(1,0,f)
        out.append(c); tim.append([s,round(t,3),round(t+len(c)/SR,3),degis(x)]); t+=len(c)/SR
        r=len(x)/(len(c)/SR)
        if r<8 or r>20: print('  hız?',n,i+1,s,round(r,1),x[:40])
    sig=np.concatenate(out)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar',str(SR),'-b:a','192k',f'{d}/B05-parca{n}-ses.mp3'],input=sig.astype(np.float32).tobytes(),check=True)
    json.dump(tim,open(d+'/replik-zamanlari.json','w'),ensure_ascii=False,indent=0); print(d,len(L),'replik',round(t,1),'sn')
