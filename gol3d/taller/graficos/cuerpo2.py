import numpy as np, json, base64
from skimage.measure import marching_cubes
import fast_simplification as fs
V=lambda *a:np.array(a,float)
L=lambda d:np.sqrt((d*d).sum(-1))
def ell(p,c,r):
    q=(p-V(*c))/V(*r);k=L(q);return (k-1)*np.minimum.reduce(r)*np.where(k<1,1,1)
def cap(p,a,b,ra,rb):
    a=V(*a);b=V(*b);ab=b-a;t=np.clip(((p-a)@ab)/(ab@ab),0,1);return L(p-a-t[...,None]*ab)-(ra+(rb-ra)*t)
def su(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def sm(a,b,x):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def perfil(y,Y,R):return np.interp(y,Y,R)
def malla(f,lo,hi,h,n):
    lo=V(*lo);hi=V(*hi);ax=[np.arange(lo[i],hi[i]+h,h) for i in range(3)];G=np.stack(np.meshgrid(*ax,indexing='ij'),-1)
    v,t,_,_=marching_cubes(f(G),0,spacing=(h,)*3);v+=lo
    if len(t)>n: v,t=fs.simplify(v.astype('f4'),t.astype('i4'),1-n/len(t))
    v=v.astype(float);t=t.astype(int)
    # orientacion hacia fuera
    g=grad(f,v);fn=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])
    if (fn*(g[t].mean(1))).sum()<0:t=t[:,::-1]
    return v,t,g
def grad(f,v,e=.0015):
    g=np.stack([f(v+e*np.eye(3)[i])-f(v-e*np.eye(3)[i]) for i in range(3)],-1);return g/np.maximum(L(g),1e-9)[:,None]
def nmalla(v,t):
    n=np.zeros_like(v);fn=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]);[np.add.at(n,t[:,i],fn) for i in range(3)];return n/np.maximum(L(n),1e-12)[:,None]
A=np.radians(24);HOM=.140;HY=1.128
def br(s,d):return V(s*(HOM+np.sin(A)*d),HY-np.cos(A)*d,0)
# ---- camiseta
def torso(p,g=0):
    y=p[...,1];Y=[.73,.80,.90,1.0,1.07,1.12,1.16,1.185,1.21];wx=perfil(y,Y,[.168,.163,.154,.155,.160,.152,.122,.082,.054])+g;wz=perfil(y,Y,[.128,.122,.110,.106,.108,.100,.084,.064,.049])+g
    c=perfil(y,[.76,.95,1.1,1.22],[0,.004,-.002,-.012])
    q=(np.abs(p[...,0]/wx)**2.35+np.abs((p[...,2]-c)/wz)**2.35)**(1/2.35);return (q-1)*wz*.9
def manga(p,s,g=0):return cap(p,br(s,.0),br(s,.19),.049+g,.066+g)
def camiseta(p):
    d=torso(p)
    for s in(-1,1):
        m=np.maximum(manga(p,s),((p-br(s,.178))@V(s*np.sin(A),-np.cos(A),0)));d=su(d,m,.035)
    return np.maximum(np.maximum(d,.745-p[...,1]-.012*np.cos(p[...,0]*9)),p[...,1]-1.190+.42*(p[...,2]+.012))
def pliegues(v,n):
    x,y,z=v.T;ax=np.abs(x);cent=1-sm(.17,.24,ax)
    w=.0042*np.sin(95*(y+.55*ax)+7*np.sin(z*23)+3*np.sin(x*19+1))*sm(1.0,.84,y)*cent
    w+=.0036*np.sin(80*(ax*.9-y*1.0)+5*np.sin(z*31+x*11))*np.exp(-((ax-.135)**2+(y-1.06)**2)/.0045)
    d=(ax-HOM)*np.sin(A)-(y-HY)*np.cos(A);w+=.0028*np.sin(d*105+4*np.sin(z*35+1))*sm(.03,.09,d)*sm(.14,.2,ax)
    return v+n*(.45*w)[:,None]
