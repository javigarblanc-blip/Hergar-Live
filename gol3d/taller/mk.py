import json,numpy as np
from scipy.interpolate import UnivariateSpline,PchipInterpolator
p=json.load(open('pos.json'))
T=np.round(np.arange(4.5,11.61,.1),2)
p['G']=[q for q in p['G'] if q[0]<8.5]+[[8.69,9.86,12.95],[8.99,9.80,12.65],[9.26,9.72,11.72],[9.45,9.47,11.10],[9.6,9.33,10.87],[9.9,9.26,10.76],[10.3,9.2,10.7],[11.6,9.05,10.55]]
p['S']=[q for q in p['S'] if q[0]<8.0 or q[0]>10]+[[8.2,7.35,5.62],[8.4,7.82,5.76],[8.62,8.02,5.92],[8.99,8.40,5.97],[9.28,9.05,6.02],[9.58,9.85,6.2],[9.87,10.65,6.5]];p['S'].sort()
p['G']=[[4.5,-1,24.5],[5.6,1.6,20.4],[6.5,4,17.2]]+p['G']
def sm(k,s):
    a=np.array(p[k]);e=a[-1].copy()
    if e[0]<11.6: e[0]=11.6;a=np.vstack([a,e])
    return [UnivariateSpline(a[:,0],a[:,i],s=s*len(a),k=3)(T) for i in(1,2)]
o={k:np.array(sm(k,.06 if k!='K' else .1)) for k in 'SMRLKG'}
for k in('W1','W2'):o[k]=np.array(sm(k,.12))
k=o['K'];dv=np.clip((T-9.95)/.45,0,1);k[0]=np.where(T>9.9,PchipInterpolator([9.8,10.05,10.3,11.6],[3.12,3.10,2.90,2.90])(np.maximum(T,9.8)),k[0]);k[1]=np.where(T>9.9,PchipInterpolator([9.8,10.05,10.3,11.6],[1.85,1.80,1.62,1.62])(np.maximum(T,9.8)),k[1])
ks=list(o)
for _ in range(30):
    for i,a in enumerate(ks):
        for b in ks[i+1:]:
            d=o[b]-o[a];n=np.maximum(np.hypot(*d),1e-3);h=np.maximum(.8-n,0)/2*d/n
            o[a]=o[a]-h;o[b]=o[b]+h
for a in ks:o[a]=np.array([np.convolve(np.pad(r,2,mode='edge'),[.1,.2,.4,.2,.1],'valid') for r in o[a]])
# balon: mientras lo lleva Samuel, medido pero no a mas de 0.75 m de el
b=[r for r in p['b'] if r[0]<8.5]+[[8.62,8.05,6.35],[8.99,8.55,8.42],[9.28,8.86,9.68]]
bt=[r[0] for r in b]+[9.60,9.87,10.25,10.48,10.64,10.85,11.6]
bx=[r[1] for r in b]+[9.05,5.87,2.32,.1,-1.40,-1.32,-1.25];bz=[r[2] for r in b]+[10.5,6.44,2.48,0,-1.72,-1.56,-1.42]
by=[.11]*len(b)+[.11,.11,.20,.17,.24,.11,.11]
B=np.array([PchipInterpolator(bt,q)(T) for q in(bx,by,bz)])
for i,t in enumerate(T):
    if t<8.0:
        d=B[[0,2],i]-o['S'][:,i];n=np.hypot(*d);m=np.clip(n,.4,.7);B[[0,2],i]=o['S'][:,i]+d/max(n,.01)*m
# separa balon de defensas en el tiro
for k_ in 'MRL':
    print(k_,min((round(float(np.hypot(*(B[[0,2],i]-o[k_][:,i]))),2),t) for i,t in enumerate(T) if t>9.4))
print('G',[(t,round(float(np.hypot(*(B[[0,2],i]-o['G'][:,i]))),2)) for i,t in enumerate(T) if 9.2<t<9.7])
D={k:[[round(float(x),2),round(float(z),2)] for x,z in o[k].T] for k in o};D['B']=[[round(float(x),2) for x in r] for r in B.T]
open('data.js','w').write('const DATOS='+json.dumps(D,separators=(',',':'))+';')
