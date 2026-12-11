import re, subprocess, json, numpy as np
SR=44100
T={ # ElevenLabs kelime zamanları: her replik (ilk kelime başı, son kelime sonu)
'ANLATICI':('anlatici',[(0.16,3.72),(4.533,7.787),(8.674,11.88),(12.56,16.507),(17.2,27.52)]),
'ALİ RIZA':('ali',[(0.08,2.08),(2.72,5.627),(6.307,12.4),(13.024,14.6),(14.88,18.68),(18.96,22.28),(22.56,25.56),(25.84,28.0)]),
'NESRİN':('nesrin',[(0.08,4.2),(4.624,8.52),(8.8,11.84),(12.064,16.24),(16.474,19.24),(19.653,24.16),(24.4,25.12)]),
'EMRE':('emre',[(0.08,3.36),(3.92,4.4),(5.2,8.4),(8.8,10.64),(11.36,14.24),(14.96,18.32)]),
'DEFNE':('defne',[(0.08,4.2),(4.869,8.827),(9.497,12.04),(12.549,15.4),(16.067,20.56)]),
'ADA':('ada',[(0.16,2.92),(3.68,5.2),(5.6,7.16),(7.52,11.2),(11.512,14.32)])}
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).copy()
def quiet(s,a,b,win=0.03):
    a=max(0,a); b=min(len(s)/SR,b)
    if b-a<win*2: return (a+b)/2
    n=int(win*SR); i0=int(a*SR); e=np.convolve(s[i0:int(b*SR)]**2,np.ones(n),'valid')
    return (i0+int(np.argmin(e))+n//2)/SR
def tight(s,a,b,pad=0.06,thr=0.006):
    i0,i1=int(a*SR),min(len(s),int(b*SR)); idx=np.where(np.abs(s[i0:i1])>thr)[0]
    if not len(idx): return a,b
    return max(0,(i0+idx[0])/SR-pad),min(len(s)/SR,(i0+idx[-1])/SR+pad)
def rms(x): x=x[np.abs(x)>0.01]; return float(np.sqrt(np.mean(x**2))) if len(x) else 1
clips={}
for spk,(f,L) in T.items():
    s=load(f+'.mp3'); d=len(s)/SR; s=s*(0.12/rms(s)); s=np.clip(s,-1,1); out=[]
    for i,(a,b) in enumerate(L):
        A=quiet(s,L[i-1][1]-0.05,a+0.03) if i else 0.0
        Bq=quiet(s,b-0.03,L[i+1][0]+0.05) if i+1<len(L) else d
        A,Bq=tight(s,A,Bq); out.append(s[int(A*SR):int(Bq*SR)])
    clips[spk]=out
lines=[]
for l in open('/home/user/SonYaprak/ses/B01-parca2.txt'):
    if l.startswith('[') and not l.startswith('[ORTAK'):
        lines.append((l[1:l.index(']')],re.sub(r'\[[^\]]+\]\s*','',l).strip()))
k={s:0 for s in T}; out=[]; t=0; tim=[]
for i,(s,txt) in enumerate(lines):
    c=clips[s][k[s]].copy(); k[s]+=1
    if out:
        g=0.6 if 'ANLATICI' in (s,lines[i-1][0]) else 0.35
        out.append(np.zeros(int(g*SR),np.float32)); t+=g
    f=min(int(0.01*SR),len(c)//2); c[:f]*=np.linspace(0,1,f); c[-f:]*=np.linspace(1,0,f)
    out.append(c); tim.append([s,round(t,3),round(t+len(c)/SR,3),txt]); t+=len(c)/SR
    print(f'{i:2d} {s:9s} {len(c)/SR:5.2f}s {txt[:50]}')
assert all(k[s]==len(clips[s]) for s in T)
sig=np.concatenate(out)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar',str(SR),'-b:a','192k','B01-parca2-ses.mp3'],input=sig.astype(np.float32).tobytes(),check=True)
json.dump(tim,open('replik-zamanlari.json','w'),ensure_ascii=False,indent=0)
print('toplam',round(len(sig)/SR,2))
