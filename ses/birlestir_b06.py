"""B06 kurgu: ElevenLabs kelime zamanlarıyla replikleri keser, sırayla birleştirir. python3 birlestir_b06.py"""
import os,re,json,subprocess,numpy as np
SR=44100; F={'ANLATICI':'anlatici','ADA':'ada','ZEYNEP':'zeynep','LARA':'lara','NESRİN':'nesrin','ALİ RIZA':'ali','EMRE':'emre','DEFNE':'defne','NİL':'nil'}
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
P={1:[],2:[],3:[]}; part=0
for l in open('../B06-ABONE-ETIKETLI.txt'):
    if l.startswith('PARÇA'): part+=1
    m=re.match(r'\[([A-ZİĞÜŞÖÇ ]+)\] (.*)',l)
    if part and m: P[part].append((m[1],re.sub(r'\s*\[[^\]]+\]\s*',' ',m[2]).strip()))
cache={}
DB={'Yemekten önce':1.5,'Herkes ayağını':1.5,'Sus, Zeynep':1.5,'Parayı bölüş':1.5,'Kendi ayaklarımın':-1.5,'Hepiniz kendi':1,'Evde herkes':2,'Ev giderse':-1,'Dörde üç':-2,'Üçe üç':2,'Tamam, gitmiyorum':-1.5,'O bölümde':-1.5,'Sakın evde':-2,'Pazartesi, okul':1}   # Neon'un dinleme raporuna göre seviye düzeltmeleri (dB)
def bol(s,mine):
    # anlatıcı: kelime zamanı yok; sessizlik uzunluğu + beklenen süreyle en iyi sınırlar (DP)
    n=int(.02*SR); e=np.array([np.abs(s[i:i+n]).max()<0.006 for i in range(0,len(s),n)]); g=[];i=0
    while i<len(e):
        j=i
        while j<len(e) and e[j]: j+=1
        if (j-i)*.02>=.2 and i and j<len(e): g.append((i*.02,j*.02))
        i=max(j,i+1)
    N=len(s)/SR; sil=sum(b-a for a,b in g); hz=(N-sil)/sum(map(len,mine)); K=[(0,0)]+g+[(N,N)]
    ses=lambda p,q:K[q][0]-K[p][1]-sum(b-a for a,b in K[p+1:q])
    best={(0,0):(0,None)}
    for k in range(1,len(mine)+1):
        for q in range(k,len(K)):
            if k==len(mine) and q!=len(K)-1: continue
            o=[(best[(k-1,p)][0]+abs(ses(p,q)-hz*len(mine[k-1]))/(hz*len(mine[k-1]))**.5-(0.5*min(K[q][1]-K[q][0],1.2)),p) for p in range(k-1,q) if (k-1,p) in best]
            if o: best[(k,q)]=min(o)
    q=len(K)-1; T=[]
    for k in range(len(mine),0,-1): p=best[(k,q)][1]; T.append((K[p][1],K[q][0])); q=p
    return T[::-1]
TUM=[x for L in P.values() for x in L]; tab={}
for spk in dict.fromkeys(s for s,_ in TUM):
    mine=[t for s,t in TUM if s==spk]; s=load(f'B06/{F[spk]}.mp3'); s=np.clip(s*(0.12/rms(s)),-1,1)
    if spk=='ANLATICI':
        T=bol(s,mine)
        for t,(a,b) in zip(mine,T): print('  anl',round(a,2),round(b,2),'kr/sn',round(len(t)/(b-a),1),t[:45])
    else:
        W=[w for w in json.load(open(f'B06/{F[spk]}-words.json')) if not w['text'].startswith('[') and norm(w['text'])]; j=0; T=[]
        for t in mine:
            toks=[norm(x) for x in t.split() if norm(x)]; got=[norm(w['text']) for w in W[j:j+len(toks)]]
            assert got==toks,(spk,toks,got); T.append((W[j]['start'],W[j+len(toks)-1]['end'])); j+=len(toks)
        assert j==len(W),(spk,j,len(W))
    tab[spk]=T
    for i,(a,b) in enumerate(T):
        A=quiet(s,T[i-1][1]-0.05,a+0.03) if i else 0.0
        B=quiet(s,b-0.03,T[i+1][0]+0.05) if i+1<len(T) else len(s)/SR
        A,B=tight(s,A,B); c=artik(s[int(A*SR):int(B*SR)])
        c=np.clip(c*10**(np.clip(20*np.log10(0.12/rms(c))*0.8,-3,10)/20),-1,1); cache[(spk,mine[i])]=c
