"""5. bölüm karelerinde küçük düzeltmeler: python3 duzelt_b05.py <ham klasör>. Hamlar değişmez, sonuç B05-P1..3/B5-NN.png"""
import cv2,sys,glob,os,numpy as np
H=sys.argv[1]; D=os.path.dirname(os.path.abspath(__file__))
F={int(p[-6:-4]):p for p in glob.glob(H+'/*/B5-*.jpg')}; assert len(F)==34
def oval(im,c,r,a=0,k=0):
    m=np.zeros(im.shape[:2],np.uint8); cv2.ellipse(m,c,r,a,0,360,255,-1); return cv2.GaussianBlur(m,(k,k),0) if k else m
def karis(a,b,m): m=m[...,None]/255.; return (a*(1-m)+b*m).astype(np.uint8)
def kirp(im,x,y,w): h=round(w*16/9); return cv2.resize(im[y:y+h,x:x+w],(756,1344),interpolation=cv2.INTER_LANCZOS4)
for i,p in sorted(F.items()):
    im=cv2.imread(p)
    if i==1: im=kirp(im,43,0,670)                      # etek görünmesin (diğer karelerde pantolon)
    if i==21: im=kirp(im,163,0,557)                    # aynı
    if i==19: im=im[:,::-1].copy()                     # saç lastiği sağ bilekte olsun
    if i==9:                                           # yüzük yanlış eldeydi
        m=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(m,[np.array([(283,876),(299,874),(302,888),(303,908),(294,914),(284,910),(286,893)])],255)
        im=cv2.inpaint(im,m,2,cv2.INPAINT_NS)
    if i==6:                                           # boş evde lamba yanıyordu
        b=im.copy(); x0,x1,y0,y1=367,391,706,752; b[y0:y1,x0:x1]=im[660:706,x0:x1]
        im=karis(im,b,cv2.GaussianBlur(cv2.rectangle(np.zeros(im.shape[:2],np.uint8),(x0+2,y0+3),(x1-2,y1-3),255,-1),(7,7),0))
    if i==26:                                          # geçmiş sahnesi: sepya
        g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(float)/255; g=g*1.04
        im=np.stack([g*255*.66,g*255*.86+2,g*255*1.03+7],-1).clip(0,255).astype(np.uint8)
    if i==23:                                          # kesilen kızın yüzü seçilmesin
        b=cv2.GaussianBlur(im,(0,0),2.6); b=cv2.addWeighted(b,.72,np.full_like(b,(140,172,198)),.28,0)
        im=karis(im,b,oval(im,(307,668),(21,30),0,9))
    if i==25:                                          # gölgede gözlük
        m=oval(im,(349,522),(17,13)); cv2.rectangle(m,(318,508),(336,524),255,-1); b=im.copy(); b[500:545,310:370]=np.clip(im[455:500,285:345].astype(int),0,75).astype(np.uint8)
        s=im.copy(); s[m>0]=0; keep=np.zeros_like(m); cv2.fillPoly(keep,[np.array([(316,500),(350,500),(357,512),(359,524),(362,536),(330,540)])],255)
        im=karis(im,b,cv2.GaussianBlur(cv2.bitwise_and(m,keep),(5,5),0)); 
        dis=cv2.bitwise_and(m,cv2.bitwise_not(cv2.dilate(keep,np.ones((3,3)))))
        im=cv2.inpaint(im,dis,3,cv2.INPAINT_TELEA)
    if i==32:                                          # saat zincire bağlansın
        P=[(343,936),(349,958),(357,975),(367,986)]; 
        for (x,y),(u,v) in zip(P,P[1:]):
            n=max(2,int(np.hypot(u-x,v-y)/5))
            for k in range(n): q=(int(x+(u-x)*k/n),int(y+(v-y)*k/n)); cv2.ellipse(im,q,(3,2),65,0,360,(20,35,45),2,cv2.LINE_AA); cv2.ellipse(im,q,(3,2),65,0,360,(70,175,215),1,cv2.LINE_AA)
    if i==32:                                          # Ada'nın eteği → pantolon (pileler silinir, bacak çizgisi)
        m=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(m,[np.array([(555,737),(596,735),(601,788),(606,791),(608,818),(554,818)])],255); m=cv2.GaussianBlur(m,(3,3),0)
        c=np.median(im[745:812,560:594].reshape(-1,3),0); b=np.clip(c+(im.astype(float)-cv2.medianBlur(im,5))*.5,0,255); im=karis(im,b,m)
        cv2.polylines(im,[np.array([(573,752),(575,780),(577,819)])],False,(34,34,32),2,cv2.LINE_AA)
    if i==4:                                           # ayakkabı beyaz spor ayakkabı
        m=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(m,[np.array([(57,1104),(68,1090),(88,1078),(98,1056),(112,1042),(128,1044),(141,1052),(121,1076),(124,1096),(112,1108),(84,1112),(62,1112)])],255); m=cv2.GaussianBlur(m,(5,5),0)
        g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(float); g=np.interp(cv2.GaussianBlur(g,(0,0),.8),[0,22,45,80,255],[12,60,165,205,225]); b=np.stack([g*.88,g*.95,g],-1)
        im=karis(im,b,m)
    n=1 if i<=12 else 2 if i<=22 else 3
    cv2.imwrite(f'{D}/B05-P{n}/B5-{i:02d}.png',im)
