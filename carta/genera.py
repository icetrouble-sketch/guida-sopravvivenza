"""Crea carta/sestri.json, carta/ombra.webp e carta/curve.svg dal rilievo reale.
Dato: NASA SRTM 3" (circa 90 m), tassello N44E008.hgt (1201x1201, int16 big-endian), pubblico dominio.
Uso: python3 genera.py /percorso/N44E008.hgt
Le coordinate del file sono metri dall'angolo sud-ovest del riquadro."""
import sys,json,base64,math
import numpy as np
from scipy.ndimage import zoom,gaussian_filter,label
from PIL import Image
import contourpy
LA0,LA1,LO0,LO1=44.395,44.4900,8.7600,8.9200   # riquadro della carta
Z=np.fromfile(sys.argv[1],'>i2').reshape(1201,1201).astype(float)
r0,r1,c0,c1=[round(v) for v in((45-LA1)*1200,(45-LA0)*1200,(LO0-8)*1200,(LO1-8)*1200)]
P=6                                             # celle di margine
S=Z[r0-P:r1+P+1,c0-P:c1+P+1]; mare=S<-100
S=np.where(mare,0,np.maximum(S,0))
KY=111132.0; KX=111320*math.cos(math.radians((LA0+LA1)/2)); dx=KX/1200; dy=KY/1200
W=(c1-c0)*dx; H=(r1-r0)*dy
F=6
A=np.clip(gaussian_filter(zoom(S,F,order=3,grid_mode=False),2.2),0,None)
M=gaussian_filter(zoom((~mare).astype(float),F,order=1),2.4)      # 1 terra, 0 mare
ny,nx=A.shape
X=np.linspace(-P*dx,W+P*dx,nx); Y=np.linspace(H+P*dy,-P*dy,ny)
def rdp(p,e):
    if len(p)<3: return p
    a,b=p[0],p[-1]; d=b-a; n=np.hypot(*d)
    q=np.abs(d[0]*(p[:,1]-a[1])-d[1]*(p[:,0]-a[0]))/n if n>0 else np.hypot(*(p-a).T)
    i=int(q.argmax())
    return np.vstack([rdp(p[:i+1],e)[:-1],rdp(p[i:],e)]) if q[i]>e else np.vstack([a,b])
Q=4                                             # quantizzazione: 4 m
def path(lines,eps,lmin,chiudi=False):
    o=[]
    for l in lines:
        if np.hypot(*np.diff(l,axis=0).T).sum()<lmin: continue
        l=rdp(l,eps); g=np.round(l/Q).astype(int); g[:,1]=round(H/Q)-g[:,1]
        s='M%d %d'%tuple(g[0]); d=np.diff(g,axis=0); d=d[(d!=0).any(1)]
        if not len(d): continue
        s+='l'+' '.join('%d %d'%tuple(v) for v in d)
        o.append((s+('z' if chiudi else '')).replace(' -','-'))
    return ''.join(o)
gen=contourpy.contour_generator(X,Y,np.where(M>.5,A,-1))
costa=contourpy.contour_generator(X,Y,np.pad(M[1:-1,1:-1],1)) .lines(.5)   # bordo chiuso
liv={}
B=np.where(M>.45,A,np.nan)
g2=contourpy.contour_generator(X,Y,np.ma.masked_invalid(B))
for q in range(25,1001,25):
    s=path(g2.lines(q),5,260)
    if s: liv[q]=s
# impluvi: riempimento delle conche, direzione D8, accumulo
import heapq
z=np.where(mare,-50,S).copy(); n,m=z.shape; vis=np.zeros_like(z,bool); par=-np.ones((n,m,2),int); h=[]; ordine=[]
for i in range(n):
    for j in range(m):
        if mare[i,j] or i in(0,n-1) or j in(0,m-1): heapq.heappush(h,(z[i,j],i,j)); vis[i,j]=1
while h:
    q,i,j=heapq.heappop(h); ordine.append((i,j))
    for a in(-1,0,1):
        for b in(-1,0,1):
            u,v=i+a,j+b
            if (a or b) and 0<=u<n and 0<=v<m and not vis[u,v]:
                vis[u,v]=1; z[u,v]=max(z[u,v],q); par[u,v]=(i,j); heapq.heappush(h,(z[u,v],u,v))
acc=np.ones((n,m))
for i,j in reversed(ordine):
    a,b=par[i,j]
    if a>=0: acc[a,b]+=acc[i,j]
SOG=150                                          # celle: circa 0,9 km2 di bacino
fiume=(acc>=SOG)&~mare; figli={}
for i,j in zip(*np.where(fiume)):
    a,b=par[i,j]
    if a>=0: figli.setdefault((a,b),[]).append((i,j))
teste=[(i,j) for i,j in zip(*np.where(fiume)) if (i,j) not in figli]
fatto=set(); rami={1:[],2:[]}
for t in sorted(teste,key=lambda t:-S[t]):
    l=[t]; c=t; fatto.add(t)
    while True:
        a,b=par[c]
        if a<0: break
        l.append((a,b))
        if (a,b) in fatto or mare[a,b]: break
        fatto.add((a,b)); c=(a,b)
    p=np.array([((j-P)*dx,H-(i-P)*dy) for i,j in l])
    if len(p)>4:
        k=np.array([1,2,3,2,1])/9; pp=np.pad(p,((2,2),(0,0)),'edge'); p=np.c_[np.convolve(pp[:,0],k,'valid'),np.convolve(pp[:,1],k,'valid')]
        rami[2 if acc[l[-2]]>1500 else 1].append(p)
# ombreggiatura (sole convenzionale da nord-ovest)
gy,gx=np.gradient(A,dy/F,dx/F); gy=-gy
az,al=math.radians(315),math.radians(42); k=1.5
nx_,ny_,nz_=-gx*k,-gy*k,np.ones_like(gx); L=np.sqrt(nx_**2+ny_**2+1)
o=(nx_*math.sin(az)*math.cos(al)+ny_*math.cos(az)*math.cos(al)+math.sin(al))/L
o=np.where(M>.5,o,math.sin(al)); o=o[P*F:-P*F,P*F:-P*F]
Image.fromarray(np.uint8(np.clip(o,0,1)*255)).resize((1100,round(1100*H/W)),Image.LANCZOS).save('ombra.webp',quality=62)
G=np.where(mare,-1,np.round(S)).astype('<i2')[P:-P,P:-P]
json.dump(dict(la0=LA0,la1=LA1,lo0=LO0,lo1=LO1,w=round(W),h=round(H),q=Q,costa=path(costa,4,1500,True),curve=liv,
  impluvi=[path(rami[1],12,300),path(rami[2],12,300)],righe=G.shape[0],colonne=G.shape[1],quote=base64.b64encode(G.tobytes()).decode()),
  open('sestri.json','w'),separators=(',',':'))
# fondino per le testate: curve ogni 50 m sulle alture sopra Sestri
sv=''.join('<path d="%s"%s/>'%(liv[q],' stroke-width="9"' if q%200==0 else '') for q in liv if q%50==0)
open('curve.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="700 0 1500 1500" fill="none" stroke="#cdd6c4" stroke-width="4.5">'+sv+'</svg>')
print('km',W/1000,H/1000,'griglia',G.shape,'livelli',len(liv))