# ---- pantalon
def pantalon(p):
    y=p[...,1];d=ell(p,(0,.815,-.004),(.132,.085,.096))
    for s in(-1,1):d=su(d,np.maximum(cap(p,(s*.066,.80,0),(s*.097,.52,.004),.076,.083),.545-y-.02*(np.abs(p[...,0])-.09)),.014)
    return np.maximum(d,y-.815)
def pl2(v,n):
    x,y,z=v.T;ax=np.abs(x);return v+.5*n*((.0045*np.sin(70*(y*.8+ax)+5*np.sin(z*25+x*9))*sm(.78,.64,y)+.003*np.sin(90*(y-ax)+4*np.sin(z*30))*sm(.9,.8,y))[:,None])
CX=.084
def pierna(p,s):
    a=cap(p,(s*.076,.80,0),(s*CX,.43,.006),.076,.045);b=cap(p,(s*CX,.43,.004),(s*CX,.10,-.008),.043,.030);d=su(a,b,.025)
    d=su(d,ell(p,(s*(CX+.004),.325,-.020),(.045,.088,.044)),.02);return su(d,ell(p,(s*CX,.435,.022),(.033,.036,.030)),.02)
def media(p,s):
    y=p[...,1];d=pierna(p,s)-.0045;d=su(d,ell(p,(s*CX,.25,.018),(.034,.11,.026)),.02);top=np.exp(-((y-.375)/.012)**2)*.0035;return np.maximum(np.maximum(d-top,y-.392),.06-y)
def bota(p,s):
    x=p[...,0]-s*CX;q=np.stack([x-s*.10*np.maximum(p[...,2],0)*.5,p[...,1],p[...,2]],-1)
    d=su(ell(q,(0,.046,-.028),(.033,.046,.045)),ell(q,(0,.034,.070),(.040,.034,.072)),.03);d=su(d,ell(q,(0,.07,0),(.032,.04,.045)),.03);return np.maximum(d,.008-p[...,1])
def suela(p,s):
    d=bota(p,s)-.0035;d=np.maximum(d,p[...,1]-.017);d=np.maximum(d,.006-p[...,1])
    for dx,dz in((-.02,.10),(.022,.10),(-.024,.05),(.026,.05),(-.016,-.045),(.016,-.045)):d=np.minimum(d,cap(p,(s*CX+dx+s*.05*max(dz,0),.012,dz),(s*CX+dx+s*.05*max(dz,0),.001,dz),.006,.005))
    return d
def brazo(p,s,g=False):
    e=br(s,.245);w=br(s,.455);d=su(cap(p,br(s,.02),e,.040,.034),su(cap(p,e,w,.034,.021),cap(p,e+.25*(w-e),e+.55*(w-e),.035,.027),.01),.02)
    return d
def mano(p,s,g=0):
    u=V(s*np.sin(A),-np.cos(A),0);f=V(0,0,1);n=np.cross(u,f);b=br(s,.455);r=.0085+g;k=.007+g*.4
    q=np.stack([(p-b)@f,(p-b)@u,(p-b)@n],-1);d=su(cap(q,(0,-.015,0),(0,.02,0),.0205+g,.022+g),ell(q,(.0,.045,0),(.036+g,.040+g,.0165+g)),.018)
    for i,x in enumerate((-.027,-.009,.009,.026)):
        l=(.052,.062,.066,.058)[i];d=su(d,np.minimum(cap(q,(x,.068,0),(x*1.08,.068+l*.5,-s*.004),r,r),cap(q,(x*1.08,.068+l*.5,-s*.004),(x*1.02,.068+l*.92,-s*.019),r,r*.85)),k)
    return su(d,np.minimum(cap(q,(.026,.022,0),(.050,.052,-s*.008),r*1.15,r*1.05),cap(q,(.050,.052,-s*.008),(.055,.078,-s*.012),r*1.05,r*.9)),.01)
def cuello(p):return np.maximum(cap(p,(0,1.10,-.012),(0,1.28,-.008),.046,.043),p[...,1]-1.28)
def ribete(p):  # cuello de la camiseta
    y0=1.212+.22*np.abs(p[...,0])-.10*np.maximum(p[...,2],-.02);d=torso(p,.004);return np.maximum(np.maximum(d,np.abs(p[...,1]-y0)-.0085),-torso(p,-.012))
