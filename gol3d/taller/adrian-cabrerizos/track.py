import cv2,numpy as np,glob,json
exec(open('cam.py').read().split("# homografias")[0]); 
src=open('cam.py').read();exec(src[src.index("def rot("):src.index("TT=list(O)")])
v=np.load('cam.npy');c=v[:3];TT=[2.3,3.5,4.5,5.5,6.5,7.5,8.5,9.2];Q=[v[3+4*i:7+4*i] for i in range(8)]
z=np.load('h.npz');Ts,H=z['T'],z['H'];iA=[int(np.argmin(abs(Ts-t))) for t in TT]
def g(t,x,y,h=0):
    i=int(np.argmin(abs(Ts-t)));r=[];w=[]
    k=np.searchsorted(TT,t);ks=[max(0,k-1),min(7,k)]
    for j in ks:
        M=np.linalg.inv(H[iA[j]])@H[i];p=M@[x,y,1];p=p[:2]/p[2];r.append(suelo(c,Q[j],p[0],p[1],h));w.append(1/(abs(t-TT[j])+.05))
    return (np.array(r)*np.array(w)[:,None]).sum(0)/sum(w)
def inv(t,X):
    i=int(np.argmin(abs(Ts-t)));j=int(np.argmin(abs(np.array(TT)-t)));p=proj(c,Q[j],X);M=np.linalg.inv(H[i])@H[iA[j]];p=M@[*p,1];return p[:2]/p[2]
if __name__=='__main__':
    for t,x,y,n in((4.5,545,422,'A1'),(6.5,100,421,'A1'),(3.5,655,456,'A1'),(5.5,1001,375,'L'),(6.5,1007,391,'R'),(7.5,1172,484,'P2')):
        print(n,t,g(t,x,y).round(1))
    # fondo estabilizado alrededor de cada instante
    ref=iA[6];out=[]
    W2=2600;S=np.array([[1,0,1250],[0,1,60],[0,0,1.]])
    ims=[];sel=list(range(0,len(Ts),2))
    for a in sel:
        M=S@np.linalg.inv(H[ref])@H[a];im=cv2.imread(F[a*2]);ims.append(cv2.warpPerspective(im,M,(W2,800),borderValue=(0,0,0)))
    A_=np.stack(ims);A_=A_[:,250:640];nz=A_.sum(-1)>0
    B=np.zeros(A_.shape[1:],'f4')
    Am=np.where(nz[...,None],A_,np.nan).astype('f4')
    for x in range(0,W2,100):B[:,x:x+100]=np.nan_to_num(np.nanmedian(Am[:,:,x:x+100],0))
    cv2.imwrite('fondo.png',B)
    R=[]
    for k,a in enumerate(sel):
        t=Ts[a];im=A_[k].astype('f4');d=np.abs(im-B).max(-1)*nz[k];d=cv2.GaussianBlur(d,(0,0),1);m=(d>26).astype('u1');m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,5)));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2)))
        nn,lb,st,ce=cv2.connectedComponentsWithStats(m);hs=cv2.cvtColor(im.astype('u1'),cv2.COLOR_BGR2HSV);M=np.linalg.inv(S@np.linalg.inv(H[ref])@H[a])
        for j in range(1,nn):
            x,y,w,h,ar=st[j]
            if h<26 or ar<160 or h>130:continue
            mm=lb==j;red=(((hs[...,0]<8)|(hs[...,0]>170))&(hs[...,1]>120)&mm).sum()/ar
            ys,xs=np.where(mm);yb=ys.max();fx=xs[ys>yb-8].mean();p=M@[fx,yb+250,1];p=p[:2]/p[2];G=g(t,*p);R.append([round(float(t),3),round(float(G[0]),2),round(float(G[2]),2),round(float(red),2),int(w),int(h),round(float(p[0])),round(float(p[1]))])
    json.dump(R,open('det.json','w'));print(len(R))
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
    fig,ax=plt.subplots(1,2,figsize=(20,11));R=np.array(R)
    for q,(nm,sel) in enumerate((('rojo',R[:,3]>.3),('resto',R[:,3]<=.3))):
        s=ax[q].scatter(R[sel,1],R[sel,2],c=R[sel,0],cmap='turbo',s=14);ax[q].set_title(nm);ax[q].set_xlim(-32,24);ax[q].set_ylim(-3,34);ax[q].grid();plt.colorbar(s,ax=ax[q])
        ax[q].plot([-20.16,-20.16,20.16,20.16],[0,16.5,16.5,0],'k');ax[q].plot([-9.16,-9.16,9.16,9.16],[0,5.5,5.5,0],'k');ax[q].plot([-3.66,3.66],[0,0],'r',lw=4)
    plt.tight_layout();plt.savefig('tr.png',dpi=60)
