import cv2,numpy as np,json,glob
from scipy.optimize import least_squares
F=sorted(glob.glob('fr/*.png'));n=len(F);T=1.5+np.arange(n)/30
# homografias entre fotogramas (fondo por encima del cesped)
orb=cv2.SIFT_create(2500);KP=[]
idx=list(range(0,n,2))
for i in idx:
    g=cv2.imread(F[i],0);m=np.zeros_like(g);m[40:415]=255;KP.append(orb.detectAndCompute(g,m))
bf=cv2.BFMatcher();H=[np.eye(3)]
for a in range(1,len(idx)):
    M=[m for m,q in bf.knnMatch(KP[a][1],KP[a-1][1],k=2) if m.distance<.7*q.distance]
    P=np.float32([KP[a][0][m.queryIdx].pt for m in M]);Q=np.float32([KP[a-1][0][m.trainIdx].pt for m in M])
    h,mk=cv2.findHomography(P,Q,cv2.RANSAC,1.2)
    if mk.sum()<60:print('pocos',T[idx[a]],mk.sum())
    H.append(H[-1]@h)   # lleva frame a -> frame 0
Ts=T[idx];H=np.array(H)
np.savez('h.npz',T=Ts,H=H)
A=20.16;S=9.16;f0=3.66
P1=(-A,0,16.5);P2=(A,0,16.5);G1=(-S,0,5.5);G2=(S,0,5.5);L=(-f0,0,0);R=(f0,0,0);A1=(-7.31,0,16.5)
O={2.3:([(A1,915,474,.4),(P1,535,453,.3)],[(1280,500)]),
3.5:([(A1,655,456,.4),(P1,300,436,.3)],[(1250,486)]),
4.5:([(A1,545,422,.4),(P1,150,413,.3)],[(1280,450)]),
5.5:([(A1,380,417,.4),(G1,670,386,1),(L,1001,375,1)],[(0,412),(1280,440)]),
6.5:([(A1,100,421,.4),(G2,1110,407,1),(L,730,385,1),(R,1007,391,1)],[(0,418),(1280,461)]),
7.5:([(P2,1172,484,1.5),(G2,900,422,1),(L,523,396,1),(R,801,402,.7)],[(0,429)]),
8.5:([(P2,1120,480,1.5),(G2,848,417,1),(G1,135,397,.7),(L,472,391,1),(R,748,399,1)],[(0,425)]),
9.2:([(P2,1113,485,1.5),(G2,843,425,1),(G1,128,405,.7),(L,463,399,1),(R,739,407,1)],[(0,434)])}
# alturas de los palos
tops={}
for t in(7.5,8.5,9.2):
    im=cv2.cvtColor(cv2.imread(f't{t}.png'),cv2.COLOR_BGR2HSV);r=[]
    for (X,x,y,w) in O[t][0]:
        if X in(L,R):
            yy=y-15
            while yy>100 and im[yy,x-4:x+5,2].max()>185:yy-=1
            r.append(((X[0],2.44,0),x,yy+1,.5))
    tops[t]=r;print(t,[(a[1],a[2]) for a in r])
def rot(p,t,r):
    f=np.array([-np.sin(p)*np.cos(t),-np.sin(t),-np.cos(p)*np.cos(t)]);rt=np.array([np.cos(p),0,-np.sin(p)]);u=np.cross(rt,f);return np.array([np.cos(r)*rt+np.sin(r)*u,-np.sin(r)*rt+np.cos(r)*u,f])
def proj(c,q,X):
    d=rot(*q[:3])@(np.array(X,float)-c);return np.array([640+q[3]*1000*d[0]/d[2],360-q[3]*1000*d[1]/d[2]])
def suelo(c,q,x,y,h=0):
    M=rot(*q[:3]);d=M[2]+M[0]*(x-640)/(q[3]*1000)-M[1]*(y-360)/(q[3]*1000);s=(h-c[1])/d[1];return c+s*d
TT=list(O)
def res(v):
    c=v[:3];o=[]
    for i,t in enumerate(TT):
        q=v[3+4*i:7+4*i]
        for X,x,y,w in O[t][0]:o+=list(w*(proj(c,q,X)-[x,y])*[.6,1.6])
        for X,x,y,w in tops.get(t,[]):o+=list(w*(proj(c,q,X)-[x,y]))
        for x,y in O[t][1]:
            g=suelo(c,q,x,y);p=proj(c,q,(g[0],0,16.5));o.append(1.2*(p[1]-y))
        o.append(60*q[2])
    f=v[6::4];o+=list(25*(f-f.mean()))
    return np.nan_to_num(np.array(o),nan=99,posinf=99,neginf=-99)
best=None
for cx in(15,28):
  for cz in(40,55):
    for h in(3,6):
      v=[cx,h,cz]
      for t in TT:v+=[.35-.5*(t<6),.05,0,1.7]
      s=least_squares(res,v,loss='soft_l1',f_scale=3,max_nfev=400);print(cx,cz,h,round(s.cost,1),s.x[:3].round(1))
      if best is None or s.cost<best.cost:best=s
v=best.x;c=v[:3]
for i,t in enumerate(TT):
    q=v[3+4*i:7+4*i];print(t,q.round(3),[tuple((proj(c,q,X)-[x,y]).round(1)) for X,x,y,w in O[t][0]+tops.get(t,[])])
np.save('cam.npy',v)