# ---- escena para oclusion
def todo(p):
    d=np.minimum(camiseta(p),pantalon(p))
    for s in(-1,1):d=np.minimum(d,np.minimum(pierna(p,s),np.minimum(brazo(p,s),bota(p,s))))
    return np.minimum(d,ell(p,(0,1.36,0),(.085,.12,.09)))
def ao(v,n):
    o=np.zeros(len(v));
    for h in(.012,.03,.06,.1):o+=np.clip(h-todo(v+n*h),0,h)/h
    return np.clip(1-.30*o,.45,1)
# huesos: 0 cadera 1 torso 2 cabeza 3 brI 4 anI 5 brD 6 anD 7 muI 8 esI 9 muD 10 esD
def pesos(v,tipo,s=0):
    W=np.zeros((len(v),14));x,y,z=v.T
    if tipo=='torso':
        t=sm(.74,.88,y);u=sm(.90,1.06,y);W[:,1]=t*(1-u);W[:,11]=t*u;W[:,0]=1-t
        for s_,b in((-1,3),(1,5)):
            d=(x*s_-HOM)*np.sin(A)-(y-HY)*np.cos(A);perp=(x*s_-HOM)*np.cos(A)+(y-HY)*np.sin(A)
            w=sm(-.035,.065,d+.15*perp)*sm(-.030,.022,torso(v)-manga(v,s_))*sm(.06,.12,x*s_);W*=(1-w)[:,None];W[:,b]=w
    elif tipo=='pant':
        k=sm(.82,.68,y)*.97;r=sm(-.014,.014,x);W[:,0]=1-k;W[:,7]=k*(1-r);W[:,9]=k*r
    elif tipo=='pierna':
        a,b=(7,8) if s<0 else(9,10);k=sm(.475,.385,y);h=sm(.84,.74,y);f=sm(.125,.070,y);W[:,0]=1-h;W[:,a]=h*(1-k);W[:,b]=h*k*(1-f);W[:,12 if s<0 else 13]=h*k*f
    elif tipo=='brazo':
        a,b=(3,4) if s<0 else(5,6);d=(x*s-HOM)*np.sin(A)-(y-HY)*np.cos(A);k=sm(.205,.285,d);W[:,a]=1-k;W[:,b]=k
    elif tipo=='cuello':
        k=sm(1.17,1.24,y);W[:,11]=1-k;W[:,2]=k
    return W
def empaca(P):
    v=np.vstack([p[0] for p in P]);n=np.vstack([p[2] for p in P]);o=0;T=[]
    for p in P:T.append(p[1]+o);o+=len(p[0])
    W=np.vstack([p[3] for p in P]);idx=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,idx,1);w/=w.sum(1,keepdims=True)
    return v,np.vstack(T),n,idx,w,np.concatenate([np.full(len(p[0]),p[4]) for p in P]),ao(v,n)
R=[]
def pon(f,lo,hi,h,n,peso,parte,s=0,pl=None):
    v,t,g=malla(f,lo,hi,h,n)
    if pl:v=pl(v,g);g=nmalla(v,t)
    R.append((v,t,g,pesos(v,peso,s),parte))
# partes: 0 piel 1 pantalon 2 media 3 bota 4 suela 5 ribete 6 guante
pon(pantalon,(-.24,.50,-.15),(.24,.86,.15),.0055,3000,'pant',1,pl=pl2)
pon(cuello,(-.07,1.09,-.08),(.07,1.29,.07),.007,260,'cuello',0)
th=np.arange(40)/40*2*np.pi;Pc=[]
for a in th:
    lo_,hi_=0.,.2
    for _ in range(30):
        m_=(lo_+hi_)/2;z=-.012+m_*np.sin(a);q=V(m_*np.cos(a),1.190-.42*(z+.012),z)
        if torso(q[None])[0]<0:lo_=m_
        else:hi_=m_
    Pc.append(q)
