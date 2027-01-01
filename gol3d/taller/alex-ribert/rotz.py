import numpy as np
CX,CY=416,232;z=np.load('/home/claude/w/a7/rot.npz');T,R,c,f=z['T'],z['R'],z['c'],float(z['f'])
def g(t,x,y,h=0):
    i=int(np.argmin(abs(T-t)));M=R[i];d=M[2]+M[0]*(x-CX)/f-M[1]*(y-CY)/f;return c+(h-c[1])/d[1]*d
def ray(t,x,y):
    i=int(np.argmin(abs(T-t)));M=R[i];d=M[2]+M[0]*(x-CX)/f-M[1]*(y-CY)/f;return d/np.linalg.norm(d)
