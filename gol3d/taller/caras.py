import cv2,numpy as np
# foto -> textura 768 que cubre x[-.1,.1], y[-.14,.06]; mascara: solo las facciones
def cara(f,mid,ojo,bar,half,corte,sal,piel_xy,nariz,formas):
    im=cv2.imread(f);im=cv2.resize(im,None,fx=5,fy=5,interpolation=cv2.INTER_LANCZOS4);im=cv2.bilateralFilter(im,11,38,7);bl=cv2.GaussianBlur(im,(0,0),3);im=cv2.addWeighted(im,1.55,bl,-.55,0)
    N=768;X,Y=np.meshgrid((np.arange(N)+.5)/N*.2-.1,.06-(np.arange(N)+.5)/N*.2)
    sy=(bar-ojo)/.108;py=ojo+(-.016-Y)*sy;mid=np.interp(py,*mid) if isinstance(mid,tuple) else mid;px=mid+X*half/.083
    w=cv2.remap(im,(px*5).astype('f4'),(py*5).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(float)
    sk=np.median(im[piel_xy[1]*5-12:piel_xy[1]*5+12,piel_xy[0]*5-12:piel_xy[0]*5+12].reshape(-1,3),0);print(f,'piel',sk[::-1])
    # quita la sombra lateral de la foto (la luz la pone el 3D), salvo nariz
    lab=cv2.cvtColor(np.clip(w,0,255).astype('u1'),cv2.COLOR_BGR2LAB).astype(float);l0=cv2.cvtColor(sk[None,None].astype('u1'),cv2.COLOR_BGR2LAB)[0,0].astype(float)
    r=w/np.maximum(sk,1);som=(w[...,2]>95)&(w[...,2]-w[...,0]>45)&(lab[...,0]<l0[0]-8)&(lab[...,0]>78)&(np.abs(px-nariz[0])>nariz[1])
    luz=(lab[...,0]>l0[0]+12)&(w[...,2]-w[...,0]>40)&(np.abs(px-nariz[0])>nariz[1])
    # no tocar ojos (iris) ni boca
    ex=((np.abs(py-ojo)<15)&(np.abs(np.abs(px-mid)-sal[0])<22))|((np.abs(py-sal[1])<9)&(np.abs(px-mid)<32))
    s=cv2.GaussianBlur(((som|luz)&~ex).astype('f4'),(0,0),1.6)[...,None];w=w*(1-s)+sk*s
    M=np.zeros((N,N),'u1')
    for p in formas:
        if len(p)==4:cv2.ellipse(M,(p[0],p[1]),(p[2],p[3]),0,0,360,255,-1)
        else:cv2.fillPoly(M,[np.array(p).reshape(-1,2)],255)
    m=cv2.GaussianBlur(M.astype('f4')/255,(0,0),5)[...,None]
    o=w*m+sk*(1-m);cv2.imwrite(f.replace('.png','_cara.jpg'),o,[1,90]);return o
a=cara('miguel.png',170,122,204,67,93,(34,165),(150,150),(169,15),[(200,285,98,82),(546,285,92,82),(95,200,120,158,180,148,250,172,345,225,330,255,240,225,100,225),(655,205,620,155,570,150,500,175,420,228,440,250,520,225,620,215),(396,392,62,62),(385,540,140,78)])
b=cara('samuel.png',160,140,240,71,111,(38,197),(190,165),(159,17),[(206,290,92,70),(560,290,92,70),(75,248,110,190,190,172,290,195,345,245,320,262,210,225,120,232),(425,250,480,205,560,175,630,180,690,232,650,240,560,222,450,258),(382,392,80,82),(394,542,152,76)])
c=cara('adrian.png',154,136,231,73,93,(37,182),(112,165),(154,15),[(227,296,98,78),(550,296,98,78),(95,225,150,188,250,188,345,222,350,262,100,262),(425,258,520,203,620,186,695,210,695,262,430,265),(392,404,62,46),(380,526,160,70)])
e=cara('cubero.png',([118,130,138,150,157],[129,128,121,122,131]),118,192,46.9,100,(26,163),(103,150),(119,13),[(214,294,90,74),(568,292,98,76),(70,196,150,200,250,232,300,268,280,290,180,256,70,236),(385,268,450,230,560,198,700,183,712,218,600,246,480,268,400,290),(375,450,66,50),(377,560,155,64)])
al=cara('alejandro.png',([127,175,219],[160,162,164]),127,218.7,70,93,(33,173),(140,190),(160,15),[(231,292,98,80),(537,292,98,80),(105,225,160,178,260,178,352,220,354,262,105,262),(430,260,520,200,620,170,668,203,668,262,430,264),(383,410,62,46),(393,508,166,86)])
cv2.imwrite('caras.png',np.hstack([a,b,c,e,al]))