Pc=np.array(Pc);Tc=np.roll(Pc,-1,0)-np.roll(Pc,1,0);Tc/=L(Tc)[:,None];Uc=np.tile(V(0,.92,.39),(40,1));Bc=np.cross(Tc,Uc);Bc/=L(Bc)[:,None];Uc=np.cross(Bc,Tc);fi=np.arange(8)/8*2*np.pi
Nc=Bc[:,None]*np.cos(fi)[None,:,None]+Uc[:,None]*np.sin(fi)[None,:,None];Vc=(Pc[:,None]+Bc[:,None]*(np.cos(fi)*.0045)[None,:,None]+Uc[:,None]*(np.sin(fi)*.0085)[None,:,None]).reshape(-1,3);Nc=Nc.reshape(-1,3)
Tt=[]
for a in range(40):
    for b in range(8):
        p0,p1,p2,p3=a*8+b,((a+1)%40)*8+b,((a+1)%40)*8+(b+1)%8,a*8+(b+1)%8;Tt+=[[p0,p1,p2],[p0,p2,p3]]
Tt=np.array(Tt)
if (np.cross(Vc[Tt[:,1]]-Vc[Tt[:,0]],Vc[Tt[:,2]]-Vc[Tt[:,0]])*Nc[Tt].mean(1)).sum()<0:Tt=Tt[:,::-1]
R.append((Vc,Tt,Nc,pesos(Vc,'torso'),5))
for s in(-1,1):
    pon(lambda p:pierna(p,s),(s*CX-.1,.36,-.09),(s*CX+.1,.605,.09),.006,700,'pierna',0,s)
    pon(lambda p:media(p,s),(s*CX-.07,.05,-.09),(s*CX+.07,.41,.08),.0055,800,'pierna',2,s)
    pon(lambda p:bota(p,s),(s*CX-.07,0,-.09),(s*CX+.08,.12,.16),.0042,1100,'pierna',3,s)
    pon(lambda p:suela(p,s),(s*CX-.07,-.006,-.09),(s*CX+.08,.025,.16),.004,420,'pierna',4,s)
    b=br(s,.30);pon(lambda p:brazo(p,s),(min(s*.15,s*.40),.68,-.06),(max(s*.15,s*.40),1.10,.06),.0055,640,'brazo',0,s)
base=list(R)
for s in(-1,1):
    lo=(min(s*.28,s*.43),.56,-.08);hi=(max(s*.28,s*.43),.78,.09);pon(lambda p:mano(p,s),lo,hi,.0032,900,'brazo',0,s)
cj=empaca(R);R=base
for s in(-1,1):
    lo=(min(s*.26,s*.45),.54,-.09);hi=(max(s*.26,s*.45),.80,.10);pon(lambda p:mano(p,s,.007),lo,hi,.0038,900,'brazo',6,s)
cp=empaca(R)
R=[];pon(camiseta,(-.36,.71,-.17),(.36,1.24,.17),.0055,6000,'torso',0,pl=pliegues)
v,t,n,W,_=R[0];z=n[t].mean(1)[:,2]>=0
P=[]
for k,m in enumerate((z,~z)):
    u,inv=np.unique(t[m],return_inverse=True);P.append((v[u],inv.reshape(-1,3),n[u],W[u],k))
cm=empaca(P)
uv=np.stack([np.where(cm[5]==0,(cm[0][:,0]+.34)/.68*.5,.5+(.34-cm[0][:,0])/.68*.5),(cm[0][:,1]-.73)/.48],1)
# ---- cabeza (origen = centro; en el hueso, a y +.135)
def cabeza(p):
    d=ell(p,(0,.030,-.018),(.088,.098,.104));d=su(d,ell(p,(0,-.022,.012),(.083,.082,.078)),.03);d=su(d,ell(p,(0,-.068,.016),(.060,.054,.064)),.035);d=su(d,ell(p,(0,-.103,.050),(.026,.021,.026)),.03)
    d=su(d,ell(p,(0,-.046,.088),(.0085,.017,.0135)),.012)
    for s in(-1,1):
        q=p-V(s*.090,-.034,-.012);c,e=np.cos(.35*s),np.sin(.35*s);q=np.stack([q[...,0]*c-q[...,2]*e,q[...,1],q[...,0]*e+q[...,2]*c],-1)
        o=ell(q,(0,0,0),(.0105,.036,.023));o=np.maximum(o,-ell(q,(s*.011,.004,.002),(.0085,.024,.013)));d=su(d,o,.006)
    return d
