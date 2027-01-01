import numpy as np,json,sys
sys.path.insert(0,'a8')
from scipy.interpolate import PchipInterpolator as Pc
from scipy.optimize import least_squares
from rotz import c,f,R as RT,T as TR,g,ray
from pos import P as PX,BOL
T0,T1=2.9,11.4;T=np.round(np.arange(T0,T1+.01,.1),2)
M_=lambda t:RT[int(np.argmin(abs(TR-t)))]
def suav(k):
    a=np.array([(t,*g(t,x,y)[[0,2]]) for t,x,y in PX[k]]);o=[]
    for t in T:   # recta local con pesos: quita el temblor de los pies
        w=np.exp(-((a[:,0]-t)/.42)**2/2)+1e-9;A=np.stack([np.ones(len(a)),a[:,0]-t],1);q=np.linalg.lstsq(A*w[:,None]**.5+0,a[:,1:]*w[:,None]**.5,rcond=None)[0]
        if t<a[0,0]-.05 or t>a[-1,0]+.05:q=np.full((1,2),np.nan)
        o.append(q[0])
    o=np.array(o).T;v=np.where(~np.isnan(o[0]))[0];return np.array([np.interp(T,T[v],r[v]) for r in o])
o={k:suav(k) for k in PX}
pc=lambda K:np.array([Pc([q[0] for q in K],[q[i] for q in K])(T) for i in(1,2)])
# Adrian: llega y tira; Oscar: espera, recoge y tira; el 10 rival despeja; el portero
o['A'][:, :]=pc([(2.9,-.9,9.0),(3.1,-1.25,8.75),(3.3,-1.6,8.25),(3.5,-1.75,7.75),(3.68,-1.8,7.45),(4.0,-2.1,7.3),(4.6,-2.4,7.8),(5.4,-3.1,8.1),(6.2,-3.4,8.8),(7,-4.3,8.5),(8,-4.0,9.1),(8.9,-3.1,9.7),(9.8,-3.1,9.9),(10.4,-4.2,9.2),(11.4,-4.8,8.8)])
o['O']=pc([(2.9,-6.0,7.0),(3.8,-6.1,8.4),(4.6,-6.6,9.9),(5.6,-7.6,12.2),(6.6,-8.6,13.9),(7.4,-8.9,14.9),(7.8,-8.85,15.0),(8.2,-8.95,15.2),(8.45,-8.85,15.45),(8.72,-8.55,15.3),(9.1,-8.1,14.6),(9.6,-7.8,14.2),(10.2,-7.4,13.6),(10.8,-6.6,12.7),(11.4,-5.6,11.8)])
o['v17'][:,T>8.0]=pc([(2.9,0,0),(8.1,-7.9,13.4),(8.4,-8.2,13.9),(8.7,-8.95,13.85),(9.2,-9.0,13.7),(10.2,-8.8,12.8),(11.4,-8.5,11.5)])[:,T>8.0]
o['v10'][:,T<7.2]=pc([(2.9,-3.2,3.9),(3.8,-5,3.4),(5,-5.9,3.0),(5.7,-7.3,2.9),(6.05,-7.9,2.95),(6.5,-8.6,3.1),(7.2,-10,3.9),(9,-11,6)])[:,T<7.2]
o['K']=pc([(2.9,-.2,.7),(3.8,-.6,.6),(4.4,-.9,.45),(5.2,-1.0,.5),(6.2,-1.5,.7),(7,-1.9,1.1),(7.8,-2.5,1.4),(8.6,-2.9,1.6),(9.2,-3.1,1.3),(9.6,-3.1,1.0),(11.4,-3.0,.9)])
o['H'][:,T>8.3]=pc([(2.9,0,0),(8.3,-2.3,18.6),(9,-2.9,18.9),(10.2,-4.0,17.6),(11.4,-5.0,15.2)])[:,T>8.3]
# tiro: sale de Oscar y pasa por los rayos del video
S0=(-8.2,14.75);K0=8.72;V=[b for b in BOL if 9<b[0]<10.05]
def e(v):
    r=[]
    for t,x,y in V:
        u=t-K0;p=np.array([S0[0]+v[0]*u,.11+v[1]*u-4.9*u*u*v[3],S0[1]+v[2]*u])-c;q=M_(t)@p;r+=[512+f*q[0]/q[2]-x,288-f*q[1]/q[2]-y]
    return r+[5*(v[3]-.9),25*(S0[1]+v[2]*(10.06-K0))]
