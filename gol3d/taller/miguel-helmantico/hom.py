import cv2,numpy as np,glob
F=sorted(glob.glob('fr/*.png'));n=len(F);idx=list(range(0,n,2));T=1+np.arange(n)/30
o=cv2.SIFT_create(3000,contrastThreshold=.015);K=[]
for i in idx:
    g=cv2.imread(F[i],0);m=np.zeros_like(g);m[45:(232 if T[i]>7 else 200)]=255;K.append(o.detectAndCompute(g,m))
bf=cv2.BFMatcher()
def h(a,b):
    M=[m for m,q in bf.knnMatch(K[a][1],K[b][1],k=2) if m.distance<.72*q.distance]
    P=np.float32([K[a][0][m.queryIdx].pt for m in M]);Q=np.float32([K[b][0][m.trainIdx].pt for m in M]);H,k=cv2.findHomography(P,Q,cv2.RANSAC,1.0);return H,int(k.sum())
H=[np.eye(3)];mn=[]
for a in range(1,len(idx)):
    q,k=h(a,a-1);mn.append(k);H.append(H[-1]@q)
print('min inliers',min(mn),T[idx[int(np.argmin(mn))+1]],sorted(mn)[:8])
np.savez('h.npz',T=T[idx],H=np.array(H))
Ts=T[idx];H=np.array(H)
def panel(tr,ta,tb,W,Hh,dx,dy,o):
    r=int(np.argmin(abs(Ts-tr)));I=[]
    for a in range(len(Ts)):
        if ta<=Ts[a]<=tb:
            M=np.array([[1,0,dx],[0,1,dy],[0,0,1.]])@np.linalg.inv(H[r])@H[a];im=cv2.warpPerspective(cv2.imread(F[idx[a]]),np.diag([2,2,1.])@M,(W*2,Hh*2),flags=cv2.INTER_CUBIC);I.append(im)
    A=np.stack(I).astype('f4');A[A.sum(-1)==0]=np.nan;m=np.zeros(A.shape[1:],'f4')
    for x in range(0,W*2,100):m[:,x:x+100]=np.nan_to_num(np.nanmedian(A[:,:,x:x+100],0))
    cv2.imwrite(o,m)
panel(11,9.0,12.4,900,230,20,-120,'m11.png')
panel(8.5,7.4,9.6,1000,230,80,-120,'m85.png')
panel(5,3.4,6.6,1300,230,250,-120,'m5.png')
panel(2,1.0,3.2,1000,300,50,-120,'m2.png')