hv,ht,hn=malla(cabeza,(-.12,-.15,-.14),(.12,.15,.125),.0042,4200)
def craneo(p):
    d=ell(p,(0,.030,-.018),(.088,.098,.104));return su(d,ell(p,(0,-.022,.012),(.083,.082,.078)),.03)
def linea(x,z):  # altura del nacimiento del pelo
    a=np.arctan2(np.abs(x),z);return np.interp(a,[0,.5,.85,1.15,1.45,1.75,2.2,3.15],[.066,.064,.045,.000,.006,.008,-.050,-.066])
def casco(p):return np.maximum(craneo(p)-.0065,linea(p[...,0],p[...,2])-p[...,1])
cv,ct,cn=malla(casco,(-.13,-.10,-.15),(.13,.16,.12),.0055,1100)
def pelo(est,sem):
    rg=np.random.default_rng(sem);VV=[cv];NN=[cn];TT=[ct];CC=[np.full(len(cv),.62)];o=len(cv)
    cor=V(*est['coro']);N=est.get('n',150);i=np.arange(N*2);h=1-i/(N*2)*1.75;ph=i*2.39996
    D=np.stack([np.cos(ph)*np.sqrt(np.maximum(0,1-h*h)),h,np.sin(ph)*np.sqrt(np.maximum(0,1-h*h))],-1);c=V(0,.02,-.015)
    dn=0
    for k,d in enumerate(D):
        p=c+d*.11
        if p[1]<linea(p[0],p[2])+.006:continue
        def pega(p,hh):
            for _ in range(3):p=p-(craneo(p[None])[0]-hh)*grad(craneo,p[None])[0]
            return p
        p=pega(p,.006);fr=p[2]>.02 and p[1]>.03;g0=grad(craneo,p[None])[0]
        Lh=est['largo']*(1+.35*(rg.random()-.5))*(est.get('fr',1) if fr else est.get('lat',1) if p[1]<.05 else 1)
        m=9;ds=Lh/(m-1);Q=[p];H=[g0];vel=None;lev=est['alza']*(.6+.8*rg.random())*(est['lados'] if 'lados' in est and (p[1]<.07 or p[2]<-.075) else 1);jit=rg.normal(0,est.get('caos',.12),3);gi=(1 if rg.random()<.5 else -1)*(.7+.6*rg.random())
        for j in range(1,m):
            g=H[-1];f=Q[-1]-cor;f=f-(f@g)*g;f/=max(np.linalg.norm(f),1e-6)
            fl=f*est.get('radial',1)+V(*est['sesgo'])+jit;fl=fl-(fl@g)*g;fl/=max(np.linalg.norm(fl),1e-6)
            if 'rizo' in est:
                an=gi*est['rizo']*j;fl=fl*np.cos(an)+np.cross(g,fl)*np.sin(an)
            vel=fl if vel is None else vel*.45+fl*.55
            q=Q[-1]+vel*ds;s=j/(m-1)
            hh=.006+lev*(np.sin(s*np.pi*.62)**1.0 if est.get('suelta') else np.sin(s*np.pi))+.0035*s+(k%3)*.0016
            q=pega(q,hh)
            lim=est['tope'](q[0],q[2])+.008*rg.random()
            Q.append(q);H.append(grad(craneo,q[None])[0])
            if q[1]<lim:break
        Q=np.array(Q)
        if len(Q)<4:continue
        # remuestrea a 8 anillos
        L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];s=np.linspace(0,L_[-1],7);Q=np.stack([np.interp(s,L_,Q[:,a]) for a in range(3)],-1);H_=np.stack([np.interp(s,L_,np.array(H)[:,a]) for a in range(3)],-1)
        T_=np.gradient(Q,axis=0);T_/=np.linalg.norm(T_,axis=1)[:,None];B=np.cross(T_,H_);B/=np.maximum(np.linalg.norm(B,axis=1),1e-6)[:,None];U=np.cross(B,T_)
        u=np.linspace(0,1,7);w=est['ancho']*(.8+.5*rg.random())*np.array([.6,.95,1,.97,.82,.5,.03]);claro=rg.random()<.3
        a=np.arange(5)/5*2*np.pi;ring=Q[:,None]+B[:,None]*(np.cos(a)[None,:,None]*w[:,None,None])+U[:,None]*(np.sin(a)[None,:,None]*w[:,None,None]*(.8 if est.get('pelusa') else .42))
        nn=B[:,None]*(np.cos(a)[None,:,None]*.45)+U[:,None]*np.sin(a)[None,:,None]+H_[:,None]*(1.6 if est.get('pelusa') else .9);nn/=np.linalg.norm(nn,axis=-1,keepdims=True)
        col=.72+.30*u+(.42*np.exp(-((u-.45)/.17)**2) if claro else 0)+rg.normal(0,.035)
        if 'mecha' in est and p[2]>-.03 and p[1]>.055 and rg.random()<est['mecha']:col=1.60+.10*u
        tt=[]
        for r in range(6):
            for q in range(5):
                A_,B_=r*5+q,r*5+(q+1)%5;tt+=[[A_,A_+5,B_],[B_,A_+5,B_+5]]
        tt=np.array(tt);fv=ring.reshape(-1,3);fn=np.cross(fv[tt[:,1]]-fv[tt[:,0]],fv[tt[:,2]]-fv[tt[:,0]])
        if (fn*nn.reshape(-1,3)[tt].mean(1)).sum()<0:tt=tt[:,::-1]
        VV.append(fv);NN.append(nn.reshape(-1,3));TT.append(tt+o);CC.append(np.repeat(col,5));o+=35;dn+=1
    print(sem,'mechones',dn);return np.vstack(VV),np.vstack(TT),np.vstack(NN),np.concatenate(CC)
