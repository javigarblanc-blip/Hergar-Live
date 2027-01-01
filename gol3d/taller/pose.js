// ===== MOVIMIENTO =====
// interpolacion suave por claves [t, v1, v2…]
function kf(K,t){const n=K.length;if(t<=K[0][0])return K[0].slice(1);if(t>=K[n-1][0])return K[n-1].slice(1);let i=0;while(t>K[i+1][0])i++;const a=K[i],b=K[i+1],p=K[Math.max(0,i-1)],c=K[Math.min(n-1,i+2)],h=b[0]-a[0],u=(t-a[0])/h;
 return a.slice(1).map((_,q)=>{const j=q+1,s=(b[j]-a[j])/h,tan=(x,y,z)=>{const d1=(y[j]-x[j])/((y[0]-x[0])||1),d2=(z[j]-y[j])/((z[0]-y[0])||1);if(x===y)return d2;if(y===z)return d1;return d1*d2<=0?0:2*d1*d2/(d1+d2)},m0=tan(p,a,b),m1=tan(a,b,c),u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*a[j]+(u3-2*u2+u)*h*m0+(-2*u3+3*u2)*b[j]+(u3-u2)*h*m1})}
// orientación de cada jugador, sin giros bruscos
const RUM={};for(const k in J){const n=Math.round((T1-T0)/.02)+1,A=[];for(let i=0;i<n;i++){const a=rumbo(k,T0+i*.02);A.push(i?A[i-1]+Math.atan2(Math.sin(a-A[i-1]),Math.cos(a-A[i-1])):a)}RUM[k]=A.map((_,i)=>{let q=0,w=0;for(let d=-22;d<=22;d++){const g=Math.exp(-d*d/98),j=cl(i+d,0,n-1);q+=A[j]*g;w+=g}return q/w})}
const mirar=(k,t)=>{const A=RUM[k],u=cl((t-T0)/.02,0,A.length-1.001),i=u|0;return lerp(A[i],A[i+1],u-i)};
// zancadas: cada pie se clava en un punto del campo y no se mueve hasta el siguiente paso
const ZAN={},DZ=.01;
for(const k in J){const N=Math.round((T1-T0)/DZ)+1,X=[],F=new Float32Array(N),V_=new Float32Array(N);let f=0;for(let i=0;i<N;i++){const t=T0+i*DZ,p=pos(k,t),v=vel(k,t),s=Math.hypot(...v);X.push(p);V_[i]=s;if(i){f+=Math.hypot(p[0]-X[i-1][0],p[1]-X[i-1][1])/cl(.34+.19*s,.34,1.15)}F[i]=f}ZAN[k]={F,N,pie:new Map()}}
const fase=(k,t)=>{const Z=ZAN[k],u=cl((t-T0)/DZ,0,Z.N-1.001),i=u|0;return lerp(Z.F[i],Z.F[i+1],u-i)};
const ladoDe=ry=>[-Math.cos(ry),Math.sin(ry)]; // hacia su derecha
function clava(k,j,n){const Z=ZAN[k],id=j+2*n;if(Z.pie.has(id))return Z.pie.get(id);const c=2*n+j;let a=0,b=Z.N-1;while(b-a>1){const m=(a+b)>>1;Z.F[m]<c?a=m:b=m}const t=T0+(c<=0?0:c>=Z.F[Z.N-1]?Z.N-1:a)*DZ,p=pos(k,t),ry=mirar(k,t),L=ladoDe(ry),s=Math.hypot(...vel(k,t)),w=(j?-1:1)*(k=='K'?.19:lerp(.135,.07,paso(.5,3.5,s)));
 const r=[p[0]+L[0]*w+Math.sin(ry)*.03,p[1]+L[1]*w+Math.cos(ry)*.03,ry];Z.pie.set(id,r);return r}
function pisada(k,j,t,r,s){const ph=fase(k,t),n=Math.round((ph-j)/2),u=ph-2*n-j,q=lerp(.64,.42,r);
 if(Math.abs(u)<=q){const S=clava(k,j,n);return{p:[S[0],.08+.07*r*paso(q*.4,q,u),S[1]],y:S[2],pi:.75*r*paso(q*.25,q,u)-.3*r*paso(-q*.6,-q,u)}}
 const A_=u>q?clava(k,j,n):clava(k,j,n-1),B_=u>q?clava(k,j,n+1):clava(k,j,n),w=(u>q?u-q:u+2-q)/(2-2*q),e=w*w*(3-2*w),h=paso(.12,.7,s),d=Math.atan2(Math.sin(B_[2]-A_[2]),Math.cos(B_[2]-A_[2]));
 return{p:[lerp(A_[0],B_[0],e),.08+h*(.05+.34*r)*Math.pow(Math.sin(Math.PI*Math.pow(w,.82)),1.2)+.07*r*(1-w)*(1-w),lerp(A_[1],B_[1],e)],y:A_[2]+d*e,pi:h*lerp(.95*r+.15,-.3*r,paso(.15,.9,w))}}
