import cv2,numpy as np,glob
from scipy.optimize import least_squares
CX,CY=640,360;G=3.66
def rot(p,t,r):return Rs(np.array([[p,t,r]]))[0]
def proj(c,f,R,X):
    d=(np.atleast_2d(np.asarray(X,float))-c)@R.T;return np.stack([CX+f*d[:,0]/d[:,2],CY-f*d[:,1]/d[:,2]],1)
def suelo(c,f,R,x,y,h=0):
    d=R[2]+R[0]*(x-CX)/f-R[1]*(y-CY)/f;return c+(h-c[1])/d[1]*d
def Rs(q):
    p,t,r=q.T;z=0*p;f=np.stack([np.sin(p)*np.cos(t),-np.sin(t),-np.cos(p)*np.cos(t)],1);rt=np.stack([np.cos(p),z,np.sin(p)],1);u=np.cross(rt,f);cr,sr=np.cos(r)[:,None],np.sin(r)[:,None];return np.stack([cr*rt+sr*u,-sr*rt+cr*u,f],1)
if __name__=='__main__':
    F=sorted(glob.glob('fr/*.png'));idx=list(range(0,len(F),3));T=np.array(idx)/30;N=len(idx);o=cv2.SIFT_create(3500,contrastThreshold=.008);K=[]
    for i,t in zip(idx,T):
        g=cv2.createCLAHE(3,(8,8)).apply(cv2.imread(F[i],0));m=np.full_like(g,255);m[350:]=0;yy,xx=np.mgrid[:720,:1280]
        if t>3.2:m[:,:330 if t>4.2 else 110]=0
        K.append(o.detectAndCompute(g,m))
    bf=cv2.BFMatcher();PR=[]
    for a in range(N):
        for d in(1,2,4,7,11):
            b=a+d
            if b>=N:continue
            M=[m for m,q in bf.knnMatch(K[a][1],K[b][1],k=2) if m.distance<.72*q.distance]
            if len(M)<20:continue
            P=np.float32([K[a][0][m.queryIdx].pt for m in M]);Q=np.float32([K[b][0][m.trainIdx].pt for m in M]);H,k=cv2.findHomography(P,Q,cv2.RANSAC,2.0);k=k.ravel()>0
            if k.sum()<15:continue
            w=np.where(k)[0];w=w[np.linspace(0,len(w)-1,min(len(w),24)).astype(int)];PR.append((a,b,P[w],Q[w]))
    print(len(PR),'pares; seguidos',sum(p[1]==p[0]+1 for p in PR),'de',N-1)
    at=lambda t:int(np.argmin(abs(T-t)));A=np.concatenate([np.full(len(p[2]),p[0]) for p in PR]);Bq=np.concatenate([np.full(len(p[2]),p[1]) for p in PR]);PA=np.concatenate([p[2] for p in PR]);PB=np.concatenate([p[3] for p in PR])
    PT=[(7.5,(-G,2.44,0),423,319.6),(7.5,(-G,0,0),428,414.6),(7.5,(G,2.44,0),636,312),(7.5,(G,0,0),638.3,398.8),(7.5,(-9.16,0,5.5),382.5,435.8),(7.5,(9.16,0,5.5),911.7,392.5),(7.5,(-7.3,0,16.5),807.5,442),(7.5,(0,0,11),845,413),
     (3.2,(-G,0,0),8.7,351),(3.2,(G,0,0),236.7,331),(3.2,(G,2.44,0),231,240.7),(3.2,(0,0,11),448,340.7),(3.2,(-7.3,0,16.5),427,368.7)]
    LZ=[(7.5,553,420,5.5),(7.5,803,395.8,5.5),(7.5,474,478,16.5),(7.5,716,448,16.5),(7.5,1120,410,16.5),(3.2,1000,298.7,16.5),(3.2,0,425,16.5),(3.2,200,398,16.5)]
    CI=[(802,279),(1067,254),(987,315),(1280,336.7)];MH=[(1182,215),(1230,235.5),(1280,256.7)]
    unp=lambda v:(v[:3],v[3]*100,v[5:].reshape(N,3),v[4]*10)
    rb=lambda l:np.sign(l)*np.sqrt(np.minimum(l*l,2*abs(l)*6))
    def res(v,det=0):
        global _
        c,f,q,zm=unp(v);R=Rs(q);d=np.stack([(PA[:,0]-CX)/f,-(PA[:,1]-CY)/f,np.ones(len(PA))],1);w=np.einsum('nij,ni->nj',R[A],d);e=np.einsum('nij,nj->ni',R[Bq],w);r=np.stack([CX+f*e[:,0]/e[:,2]-PB[:,0],CY-f*e[:,1]/e[:,2]-PB[:,1]],1).ravel()
        l=[];n=[]
        for t,X,x,y in PT:l+=list(3*(proj(c,f,R[at(t)],X)[0]-[x,y]))
        for t,x,y,z in LZ:g=suelo(c,f,R[at(t)],x,y);l.append(3*(proj(c,f,R[at(t)],(g[0],0,z))[0][1]-y))
        b=at(0)
        for x,y in MH:g=suelo(c,f,R[b],x,y);l.append(.7*(proj(c,f,R[b],(g[0],0,zm))[0][0]-x))
        for x,y in CI:g=suelo(c,f,R[b],x,y);h=np.array([g[0],g[2]-zm]);p=h/np.hypot(*h)*9.15;l+=list(2*(proj(c,f,R[b],(p[0],0,p[1]+zm))[0]-[x,y])*[.5,1])
        l=np.nan_to_num(np.array(l),nan=60,posinf=60,neginf=-60)
        if det:return l
        r=np.sign(r)*np.sqrt(np.minimum(r*r,2*abs(r)*3))
        return np.concatenate([r*WR,rb(l*WL),[.3*(zm-50),.2*(f/100-11)],WQ*q[:,2],WS*np.diff(q,2,axis=0).ravel()])
    WR,WL,WS,WQ=.25,1,18,6
    best=None;mv=np.zeros(N)
    for p in PR:
        if p[1]==p[0]+1:mv[p[1]]=np.median(p[3][:,0]-p[2][:,0])
    X=np.cumsum(mv);a=at(7.5)
    for c0 in((-38,5,45),):
        q=np.zeros((N,3));q[:,0]=np.arctan2(-c0[0],c0[2])-(530-CX)/1150-(X-X[a])/1150;q[:,1]=.05
        s=least_squares(res,np.r_[c0,11.5,5.0,q.ravel()],x_scale='jac',max_nfev=120);print(c0,round(s.cost,1),s.x[:5].round(3))
        if best is None or s.cost<best.cost:best=s
    for WR,WL,WS,WQ in((.15,2,10,2),(.1,3,6,.5)):
        best=least_squares(res,best.x,x_scale='jac',max_nfev=60);print('afinado',round(best.cost,1),best.x[:5].round(3))
    c,f,q,zm=unp(best.x);R=Rs(q);np.savez('rot.npz',T=T,R=R,c=c,f=f,zm=zm);print('residuos',res(best.x,1).round(1))
    print('banda lejana',suelo(c,f,R[at(0)],1182,215).round(1),'naranja',[suelo(c,f,R[at(t)],x,y)[[0,2]].round(1).tolist() for t,x,y in((3.2,0,440),(3.2,1280,494),(3.2,0,477),(3.2,1248,548),(0,0,405),(0,182,464),(0,1140,222),(0,1280,324))])
    def dib(t):
        im=cv2.resize(cv2.imread(F[idx[at(t)]]),None,fx=1.5,fy=1.5);S=[(9.15*np.cos(a),zm+9.15*np.sin(a)) for a in np.linspace(0,6.283,50)]
        for l in [[(-20.16,0),(-20.16,16.5),(20.16,16.5),(20.16,0)],[(-31,0),(31,0)],[(-9.16,0),(-9.16,5.5),(9.16,5.5),(9.16,0)],[(-31,zm),(31,zm)],S,[(9.15*np.cos(a),11+9.15*np.sin(a)) for a in np.linspace(.65,2.49,20)]]:
            for p,q_ in zip(l,l[1:]):
                g=np.array([[p[0]+(q_[0]-p[0])*u,0,p[1]+(q_[1]-p[1])*u] for u in np.linspace(0,1,24)]);d=((g-c)@R[at(t)].T)[:,2];k=proj(c,f,R[at(t)],g)
                for i in range(23):
                    if d[i]>1 and d[i+1]>1:cv2.line(im,tuple(int(x*1.5) for x in k[i].clip(-3000,3000)),tuple(int(x*1.5) for x in k[i+1].clip(-3000,3000)),(255,0,255),1,cv2.LINE_AA)
        return im[240:720]
    cv2.imwrite('chk.png',np.vstack([dib(t) for t in(0,2,3.2,5.5,7.5)]))