def tope(fl,hue=None):
    def f(x,z):
        a=np.arctan2(abs(x),z);y=np.interp(a,[0,.5,.8,1.05,1.35,1.75,2.2,3.15],[fl,fl+.002,fl-.004,-.014,.000,.004,-.058,-.082])
        if hue and abs(x-hue[0])<hue[1] and z>.03:y=max(y,hue[2])
        return y
    return f
EST={
'alejandro':dict(coro=(.035,.124,-.045),sesgo=(-.75,.22,.15),largo=.105,alza=.011,ancho=.0092,caos=.045,tope=tope(.050),n=300,lat=.45),
'rizos':dict(coro=(0,.13,-.05),sesgo=(0,-.25,.35),largo=.125,alza=.030,ancho=.0078,caos=.35,tope=tope(.027),n=300,rizo=.85,lat=.6,pelusa=1),
'cubero':dict(coro=(.050,.122,-.035),sesgo=(-.55,-.08,.35),largo=.150,alza=.022,ancho=.0140,caos=.15,tope=tope(.022),n=185,lat=.5),
'miguel':dict(coro=(0,.13,-.055),sesgo=(0,-.05,.12),largo=.155,alza=.010,ancho=.0135,caos=.07,tope=tope(.024,(-.020,.016,.070)),n=190),
'samuel':dict(coro=(.040,.128,-.045),sesgo=(-.75,.0,.30),largo=.135,alza=.021,ancho=.0140,caos=.17,tope=tope(.030),n=185,suelta=1,lat=.75),
'corto':dict(coro=(0,.12,-.06),sesgo=(.15,.25,.25),largo=.055,alza=.014,ancho=.0115,caos=.25,tope=tope(.05),n=130,suelta=1,lat=.7),
'lado':dict(coro=(-.035,.126,-.05),sesgo=(.9,.1,.15),largo=.12,alza=.018,ancho=.014,caos=.12,tope=tope(.040),n=130,suelta=1,lat=.6),
'flequi':dict(coro=(.01,.13,-.05),sesgo=(.25,-.1,.3),largo=.15,alza=.014,ancho=.0145,caos=.12,tope=tope(.022),n=130),
'oscar':dict(coro=(.035,.128,-.040),sesgo=(-.30,-.05,.25),largo=.132,alza=.022,ancho=.0112,caos=.20,tope=tope(.037),n=230,lat=.45,suelta=1),
'carlos':dict(coro=(0,-.3,.10),sesgo=(0,.45,-.20),radial=.25,largo=.050,alza=.019,ancho=.0085,caos=.16,tope=tope(.060),n=340,suelta=1,lat=.45,lados=.22),
'alex':dict(coro=(0,.130,-.040),sesgo=(0,-.10,.02),largo=.165,alza=.015,ancho=.0110,caos=.03,tope=tope(.045),n=290,lat=.32),
'martin':dict(coro=(0,.130,-.045),sesgo=(0,-.10,.03),largo=.135,alza=.012,ancho=.0095,caos=.07,tope=tope(.046),n=300,lat=.38),
# peinados de modelo-b.js: solo los cargan las paginas que los usan
'diego':dict(coro=(0,.13,-.045),sesgo=(0,-.20,.35),largo=.120,alza=.021,ancho=.0098,caos=.35,tope=tope(.036),n=245,rizo=.55,lat=.6,pelusa=1),
'ruben':dict(coro=(.018,.130,-.045),sesgo=(-.10,-.10,.10),largo=.140,alza=.014,ancho=.0105,caos=.10,tope=tope(.045),n=235,lat=.42),
'marcos':dict(coro=(.005,.130,-.040),sesgo=(0,-.10,.20),largo=.140,alza=.023,ancho=.0110,caos=.24,tope=tope(.034),n=225,rizo=.13,lat=.7,suelta=1,mecha=.16),
'marco':dict(coro=(0,.13,-.05),sesgo=(0,-.1,.25),largo=.030,alza=.004,ancho=.0075,caos=.14,tope=tope(.070),n=430,lat=.8),
'mateo':dict(coro=(.055,.118,-.020),sesgo=(-.85,.30,.10),largo=.110,alza=.020,ancho=.0108,caos=.08,tope=tope(.058),n=235,lat=.40,suelta=1),
'jaime':dict(coro=(-.030,.128,-.045),sesgo=(.45,-.10,.25),largo=.160,alza=.021,ancho=.0112,caos=.16,tope=tope(.036),n=225,lat=.62,suelta=1),
'mario':dict(coro=(0,.13,-.045),sesgo=(0,-.18,.30),largo=.105,alza=.022,ancho=.0105,caos=.30,tope=tope(.044),n=245,rizo=.50,lat=.55,pelusa=1),
'mingo':dict(coro=(0,.13,-.045),sesgo=(0,-.14,.28),largo=.165,alza=.030,ancho=.0115,caos=.34,tope=tope(.040),n=250,rizo=.42,lat=.75,suelta=1,pelusa=1),
}
OUT={}
b64=lambda a,t:base64.b64encode(np.ascontiguousarray(a).astype(t).tobytes()).decode()
def sal(k,v,t,n,**e):
    d=dict(p=b64(np.round(v*20000),'<i2'),n=b64(np.round(n*127),'i1'),i=b64(t,'<u2'));d.update(e);OUT[k]=d;print(k,len(v),len(t))
