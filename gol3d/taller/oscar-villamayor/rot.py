import cv2,numpy as np,glob
from scipy.optimize import least_squares
CX,CY=512,288;G=3.66
def Rs(q):
    p,t,r=q.T;z=0*p;f=np.stack([np.sin(p)*np.cos(t),-np.sin(t),-np.cos(p)*np.cos(t)],1);rt=np.stack([np.cos(p),z,np.sin(p)],1);u=np.cross(rt,f);cr,sr=np.cos(r)[:,None],np.sin(r)[:,None];return np.stack([cr*rt+sr*u,-sr*rt+cr*u,f],1)
def proj(c,f,R,X):
    d=(np.atleast_2d(np.asarray(X,float))-c)@R.T;return np.stack([CX+f*d[:,0]/d[:,2],CY-f*d[:,1]/d[:,2]],1)
def suelo(c,f,R,x,y,h=0):
    d=R[2]+R[0]*(x-CX)/f-R[1]*(y-CY)/f;return c+(h-c[1])/d[1]*d
if __name__=='__main__':
    F=sorted(glob.glob('fr/*.png'));idx=list(range(0,len(F),3));T=np.array(idx)/30;N=len(idx);o=cv2.SIFT_create(3000,contrastThreshold=.008);K=[]
    for i,t in zip(idx,T):
        g=cv2.createCLAHE(3,(8,8)).apply(cv2.imread(F[i],0));m=np.full_like(g,255);m[262:]=0;m[:110]=0
        K.append(o.detectAndCompute(g,m))
    bf=cv2.BFMatcher();PR=[]
    for a in range(N):
        for d in(1,2,4,7,11,20):
            b=a+d
            if b>=N:continue
            M=[m for m,q in bf.knnMatch(K[a][1],K[b][1],k=2) if m.distance<.75*q.distance]
            if len(M)<20:continue
            P=np.float32([K[a][0][m.queryIdx].pt for m in M]);Q=np.float32([K[b][0][m.trainIdx].pt for m in M]);H,k=cv2.findHomography(P,Q,cv2.RANSAC,1.5);k=k.ravel()>0
            if k.sum()<15:continue
            w=np.where(k)[0];w=w[np.linspace(0,len(w)-1,min(len(w),24)).astype(int)];PR.append((a,b,P[w],Q[w]))
    print(len(PR),'pares')
    at=lambda t:int(np.argmin(abs(T-t)));A=np.concatenate([np.full(len(p[2]),p[0]) for p in PR]);Bq=np.concatenate([np.full(len(p[2]),p[1]) for p in PR]);PA=np.concatenate([p[2] for p in PR]);PB=np.concatenate([p[3] for p in PR])
    PT=[]
    for t,xl,yt,yb,xr,yr in((9.2,693,176,281,942,170),(10,516,189,293,756,186),(11,430,193,298,667,190),(5,462,178,281,700,170),(7.5,718,149,252,None,0),(3,348,184,None,585,173),(8.6,783,160,263,None,0),(1.5,214,182,None,455,173)):
        PT.append((t,(-G,2.44,0),xl,yt))
        if yb:PT.append((t,(-G,0,0),xl+1,yb))
        if xr:PT.append((t,(G,2.44,0),xr,yr))
    L16={8.2:[(0,288),(95,291),(250,299),(650,318),(800,325),(900,330)],8.6:[(0,293),(200,302),(650,325),(850,337)],9.2:[(0,301),(200,313),(550,334),(750,347)],10:[(0,324),(350,345),(600,366)],11:[(250,350),(500,372)],5:[(0,329),(350,343),(550,354)],3:[(150,347),(400,357)],1.5:[(0,347),(316,363)],7.5:[(0,296),(600,318),(800,332)]}
    L5={9.2:[(552,286),(790,299)],10:[(326,297),(600,310)],11:[(295,305),(526,316)]}
    LZ=[(t,x,y,16.5) for t in L16 for x,y in L16[t]]+[(t,x,y,5.5) for t in L5 for x,y in L5[t]]
    CI=[(8.2,40,310),(8.2,80,312),(8.2,250,313),(8.6,100,317),(8.6,200,318),(8.6,400,314),(9.2,50,324),(9.2,200,325),(9.2,350,326)]
    TIP=(8.2,22,305);FL=[(9.2,203,266),(8.6,298,257)]
    AR=np.array([(9.15*np.cos(a),0,11+9.15*np.sin(a)) for a in np.linspace(.65,2.49,60)])
    unp=lambda v:(v[:3],v[3]*100,v[5:].reshape(N,3),v[4]*10)
    rb=lambda l:np.sign(l)*np.sqrt(np.minimum(l*l,2*abs(l)*6))
    def res(v,det=0):
        c,f,q,xt=unp(v);R=Rs(q);d=np.stack([(PA[:,0]-CX)/f,-(PA[:,1]-CY)/f,np.ones(len(PA))],1);w=np.einsum('nij,ni->nj',R[A],d);e=np.einsum('nij,nj->ni',R[Bq],w);r=np.stack([CX+f*e[:,0]/e[:,2]-PB[:,0],CY-f*e[:,1]/e[:,2]-PB[:,1]],1).ravel()
        l=[]
        for t,X,x,y in PT:l+=list(3*(proj(c,f,R[at(t)],X)[0]-[x,y]))
        for t,x,y,z in LZ:g=suelo(c,f,R[at(t)],x,y);l.append(3*(proj(c,f,R[at(t)],(g[0],0,z))[0][1]-y))
        for t,x,y in CI:g=suelo(c,f,R[at(t)],x,y);h=np.array([g[0],g[2]-11]);p=h/max(np.hypot(*h),.1)*9.15;l+=list(2*(proj(c,f,R[at(t)],(p[0],0,p[1]+11))[0]-[x,y])*[.1,1])
        k=proj(c,f,R[at(8.2)],AR)[:,0];l.append(1.5*(k.min()-22))
        for t,x,y in FL:l+=list(1*(proj(c,f,R[at(t)],(-xt,0,0))[0]-[x,y]))
        l=np.nan_to_num(np.array(l),nan=60,posinf=60,neginf=-60)
        if det:return l
        r=np.sign(r)*np.sqrt(np.minimum(r*r,2*abs(r)*3));return np.concatenate([r*WR,rb(l*WL),WQ*q[:,2],WS*np.diff(q,2,axis=0).ravel()])
    WR,WL,WS,WQ=.25,1,18,2;best=None;mv=np.zeros(N)
    for p in PR:
        if p[1]==p[0]+1:mv[p[1]]=np.median(p[3][:,0]-p[2][:,0])
    X=np.cumsum(mv);a=at(9.2)
    for c0 in((28,2.2,26),(36,2.5,34),(24,2,34)):
        f0=1400;q=np.zeros((N,3));q[:,0]=np.arctan2(-c0[0],c0[2])-(818-CX)/f0-(X-X[a])/f0;q[:,1]=.0
        s=least_squares(res,np.r_[c0,f0/100,3.0,q.ravel()],x_scale='jac',max_nfev=150);print(c0,round(s.cost,1),s.x[:5].round(3))
        if best is None or s.cost<best.cost:best=s
    for WR,WL,WS,WQ in((.15,2,10,1),(.1,3,6,.3)):
        best=least_squares(res,best.x,x_scale='jac',max_nfev=80);print('afinado',round(best.cost,1),best.x[:5].round(3))
    c,f,q,xt=unp(best.x);R=Rs(q);np.savez('rot.npz',T=T,R=R,c=c,f=f,xt=xt);print('residuos',(res(best.x,1)/3).round(1))

    def dib(t):
        im=cv2.resize(cv2.imread(F[idx[at(t)]]),None,fx=2,fy=2);S=[[(-20.16,0),(-20.16,16.5),(20.16,16.5),(20.16,0)],[(-xt,0),(xt,0)],[(-9.16,0),(-9.16,5.5),(9.16,5.5),(9.16,0)],[(9.15*np.cos(a),11+9.15*np.sin(a)) for a in np.linspace(.65,2.49,20)]]
        L=[[(x,0,z) for x,z in l] for l in S]+[[(-G,0,0),(-G,2.44,0),(G,2.44,0),(G,0,0)]]
        for l in L:
            for p,q_ in zip(l,l[1:]):
                g=np.array([np.array(p)+(np.array(q_)-np.array(p))*u for u in np.linspace(0,1,24)]);d=((g-c)@R[at(t)].T)[:,2];k=proj(c,f,R[at(t)],g)
                for i in range(23):
                    if d[i]>1 and d[i+1]>1:cv2.line(im,tuple(int(x*2) for x in k[i].clip(-3000,3000)),tuple(int(x*2) for x in k[i+1].clip(-3000,3000)),(255,0,255),1,cv2.LINE_AA)
        return im[290:760]
    cv2.imwrite('chk.png',np.vstack([dib(t) for t in(1.5,3,5,7.5,8.6,10)]))