// GOLPEOS copiados del vídeo. a = hacia donde va el balón, l = hacia su derecha, h = altura del tobillo
const GOL={G:{t:9.60,b:[9.05,10.5],d:[5.87-9.05,6.44-10.5],giro:0,pie:1,ini:-.60,fin:[.75,1.15],
 pg:[[-.34,-1.52,-.22,.10,.5],[-.22,-1.42,-.20,.30,1.1],[-.12,-1.13,-.20,.60,1.75],[-.055,-.68,-.17,.35,1.35],[0,-.215,-.035,.115,.72],[.055,.03,.03,.16,.62],[.13,.12,.07,.21,.25],[.24,.06,.06,.11,-.35],[.34,.03,.05,.082,0],[1.2,.03,.05,.08,0]],
 pa:[[-.34,-1.18,.05,.08,.25],[-.26,-1.02,.10,.20,.5],[-.17,-.42,.20,.20,-.25],[-.115,-.20,.225,.10,-.32],[-.07,-.19,.225,.08,0],[.14,-.19,.225,.08,0],[.34,-.19,.225,.09,.15],[1.2,-.20,.22,.08,0]],
 c:[[-.34,-1.33,-.10,.690],[-.22,-1.02,.0,.715],[-.12,-.68,.07,.700],[0,-.50,.10,.690],[.06,-.43,.10,.695],[.14,-.38,.10,.705],[.34,-.32,.10,.715],[1.2,-.20,.09,.745]],
 // pelvis: giro, inclinación lateral · tronco: inclinación, giro · cada brazo: adelante/atrás, separación, codo
 x:[[-.34,.05,0,.46,0],[-.22,.25,.03,.26,-.20],[-.12,.50,.10,.0,-.52],[-.05,.28,.15,.08,-.25],[0,0,.17,.20,.05],[.07,-.30,.15,.22,.28],[.16,-.42,.12,.06,.36],[.30,-.30,.08,-.10,.22],[.6,-.10,.02,.02,.05],[1.2,0,0,.05,0]],
 bd:[[-.34,.5,.25,-1.1],[-.22,-.3,.6,-.9],[-.12,-.85,1.05,-.5],[0,-.35,1.15,-.45],[.10,.45,1.05,-.5],[.25,.55,.95,-.8],[.6,.1,.45,-.7],[1.2,0,.15,-.4]],
 bi:[[-.34,-.7,.25,-1.2],[-.22,.2,.5,-.9],[-.12,.75,.85,-.6],[0,.35,1.05,-.5],[.10,-.55,1.10,-.35],[.25,-.60,1.0,-.45],[.6,-.2,.45,-.6],[1.2,0,.15,-.4]]},
S:{t:8.62,b:[8.05,6.35],d:[1,4.15],giro:.92,pie:0,ini:-.80,fin:[.40,1.0],
 pg:[[-.34,-.44,.03,.08,0],[-.22,-.56,.12,.17,.5],[-.12,-.64,.17,.27,.85],[-.05,-.42,.08,.17,.6],[0,-.20,0,.10,.35],[.06,.02,-.03,.13,.2],[.14,.10,-.05,.13,0],[.24,.06,-.05,.082,0],[.9,.06,-.05,.08,0]],
 pa:[[-.34,-.66,-.12,.08,0],[.34,-.66,-.12,.08,0],[.9,-.66,-.12,.08,0]],
 c:[[-.34,-.56,-.05,.72],[-.12,-.58,-.07,.69],[0,-.48,-.07,.68],[.14,-.38,-.07,.70],[.34,-.32,-.06,.73],[.9,-.30,-.05,.75]],
 x:[[-.34,0,0,.22,0],[-.12,-.22,-.10,.16,.22],[0,-.02,-.10,.24,0],[.10,.18,-.08,.22,-.15],[.34,.05,-.02,.15,0],[.9,0,0,.12,0]],
 bd:[[-.34,-.2,.7,-.5],[-.12,.35,1.25,-.35],[0,.1,1.2,-.4],[.12,-.3,1.0,-.5],[.5,0,.35,-.6],[.9,0,.2,-.5]],
 bi:[[-.34,.1,.5,-.9],[-.12,-.35,.85,-.8],[0,0,.9,-.8],[.12,.35,.8,-.7],[.5,0,.35,-.6],[.9,0,.2,-.5]]}};
