# Whisper kelime zamanlarından tablo.json üretir: python3 ../tablo_yap.py N
import re,json,sys,subprocess,numpy as np
from faster_whisper import WhisperModel
P=sys.argv[1]; F={'ANLATICI':'anlatici','EMRE':'emre','DEFNE':'defne','ALİ RIZA':'ali'}
L={}
for l in open(f'../B03-parca{P}.txt'):
    if l.startswith('['):
        s=l[1:l.index(']')]; L.setdefault(s,[]).append(re.sub(r'\[[^\]]+\]\s*','',l).strip())
m=WhisperModel('small',compute_type='int8'); T={}; W={}
for s,lines in L.items():
    f=F[s]; a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    seg,_=m.transcribe(a,language='tr',word_timestamps=True)
    w=[(x.start,x.end,x.word.strip()) for sg in seg for x in sg.words]; W[s]=w
    n=[len(x.split()) for x in lines]; tot=sum(n); cut=[]; c=0
    for k in n[:-1]:
        c+=k; tgt=round(c*len(w)/tot)
        cand=[j for j in range(max(1,tgt-3),min(len(w),tgt+4)) if not cut or j>cut[-1]]
        j=max(cand,key=lambda j:(w[j][0]-w[j-1][1])-0.02*abs(j-tgt)); cut.append(j)
    b=[0]+cut+[len(w)]
    T[s]=[f,[[round(w[b[i]][0],3),round(w[b[i+1]-1][1],3)] for i in range(len(lines))]]
    for i in range(len(lines)): print(s,i,' '.join(x[2] for x in w[b[i]:b[i+1]]),'|',lines[i][:40])
json.dump(T,open('tablo.json','w'),ensure_ascii=False); json.dump(W,open(f'p{P}words.json','w'),ensure_ascii=False)