for k,m in(('cuerpo',cj),('cuerpoP',cp),('camiseta',cm)):
    e=dict(si=b64(m[3],'u1'),sw=b64(np.round(m[4]*255),'u1'),ao=b64(m[6]*255,'u1'))
    if k=='camiseta':e['uv']=b64(np.clip(uv,0,1)*65535,'<u2')
    else:e['pa']=b64(m[5],'u1')
    sal(k,m[0],m[1],m[2],**e)
sal('cabeza',hv,ht,hn,uv=b64(np.clip(np.stack([(hv[:,0]+.1)/.2,(hv[:,1]+.14)/.2],1),0,1)*65535,'<u2'))
for j,(k,e) in enumerate(EST.items()):
    v,t,n,c=pelo(e,11+j);sal('pelo_'+k,v,t,n,ao=b64(np.clip(c*150,0,255),'u1'))
B_={k:OUT.pop('pelo_'+k) for k in('diego','ruben','marcos','marco','mateo','jaime','mario','mingo')}
open('modelo.js','w').write('const MODELO='+json.dumps(OUT)+';');print(len(json.dumps(OUT))//1024,'KB')
open('modelo-b.js','w').write('Object.assign(MODELO,'+json.dumps({'pelo_'+k:v for k,v in B_.items()})+');');print('b',sum(len(json.dumps(v)) for v in B_.values())//1024,'KB')