// Miguel le pega con la derecha: mismo gesto, en espejo
{const o=GOL.G,m=K=>K.map(([t,a,l,...r])=>[t,a,-l,...r]);o.pie=0;o.pg=m(o.pg);o.pa=m(o.pa);o.c=m(o.c);o.x=o.x.map(([t,g,l,i,w])=>[t,-g,-l,i,-w]);[o.bd,o.bi]=[o.bi,o.bd]}
for(const k in GOL){const o=GOL[k],n=Math.hypot(...o.d);o.d=o.d.map(v=>v/n)}
// pierna con dos huesos: dado el tobillo, resuelve cadera y rodilla; la rodilla mira hacia delante
const q1=new THREE.Quaternion(),q2=new THREE.Quaternion(),q3=new THREE.Quaternion(),D_=new THREE.Vector3(),F_=new THREE.Vector3(),X_=new THREE.Vector3(),Y_=new THREE.Vector3(),Z_=new THREE.Vector3(),M_=new THREE.Matrix4(),EJX=new THREE.Vector3(1,0,0),EY=new THREE.Euler(0,0,0,'YXZ'),MU=.37,ES=.35;
function pierna(o,j,tob,yaw,pit){const[a,b]=o.pi[j],c=o.cu,g=o.g;D_.set(tob[0]-g.position.x,tob[1],tob[2]-g.position.z).applyAxisAngle(Y_.set(0,1,0),-o.ry).sub(c.position);q1.copy(c.quaternion).invert();D_.applyQuaternion(q1).sub(a.position);
 const fy=yaw-o.ry;F_.set(Math.sin(fy),0,Math.cos(fy)).applyQuaternion(q1);const l=cl(D_.length(),.22,MU+ES-.004);D_.normalize();Y_.copy(D_).negate();X_.crossVectors(Y_,F_);if(X_.lengthSq()<1e-4)X_.set(1,0,0);X_.normalize();Z_.crossVectors(X_,Y_);M_.makeBasis(X_,Y_,Z_);a.quaternion.setFromRotationMatrix(M_);
 const al=Math.acos(cl((MU*MU+l*l-ES*ES)/(2*MU*l),-1,1)),be=Math.PI-Math.acos(cl((MU*MU+ES*ES-l*l)/(2*MU*ES),-1,1));a.quaternion.multiply(q2.setFromAxisAngle(EJX,-al));b.quaternion.setFromAxisAngle(EJX,be);
 q3.copy(c.quaternion).multiply(a.quaternion).multiply(b.quaternion).invert();EY.set(pit,fy,0);o.pie[j].quaternion.copy(q3).multiply(q2.setFromEuler(EY))}
