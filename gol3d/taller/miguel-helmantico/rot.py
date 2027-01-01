import cv2,numpy as np,glob,sys
from scipy.optimize import least_squares
from cam import rot,proj,suelo,CX,CY,G
F=sorted(glob.glob('fr/*.png'));n=len(F);idx=list(range(0,n,3));T=1+np.array(idx)/30;N=len(idx)
o=cv2.SIFT_create(3000,contrastThreshold=.015);K=[]
for i,t in zip(idx,T):
    g=cv2.imread(F[i],0);m=np.zeros_like(g);m[45:(232 if t>7 else 200)]=255;K.append(o.detectAndCompute(g,m))
bf=cv2.BFMatcher();PR=[]
for a in range(N):
    for d in(1,2,4,7,11):
        b=a+d
        if b>=N:continue
        M=[m for m,q in bf.knnMatch(K[a][1],K[b][1],k=2) if m.distance<.7*q.distance]
        if len(M)<25:continue
        P=np.float32([K[a][0][m.queryIdx].pt for m in M]);Q=np.float32([K[b][0][m.trainIdx].pt for m in M]);H,k=cv2.findHomography(P,Q,cv2.RANSAC,2.0)
        k=k.ravel()>0
        if k.sum()<20:continue
        w=np.where(k)[0];w=w[np.linspace(0,len(w)-1,min(len(w),24)).astype(int)];PR.append((a,b,P[w],Q[w]))
print(len(PR),'pares')
at=lambda t:int(np.argmin(abs(T-t)))
# lineas vistas (t, tipo, x,y)
def unp(v):
    c=v[:3];f=v[3]*100;return c,f,v[5:].reshape(N,3),v[4]*10
def Rs(q):
    p,t,r=q.T;z=0*p;f=np.stack([np.sin(p)*np.cos(t),-np.sin(t),-np.cos(p)*np.cos(t)],1);rt=np.stack([np.cos(p),z,np.sin(p)],1);u=np.cross(rt,f);cr,sr=np.cos(r)[:,None],np.sin(r)[:,None];return np.stack([cr*rt+sr*u,-sr*rt+cr*u,f],1)
A=np.concatenate([np.full(len(p[2]),p[0]) for p in PR]);Bq=np.concatenate([np.full(len(p[2]),p[1]) for p in PR]);PA=np.concatenate([p[2] for p in PR]);PB=np.concatenate([p[3] for p in PR])
cx=20.16
def rb(l):return np.sign(l)*np.sqrt(np.minimum(l*l,2*abs(l)*6))
def res(v):
    c,f,q,zm=unp(v);R=Rs(q);d=np.stack([(PA[:,0]-CX)/f,-(PA[:,1]-CY)/f,np.ones(len(PA))],1);w=np.einsum('nij,ni->nj',R[A],d);e=np.einsum('nij,nj->ni',R[Bq],w);r=np.stack([CX+f*e[:,0]/e[:,2]-PB[:,0],CY-f*e[:,1]/e[:,2]-PB[:,1]],1).ravel();r=np.sign(r)*np.sqrt(np.minimum(r*r,2*abs(r)*3))
    o=[r*.25]
    a=at(11);P=np.array([(-G,2.44,0),(G,2.44,0),(-G,0,0),(G,0,0),(-cx,0,16.5)]);Q=np.array([(174,179),(304,183),(174,240.5),(304.5,239.5),(62.5,279.5)]);o.append(3*(proj(c,f,R[a],P)-Q).ravel())
    def lin(a,x,y,z=None,X=None):
        g=suelo(c,f,R[a],x,y);s=g[2]
        return proj(c,f,R[a],[(g[0],0,z) if z is not None else (X,0,g[2])])[0][1]-y
    l=[3*lin(a,x,y,z=16.5) for x,y in((180,269.5),(330,258),(430,250))]+[3*lin(a,-15,276,X=-cx)]
    a=at(8.5);l+=[3*lin(a,x,y,z=16.5) for x,y in((0,248),(200,235),(300,231))]
    b=at(2);l+=[2*lin(b,x,y,z=zm) for x,y in((485,197),(601,207),(700,220),(844,244))]
    # circulo central, media vuelta cercana a nuestra porteria
    for x,y in((288,204),(324,209),(460,219),(546,220.5)):
        g=suelo(c,f,R[b],x,y);h=np.array([g[0],g[2]-zm]);rr=np.hypot(*h);p=h/rr*9.15;l+=list(2*(proj(c,f,R[b],[(p[0],0,p[1]+zm)])[0]-[x,y])*[.3,1])
    return np.concatenate(o+[np.nan_to_num(rb(np.array(l)),nan=50,posinf=50,neginf=-50),[25*(c[1]-1.15),1*(f/100-10.8),1.5*(zm-48)],6*q[:,2],60*np.diff(q,2,axis=0).ravel()*.3])
