import numpy as np
from scipy.optimize import least_squares
z=np.load('h.npz');Ts,H=z['T'],z['H'];ix=lambda t:int(np.argmin(abs(Ts-t)))
def rot(p,t,r):
    f=np.array([np.sin(p)*np.cos(t),-np.sin(t),-np.cos(p)*np.cos(t)]);rt=np.array([np.cos(p),0,np.sin(p)]);u=np.cross(rt,f);return np.array([np.cos(r)*rt+np.sin(r)*u,-np.sin(r)*rt+np.cos(r)*u,f])
CX,CY=416,232
def proj(c,f,R,X):
    d=(np.atleast_2d(X)-c)@R.T;return np.stack([CX+f*d[:,0]/d[:,2],CY-f*d[:,1]/d[:,2]],1)
def suelo(c,f,R,x,y,h=0):
    d=R[2]+R[0]*(x-CX)/f-R[1]*(y-CY)/f;return c+(h-c[1])/d[1]*d
G=3.66;B=20.16;HP=1.35;WL=1
_m=np.linalg.inv(H[ix(11)])@H[ix(8.5)]@[489,226,1];PL=_m[:2]/_m[2];print('punta en 11',PL)
def res(v,full=0):
    c=v[:3];f=v[3]*100;R=rot(*v[4:7]);o=[]
    P=np.array([(-G,2.44,0),(G,2.44,0),(-G,0,0),(G,0,0),(-B,0,16.5)]);Q=np.array([(174,179),(304,183),(174,240.5),(304.5,239.5),(62.5,279.5)])
    o=list(((proj(c,f,R,P)-Q)*[[1],[1],[1],[.6],[1]]).ravel())
    a=suelo(c,f,R,-15,276);o.append(proj(c,f,R,[(-B,0,a[2])])[0][1]-276)
    for x,y in((180,269.5),(330,258),(430,250)):
        a=suelo(c,f,R,x,y);o.append(1.5*(proj(c,f,R,[(a[0],0,16.5)])[0][1]-y))
    o.append(40*v[6]);o.append(8*(c[1]-HP));o+=list(WL*(proj(c,f,R,[(B,0,16.5)])[0]-PL)*[.15,1]);return np.array(o)
if __name__=='__main__':
    S=[]
    for cx in(-45,-35,-28):
        for cz in(40,55,70):
            for h in(2,4):
                s=least_squares(res,[cx,h,cz,8,.6,.03,0],loss='soft_l1',max_nfev=800);S.append((round(s.cost,2),s.x.round(3)))
    S.sort(key=lambda a:a[0]);print(*S[:4],sep='\n')
    v=S[0][1];print(res(v).round(1));c,f,R=v[:3],v[3]*100,rot(*v[4:7]);np.save('cam.npy',v)
    print('esquina lejana proy en 11',proj(c,f,R,[(B,0,16.5),(0,0,16.5),(0,0,11)]).round(1))
    # rotacion de cada fotograma a partir de la homografia con t=11
    i0=ix(11);RR=[]
    from scipy.spatial.transform import Rotation as Ro
    K=np.array([[f,0,CX],[0,-f,CY],[0,0,1.]])
    for a in range(len(Ts)):
        M=np.linalg.inv(H[i0])@H[a];g=np.array([(x,y,1) for x in(60,240,420,600,780) for y in(60,140,210)],float).T
        q=M@g;q/=q[2];A=np.linalg.inv(K)@q;Bv=np.linalg.inv(K)@g;A/=np.linalg.norm(A,axis=0);Bv/=np.linalg.norm(Bv,axis=0)
        D=np.diag([1,1,-1.]);r,_=Ro.align_vectors((D@R.T@A).T,Bv.T);RR.append((D@r.as_matrix()).T)
        if a%15==0:
            e=proj(np.zeros(3),f,RR[-1],(R.T@A).T)-g[:2].T;print(round(Ts[a],2),'err',np.abs(e).max().round(1),end=' | ')
    np.savez('rot.npz',T=Ts,R=np.array(RR),c=c,f=f)
    a=ix(2)
    for n,l in(('medio',[(485,197),(601,207),(844,244)]),('circulo',[(288,204),(324,209),(460,219),(546,220.5)]),('naranja',[(228,283),(175,435)])):print('\n',n,[suelo(c,f,RR[a],x,y)[[0,2]].round(1) for x,y in l])
    a=ix(8.5);print('punta 8.5',suelo(c,f,RR[a],489,226)[[0,2]].round(1),suelo(c,f,RR[a],400,228)[[0,2]].round(1))