s=least_squares(e,[6,7.3,-11,.9]);v=s.x;print('tiro',v.round(2),'px',np.round(s.fun[:-2]).astype(int).tolist())
tiro=lambda t:(S0[0]+v[0]*(t-K0),.11+v[1]*(t-K0)-4.9*(t-K0)**2*v[3],S0[1]+v[2]*(t-K0))
def par(a,b,h):return lambda t:(lambda s:tuple(a[1+i]+(b[1+i]-a[1+i])*s+(4*h*s*(1-s) if i==1 else 0) for i in range(3)))((t-a[0])/(b[0]-a[0]))
TR_=[par((2.9,-.9,.11,5.4),(3.3,-1.5,.11,6.2),0),par((3.3,-1.5,.11,6.2),(3.68,-1.75,.11,6.95),0),par((3.68,-1.75,.11,6.95),(4.2,-1.9,.45,2.6),.10),par((4.2,-1.9,.45,2.6),(4.65,-1.5,.11,2.0),.25),par((4.65,-1.5,.11,2.0),(5.1,-1.6,.11,2.9),.06),par((5.1,-1.6,.11,2.9),(5.45,-1.75,.11,3.2),0),
 par((5.45,-1.75,.11,3.2),(6.05,-7.8,.28,3.55),.75),par((6.05,-7.8,.28,3.55),(6.82,-8.0,.11,11.6),1.05),par((6.82,-8.0,.11,11.6),(7.72,-8.65,.72,14.4),.95),par((7.72,-8.65,.72,14.4),(7.98,-8.6,.11,14.5),0),par((7.98,-8.6,.11,14.5),(8.4,-8.45,.11,14.75),0),par((8.4,-8.45,.11,14.75),(K0,S0[0],.11,S0[1]),0)]
FI=[8.,8.]
fin=10.16;E0=tiro(fin)
RE=[par((fin,*E0),(10.62,E0[0]+.05,.11,-1.15),.0),par((10.62,E0[0]+.05,.11,-1.15),(10.9,E0[0]+.25,.11,-.95),.12),par((10.9,E0[0]+.25,.11,-.95),(11.5,E0[0]+.6,.11,-.7),0)]
cor=[2.9,3.3,3.68,4.2,4.65,5.1,5.45,6.05,6.82,7.72,7.98,8.4,K0]
def bola(t):
    if t<K0:return TR_[int(np.searchsorted(cor,t,'right'))-1](t)
    if t<=fin:return tiro(t)
    for lim,h in((10.62,RE[0]),(10.9,RE[1]),(99,RE[2])):
        if t<=lim:
            x=h(t)
            if lim==10.62:u=(t-fin)/(.46);x=(x[0],.11+(E0[1]-.11)*(1-u*u),x[2])
            return x
B=[[round(float(q),3) for q in bola(t)] for t in T]
ks=list(o)
libre={'A':(2.9,3.9),'v12':(5.0,5.8),'v10':(5.7,6.3),'O':(7.5,9.0),'N':(0,0)}
fijo={('A',i) for i,t in enumerate(T) if 3.2<t<4.3}|{('O',i) for i,t in enumerate(T) if 7.4<t<9.3}|{('v10',i) for i,t in enumerate(T) if 5.6<t<6.5}|{('v12',i) for i,t in enumerate(T) if 5.1<t<5.8}
o['v12'][:,(T>4.8)&(T<5.9)]=pc([(2.9,0,0),(4.8,-1.45,2.4),(5.15,-1.15,2.7),(5.45,-1.2,3.05),(5.9,-1.6,3.0),(11,0,0)])[:,(T>4.8)&(T<5.9)]
sv=lambda r:np.convolve(np.pad(r,2,mode='edge'),[.1,.2,.4,.2,.1],'valid')
o['v12']=np.array([sv(sv(r)) for r in o['v12']])
RR=.78
for _ in range(60):
    for i,a in enumerate(ks):
        for j,t in enumerate(T):
            L=libre.get(a,(0,0))
            if L[0]<=t<=L[1] or B[j][1]>1.0 or t>10:continue
            d=o[a][:,j]-np.array([B[j][0],B[j][2]]);n=max(np.hypot(*d),1e-3)
            if n<.62:o[a][:,j]+=(.62-n)*d/n
        for b in ks[i+1:]:
            d=o[b]-o[a];n=np.maximum(np.hypot(*d),1e-3);h=np.maximum(RR-n,0)*d/n
            for j in np.where(n<RR)[0]:
                fa,fb=(a,j) in fijo,(b,j) in fijo;wa,wb=(0,1) if fa and not fb else (1,0) if fb and not fa else (.5,.5);o[a][:,j]-=wa*h[:,j];o[b][:,j]+=wb*h[:,j]
for k in ks:
    for _ in range(2 if k in'AO' else 3):o[k]=np.array([sv(r) for r in o[k]])
if __name__=='__main__':
    for k in ks:
        v_=np.hypot(*np.diff(o[k],axis=1))/.1;er=[]
        for t,x,_ in PX[k]:
            p=M_(t)@(np.array([np.interp(t,T,o[k][0]),0,np.interp(t,T,o[k][1])])-c);er.append(512+f*p[0]/p[2]-x)
        d=[np.hypot(B[i][0]-o[k][0,i],B[i][2]-o[k][1,i])+max(0,B[i][1]-1.3) for i in range(len(T))];j=int(np.argmin(d));print(k,'bal',round(min(d),2),'@',T[j],'vmax',round(v_.max(),1),'@',T[int(v_.argmax())],'err',np.round(er).astype(int).tolist())
    er=[]
    for t,x,y in BOL:
        q=M_(t)@(np.array(bola(t))-c);er.append((t,int(512+f*q[0]/q[2]-x),int(288-f*q[1]/q[2]-y)))
    print('balon err px',er);print('entra',np.round(bola(10.06),2),'red',np.round(E0,2))
    D={k:[[round(float(x),2),round(float(z),2)] for x,z in o[k].T] for k in o};D['B']=B;open('a8/data.js','w').write('const DATOS='+json.dumps(D,separators=(',',':'))+';')