const giroCorto=x=>Math.atan2(Math.sin(x),Math.cos(x)),DT=new THREE.Vector3(GOL.G.d[0],0,GOL.G.d[1]);
function pose(t){const b=pos('B',t),em=paso(10.56,10.68,t)*(1-.75*paso(10.72,11.1,t));b[2]-=.42*em;bal.position.set(...b);
 {const P=fondoRed.geometry.attributes.position,Z=fondoRed.geometry.userData.z;for(let i=0;i<P.count;i++){const dx=P.getX(i)-b[0],dy=P.getY(i)-b[1];P.setZ(i,Z[i]-.5*em*Math.exp(-(dx*dx+dy*dy)*1.5))}P.needsUpdate=true}
 // el balón rueda en la dirección en la que va
 {const c=pos('B',t-.02),dx=b[0]-c[0],dz=b[2]-c[2];bal.rotation.set((b[2]+b[0]*.2)*9,0,-(b[0])*9)}
 for(const k in J){const o=J[k],p=pos(k,t),v=vel(k,t),s=Math.hypot(...v),r=paso(.5,4.2,s),ph=fase(k,t),G=GOL[k],dv=k=='K'?paso(9.99,10.28,t):0;
  let ry=mirar(k,t),px=p[0],pz=p[1];
  // postura de espera: atento, rodillas dobladas
  const al=(1-r)*(k=='K'?1:k=='G'?paso(7.6,8.3,t)*.95+.15:k=='W1'||k=='W2'?.25:.5),ci=Math.sin(t*3.1+k.charCodeAt(0)*2)*.008*(1-r),zan=Math.cos(Math.PI*(ph+.5));
  let hy=.772-.07*al-.018*r-.022*r*Math.cos(2*Math.PI*ph)+ci,pel=.15*r*zan,lad=-.05*r*Math.cos(Math.PI*ph),inc=.07+.36*al+.20*r,tw=-.30*(.25+.75*r)*zan;
  const pies=[0,1].map(j=>pisada(k,j,t,r,s)),brz=[0,1].map(j=>{const f=(j?1:-1)*zan;return[-f*(.18+.72*r)-.1*al,.16+.16*al-.04*r,-.42-.45*al-.95*r+.2*f*r]});
  if(G){const u=t-G.t,w=paso(G.ini,-.32,u)*(1-paso(G.fin[0],G.fin[1],u));if(w>0){const[dx,dz]=G.d,L=[-dz,dx],W_=(a,l)=>[G.b[0]+dx*a+L[0]*l,G.b[1]+dz*a+L[1]*l],c=kf(G.c,u),x=kf(G.x,u),h=W_(c[0],c[1]),rg=Math.atan2(dx,dz)+G.giro;
    ry+=giroCorto(rg-ry)*w;px=lerp(px,h[0],w);pz=lerp(pz,h[1],w);hy=lerp(hy,c[2],w);pel=lerp(pel,x[0],w);lad=lerp(lad,x[1],w);inc=lerp(inc,x[2],w);tw=lerp(tw,x[3],w);
    [[G.pie,G.pg],[1-G.pie,G.pa]].forEach(([j,K])=>{const e=kf(K,u),q=W_(e[0],e[1]),f=pies[j];f.p=[lerp(f.p[0],q[0],w),lerp(f.p[1],e[2],w),lerp(f.p[2],q[1],w)];f.y+=giroCorto(rg+(j==G.pie&&k=='S'?-.25:0)-f.y)*w;f.pi=lerp(f.pi,e[3],w)});
    [G.bd,G.bi].forEach((K,j)=>{const e=kf(K,u);brz[j]=brz[j].map((q,i)=>lerp(q,e[i],w))})}}
  // el portero: brazos por delante, se vence y se lanza a su derecha; el balón le pasa junto a los dedos
  if(k=='K'){const pr=paso(9.75,10.08,t)*(1-dv);hy=lerp(hy-.02-.10*pr,.17,dv)+.10*Math.sin(Math.PI*dv);inc=lerp(.52+.30*pr,.05,dv);ry=lerp(ry,1.105,paso(9.95,10.28,t));lad+=.18*pr;brz[0]=[lerp(-.75-.35*pr,.05,dv),lerp(.50,3.02,dv),lerp(-.70+.3*pr,-.05,dv)];brz[1]=[lerp(-.75-.35*pr,.10,dv),lerp(.50,3.22,dv),lerp(-.70+.3*pr,-.08,dv)];tw=.15*dv}
  o.ry=ry;o.g.position.set(px,0,pz);o.g.rotation.set(0,ry,0);o.cu.position.set(0,hy,0);o.cu.rotation.set(.25*inc,pel,lad+1.50*dv,'YXZ');
  o.tor.rotation.set(.35*inc,.4*tw,-.5*lad*(1-dv));o.pec.rotation.set(.40*inc,.6*tw,-.35*lad*(1-dv));
  // la mirada sigue al balón
  const ab=giroCorto(Math.atan2(b[0]-px,b[2]-pz)-ry-pel-tw),di=Math.hypot(b[0]-px,b[2]-pz);o.cab.rotation.set(cl(Math.atan2(1.3-b[1],di)*.62,0,.75)-.72*inc,cl(ab,-1.15,1.15)*.78*(1-.5*dv),0,'YXZ');
  brz.forEach((e,j)=>{const[a,c]=o.br[j];a.rotation.set(e[0],0,(j?1:-1)*e[1],'ZXY');c.rotation.set(e[2],(j?-1:1)*.35*Math.min(1,-e[2]),0)});
  pies.forEach((f,j)=>pierna(o,j,f.p,f.y,f.pi));
  if(dv>0)[[-.15,.12,.25],[-.55,-.12,.95]].forEach((e,j)=>{const[a,c]=o.pi[j],fk=paso(0,.42,dv);a.quaternion.slerp(q2.setFromEuler(EY.set(e[0],0,e[1])),fk);c.quaternion.slerp(q2.setFromEuler(EY.set(e[2],0,0)),fk);o.pie[j].quaternion.slerp(q2.setFromEuler(EY.set(.5,0,0)),fk)});
  if(o.et){o.et.position.set(px,2.0,pz);const e=C.position.distanceTo(o.et.position),z=cl(e*.092,.55,3);o.et.scale.set(z*1.5,z*.375,1);o.et.position.y=1.70+z*.22}
 }}