best=None
from scipy.sparse import lil_matrix
for c0 in((-32,1.4,35),(-36,1.4,48)):
    a=at(11);q=np.zeros((N,3));px=0
    # arranque: pan segun desplazamiento medio
    mv=np.zeros(N)
    for p in PR:
        if p[1]==p[0]+1:mv[p[1]]=np.median(p[3][:,0]-p[2][:,0])
    X=np.cumsum(mv);b0=np.arctan2(-c0[0],c0[2]);q[:,0]=b0+(240-CX)/-1150-(X-X[a])/1150;q[:,1]=.02
    v=np.r_[c0,11.5,5.0,q.ravel()]
    s=least_squares(res,v,method='trf',x_scale='jac',max_nfev=60);print(c0,round(s.cost,1),s.x[:5].round(3))
    if best is None or s.cost<best.cost:best=s
c,f,q,zm=unp(best.x);R=Rs(q);np.savez('rot.npz',T=T,R=R,c=c,f=f,zm=zm)
print('palos',(proj(c,f,R[at(11)],[(-G,2.44,0),(G,2.44,0),(-G,0,0),(G,0,0),(-cx,0,16.5),(cx,0,16.5)])).round(1).tolist())
b=at(2);print('medio',[suelo(c,f,R[b],x,y)[[0,2]].round(1).tolist() for x,y in((485,197),(601,207),(844,244),(288,204),(324,209),(460,219),(546,220.5),(228,283),(175,435))],zm)
d=np.stack([(PA[:,0]-CX)/f,-(PA[:,1]-CY)/f,np.ones(len(PA))],1);w=np.einsum('nij,ni->nj',R[A],d);e=np.einsum('nij,nj->ni',R[Bq],w);r=np.hypot(CX+f*e[:,0]/e[:,2]-PB[:,0],CY-f*e[:,1]/e[:,2]-PB[:,1]);print('reproy mediana',np.median(r).round(2),np.percentile(r,90).round(2))

def sh(t,X):return proj(c,f,R[at(t)],X).round(0).tolist()
print('punta D y esquina en 8.5',sh(8.5,[(7.3,0,16.5),(20.16,0,16.5),(-7.3,0,16.5),(0,0,20.15)]))
print('circulo en 2',sh(2,[(0,0,zm-9.15),(-9.15,0,zm),(9.15,0,zm),(-20,0,zm),(-15,0,zm)]),'vistos 288,204 /460,219 / 546,220')
import cv2
def dib(t,o):
    im=cv2.imread(F[idx[at(t)]]);im=cv2.resize(im,None,fx=2,fy=2)
    L=[[(-20.16,0),(-20.16,16.5),(20.16,16.5),(20.16,0)],[(-31,0),(31,0)],[(-9.16,0),(-9.16,5.5),(9.16,5.5),(9.16,0)],[(-31,zm),(31,zm)],[(9.15*np.cos(a),zm+9.15*np.sin(a)) for a in np.linspace(0,6.283,50)],[(9.15*np.cos(a),11+9.15*np.sin(a)) for a in np.linspace(.65,2.49,20)]]
    for l in L:
        for p,q_ in zip(l,l[1:]):
            g=np.array([[p[0]+(q_[0]-p[0])*u,0,p[1]+(q_[1]-p[1])*u] for u in np.linspace(0,1,24)]);d=((g-c)@R[at(t)].T)[:,2];k=proj(c,f,R[at(t)],g)
            for i in range(23):
                if d[i]>1 and d[i+1]>1:cv2.line(im,tuple(int(x*2) for x in k[i].clip(-3000,3000)),tuple(int(x*2) for x in k[i+1].clip(-3000,3000)),(0,0,255),1,cv2.LINE_AA)
    return im[270:640]
cv2.imwrite('chk.png',np.vstack([dib(t,0) for t in(2,5,8.5,11)]))
