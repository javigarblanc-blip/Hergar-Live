import cv2,sys,numpy as np
# hoja de fotogramas ampliados con regla: rej.py salida esc x0 y0 x1 y1 t...
o,e,x0,y0,x1,y1=sys.argv[1],float(sys.argv[2]),*map(int,sys.argv[3:7]);R=[]
for t in map(float,sys.argv[7:]):
    i=int(round((t-1)*30))+1;im=cv2.imread(f'fr/{i:04d}.png')[y0:y1,x0:x1];im=cv2.resize(im,None,fx=e,fy=e,interpolation=cv2.INTER_CUBIC)
    for x in range((x0+49)//50*50,x1,50):
        X=int((x-x0)*e);cv2.line(im,(X,0),(X,im.shape[0]),(0,255,255) if x%100==0 else (160,160,160),1);cv2.putText(im,str(x),(X+2,14),0,.45,(0,255,255),1)
    for y in range((y0+24)//25*25,y1,25):
        Y=int((y-y0)*e);cv2.line(im,(0,Y),(im.shape[1],Y),(255,200,0) if y%50==0 else (130,130,130),1);cv2.putText(im,str(y),(2,Y-2),0,.45,(255,200,0),1)
    cv2.putText(im,f't={t}',(im.shape[1]-110,30),0,.8,(0,0,255),2);R.append(im)
cv2.imwrite(o,np.vstack(R))