def es(bas,oran,ek):
    k=next(k for k in cache if k[1].startswith(bas)); c=cache[k]; n=int(.02*SR); m=int(oran*len(c)); w=int(.9*SR)
    q=[np.abs(c[i:i+n]).max() for i in range(m-w,m+w,n)]; r=[];i=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]<.006: j+=1
        r.append((j-i,i)); i=max(j,i+1)
    L_,i=max(r); o=m-w+(i+L_//2)*n; print('  es',bas,round(o/SR,2),'boşluk',round(L_*.02,2)); cache[k]=np.concatenate([c[:o],np.zeros(int(ek*SR),np.float32),c[o:]])
# yeniden kaydedilen replikler (31 Ara)
def yeni(f,a,b,ref):
    z=load(f); A,B=tight(z,a,b or len(z)/SR); z=z[int(A*SR):int(B*SR)]; return np.clip(z*(rms(ref)/rms(z)),-1,1)
def an(bas): return next(k for k in cache if k[1].startswith(bas))
Y='B06/anlatici-yeni.mp3'
k=an('Pazartesi, okul'); cache[k]=yeni(Y,0,7.6,cache[k])
k=an('Masa altında'); cache[k]=yeni(Y,9.5,None,cache[k])
k=an('Sus, Zeynep'); cache[k]=yeni('B06/ali-sus.mp3',0,None,cache[k])
es('Nil donup',len('Nil donup kalıyor.')/110,.8)
k=an('Nil donup'); c=cache[k]; cut=int(2.0*SR); cache[k]=np.concatenate([yeni(Y,7.6,9.5,c),np.zeros(int(1.3*SR),np.float32),c[cut:][np.argmax(np.abs(c[cut:])>.006):]])
es('Camın dışından',.73,.5)
json.dump(tab,open('B06/tablo.json','w'),ensure_ascii=False)
for n,L in P.items():
    d=f'B06-P{n}'; os.makedirs(d,exist_ok=True)
    out=[];tim=[];t=0
    for i,(s,x) in enumerate(L):
        c=cache[(s,x)].copy()
        db=next((v for k,v in DB.items() if x.startswith(k)),0); c=np.clip(c*10**(db/20),-1,1)
        if out:
            g=0.6 if 'ANLATICI' in (s,L[i-1][0]) else 0.35
            if x.startswith('Hep dürüst') or L[i-1][1].startswith('Hep dürüst'): g=0.8
            o=L[i-1][1]
            if x.startswith(('Sus, Zeynep','Parayı bölüş','Kendi ayakl','Ev giderse')): g=0.6
            if o.startswith('Sus, Zeynep'): g=0.95
            if o=='Abla...': g=0.75
            out.append(np.zeros(int(g*SR),np.float32)); t+=g
        f=min(int(0.01*SR),len(c)//2); c[:f]*=np.linspace(0,1,f); c[-f:]*=np.linspace(1,0,f)
        out.append(c); tim.append([s,round(t,3),round(t+len(c)/SR,3),x]); t+=len(c)/SR
        r=len(x)/(len(c)/SR)
        if r<8 or r>20: print('  hız?',n,i+1,s,round(r,1),x[:40])
    sig=np.concatenate(out)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar',str(SR),'-b:a','192k',f'{d}/B06-parca{n}-ses.mp3'],input=sig.astype(np.float32).tobytes(),check=True)
    json.dump(tim,open(d+'/replik-zamanlari.json','w'),ensure_ascii=False,indent=0); print(d,len(L),'replik',round(t,1),'sn')
