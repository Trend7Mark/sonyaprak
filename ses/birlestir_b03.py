import re, subprocess, json, numpy as np
SR=44100
import sys
P=sys.argv[1]
T={k:tuple(v) for k,v in json.load(open('tablo.json')).items()}
_X={
'ANLATICI':('anlatici',[(0.16,3.8),(4.594,8.267),(9.013,12.44),(13.187,20.84),(21.573,25.76),(26.08,34.08)]),
'NESRİN':('nesrin',[(0.08,4.64),(4.96,8.32),(8.712,15.68),(16.08,21.12),(21.336,23.68)]),
'ALİ RIZA':('ali',[(0.08,2.84),(3.52,5.133),(5.68,8.4),(8.8,9.36),(9.68,10.48),(10.8,11.72),(12.0,15.44),(15.76,22.4),(22.72,24.36),(24.72,26.08)]),
'DEFNE':('defne',[(0.08,3.44),(4.08,9.44),(9.68,15.12),(15.36,18.36),(18.64,19.6)]),
'EMRE':('emre',[(0.24,2.24),(3.52,11.48),(12.24,14.56),(15.16,17.36),(17.907,19.04)]),
'KENAN':('kenan',[(0.08,4.107),(4.72,7.227),(7.8,12.267),(12.92,20.16),(20.616,23.6),(23.92,26.853),(27.2,34.8)])}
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
import os
DZ=json.load(open('duzelt.json')) if os.path.exists('duzelt.json') else {}
clips={}
for spk,(f,L) in T.items():
    s=load(f+'.mp3'); d=len(s)/SR; s=s*(0.12/rms(s)); s=np.clip(s,-1,1); out=[]
    for i,(a,b) in enumerate(L):
        A=quiet(s,L[i-1][1]-0.05,a+0.03) if i else 0.0
        Bq=quiet(s,b-0.03,L[i+1][0]+0.05) if i+1<len(L) else d
        A,Bq=tight(s,A,Bq); out.append(s[int(A*SR):int(Bq*SR)])
    if spk=='ALİ RIZA' and P=='2':
        def tel(x):
            r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','highpass=f=320,highpass=f=320,lowpass=f=3400,lowpass=f=3400,equalizer=f=1500:t=q:w=1:g=4,acompressor=threshold=0.1:ratio=3,volume=2.1','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout
            return np.frombuffer(r,np.float32).copy()
        out=[tel(x) for x in out]
    clips[spk]=out
lines=[]
for l in open('/home/user/SonYaprak/ses/B03-parca'+P+'.txt'):
    if l.startswith('[') and not l.startswith('[ORTAK'):
        lines.append((l[1:l.index(']')],re.sub(r'\[[^\]]+\]\s*','',l).strip()))
k={s:0 for s in T}; out=[]; t=0; tim=[]
for i,(s,txt) in enumerate(lines):
    c=clips[s][k[s]].copy(); k[s]+=1
    for fx in DZ.get(str(i),[]):
        if fx[0]=='gain': c=c*10**(fx[1]/20)
        elif fx[0]=='seg':
            a0,a1,g=int(fx[1]*SR),int(fx[2]*SR),10**(fx[3]/20); e=np.ones(len(c),np.float32); r=int(0.08*SR)
            e[a0:a1]=g; e[a1:a1+r]=np.linspace(g,1,len(e[a1:a1+r])); c=c*e
        elif fx[0]=='pause':
            p=int(fx[1]*SR); c=np.concatenate([c[:p],np.zeros(int(fx[2]*SR),np.float32),c[p:]])
    if out:
        g=0.6 if 'ANLATICI' in (s,lines[i-1][0]) else 0.35
        out.append(np.zeros(int(g*SR),np.float32)); t+=g
    f=min(int(0.01*SR),len(c)//2); c[:f]*=np.linspace(0,1,f); c[-f:]*=np.linspace(1,0,f)
    out.append(c); tim.append([s,round(t,3),round(t+len(c)/SR,3),txt]); t+=len(c)/SR
    print(f'{i:2d} {s:9s} {len(c)/SR:5.2f}s {txt[:50]}')
assert all(k[s]==len(clips[s]) for s in T)
sig=np.concatenate(out)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar',str(SR),'-b:a','192k','B03-parca'+P+'-ses.mp3'],input=sig.astype(np.float32).tobytes(),check=True)
json.dump(tim,open('replik-zamanlari.json','w'),ensure_ascii=False,indent=0)
print('toplam',round(len(sig)/SR,2))
