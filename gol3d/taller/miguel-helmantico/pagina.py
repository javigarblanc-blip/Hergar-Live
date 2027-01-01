import base64,cv2,os,shutil,re
s=open('/home/claude/hergar-live/gol3d/2026-12-19-adrian/index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
cut('const DATOS=','\n',open('a3/data.js').read())
r('T0=2,T1=10.3','T0=1.2,T1=12.4');r('min="2" max="10.3" step="0.01" value="2"','min="1.2" max="12.4" step="0.01" value="1.2"')
# CAMPO mas largo: hasta pasado el medio campo
r("// CAMPO: 70 x 62 m (x -35..35, z -10..52)","// CAMPO: 70 x 76 m (x -35..35, z -10..66)")
r("lienzo(2100,1860,g=>{","lienzo(2100,2280,g=>{");r("g.fillRect(0,0,2100,1860)","g.fillRect(0,0,2100,2280)");r("for(let z=0;z<52;z+=5.5)","for(let z=0;z<66;z+=5.5)");r("i<420","i<500");r("Y=az()*1860,q=60","Y=az()*2280,q=60")
r("'#3b8a37':'#55a349'","'#3d8639':'#4b9642'")
r("r(-13,0,13,12.6);g.beginPath();g.moveTo(px(-32),pz(26));g.lineTo(px(32),pz(26));g.stroke();","for(const x of[-21.5,21.5]){g.beginPath();g.moveTo(px(x),pz(0));g.lineTo(px(x),pz(64));g.stroke()}g.lineWidth=9;for(const x of[-31,21.5]){g.beginPath();g.moveTo(px(x),pz(32));g.lineTo(px(x+9.5),pz(32));g.stroke()}")
r("r(-32,0,32,60);","r(-31,0,31,70);g.beginPath();g.moveTo(px(-31),pz(44.5));g.lineTo(px(31),pz(44.5));g.stroke();g.beginPath();g.arc(px(0),pz(44.5),9.15*E,0,7);g.stroke();")
r("new THREE.PlaneGeometry(70,62),msu);suelo.rotation.x=-Math.PI/2;suelo.position.z=21","new THREE.PlaneGeometry(70,76),msu);suelo.rotation.x=-Math.PI/2;suelo.position.z=28")
# equipaciones: Hergar de blanco, rivales verde lima, portero de negro
cut("const EQ=","\n","const EQ={H:{c:'#f6f6f4',s:'120,135,165',p:'#f3f3f1',m:'#f4f4f2',b:'#f0506e',u:'#d93a58',r:'#e9e9ea',n:'#1b1a1f'},V:{c:'#9be31c',s:'30,90,0',p:'#8fd816',m:'#93dc18',b:'#26272b',u:'#35323a',r:'#8ad014',n:'#1c2a12'},P:{c:'#24262d',s:'0,0,0',p:'#1f2127',m:'#1b1c21',b:'#3a3d44',u:'#35323a',r:'#15161a',n:'#ffffff'}};")
cut("   if(e=='V'){g.fillStyle='#2443a0'","\n","")
cut("const J={S:","\nconst bt=","""const J={M:jugador('M','H',6,'Miguel','miguel','#3c2822','#f4ad7f',CARA_G),O:jugador('O','H',14,'Óscar','oscar','#a07a4c',PIEL_O,CARA_O),C:jugador('C','H',17,'Cubero','cubero','#3f2d28',PIEL_C,CARA_C),R:jugador('R','H',15,'Carlos','carlos','#3a2c26',PIEL_R,CARA_R),X:jugador('X','H',7,'Alex','alex','#b47a40',PIEL_X,CARA_X),T:jugador('T','H',9,'Martín','martin','#54382a',PIEL_T,CARA_T),A:jugador('A','H',3,'Alejandro','alejandro','#7a4f2c',PIEL_A,CARA_A),K:jugador('K','P','','','corto','#2a1d17','#c98a60',0,'#3c2415'),
r17:jugador('r17','V',17,'','corto','#241b19','#eaa97c',0,'#4a2a14'),r9:jugador('r9','V',9,'','lado','#2a1f1b','#dfa074',0,'#3c2415'),r10:jugador('r10','V',10,'','flequi','#1f1815','#e6a173',0,'#3c2415'),r5:jugador('r5','V',5,'','lado','#3a271c','#f0b48a',0,'#5a3b1c'),r4:jugador('r4','V',4,'','corto','#4a3222','#f0b48a',0,'#5a3b1c'),rf:jugador('rf','V',8,'','flequi','#2c211d','#eaa97c',0,'#4a2a14')};""")
# ENTORNO: talud de arena tras la porteria, muro escalonado a la derecha, porterias de futbol 7, banquillos y focos
cut("// paseo, vallas de publicidad","// seto y arboles","""const ruido=(w,h,c,f)=>lienzo(w,h,g=>{g.fillStyle=c;g.fillRect(0,0,w,h);f(g)});
const aren=ruido(1024,512,'#c9a57c',g=>{for(let i=0;i<260;i++){const X=az()*1024,Y=az()*512,q=30+az()*90,d=g.createRadialGradient(X,Y,0,X,Y,q);d.addColorStop(0,az()>.5?'rgba(236,206,164,.35)':'rgba(140,104,70,.28)');d.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=d;g.fillRect(X-q,Y-q,2*q,2*q)}
 for(let i=0;i<520;i++){const X=az()*1024,Y=az()*512,l=5+az()*15;g.fillStyle=`rgba(${az()>.4?'116,104,62':'92,70,50'},${.45+az()*.4})`;g.beginPath();g.ellipse(X,Y,l,l*.3,(az()-.5)*.5,0,7);g.fill()}});aren.wrapS=aren.wrapT=THREE.RepeatWrapping;aren.repeat.set(3,1);
{const g=new THREE.PlaneGeometry(110,26,70,16),P=g.attributes.position;for(let i=0;i<P.count;i++){const x=P.getX(i)-4,v=P.getY(i)+13,al=lerp(1,.18,paso(14,34,x)),h=(7.6*paso(0,19,v)+.5*Math.sin(x*.5+v*.7)*paso(1,6,v)+.35*Math.sin(x*1.3)*paso(1,5,v))*al;P.setXYZ(i,x,h-.02,-6.6-v)}g.computeVertexNormals();S.add(new THREE.Mesh(g,new THREE.MeshLambertMaterial({map:aren})))}
// muro: bloques que bajan por el lateral y cierran arriba el talud
{const mu=ruido(256,256,'#7c6e69',g=>{for(let y=0;y<256;y+=16){g.fillStyle='rgba(50,40,38,.35)';g.fillRect(0,y,256,1.5);for(let x=(y/16%2)*16;x<256;x+=32){g.fillRect(x,y,1.5,16);if(az()>.6){g.fillStyle=`rgba(${az()>.5?'255,235,220':'30,20,20'},.07)`;g.fillRect(x,y,32,16);g.fillStyle='rgba(50,40,38,.35)'}}}});mu.wrapS=mu.wrapT=THREE.RepeatWrapping;mu.repeat.set(2,1.5);const ml=new THREE.MeshLambertMaterial({map:mu}),al=new THREE.MeshLambertMaterial({color:col('#6d605c')});
 for(let i=0;i<15;i++){const h=7.4-i*.34;caja(43,h/2,-24+i*6.5,.5,h,6.5,ml);caja(43,h+.06,-24+i*6.5,.62,.14,6.5,al)}for(let i=0;i<12;i++){const h=3-(i>8?(i-8)*.35:0);caja(39.5-i*7,6.9+h/2-.6,-27.5,7,h,.5,ml)}}
// barandilla alrededor del campo y postes altos tras la porteria
{const b=mat('#8a6a58');for(let i=-16;i<=17;i++)S.add(cil(.035,1.1,b,i*2.3,.55,-3.6,6));const q=cil(.035,80,b,0,1.1,-3.6,6);q.rotation.z=Math.PI/2;S.add(q);for(let i=0;i<24;i++)S.add(cil(.035,1.1,b,35.4,.55,-3.6+i*2.9,6));const p=cil(.035,68,b,35.4,1.1,30,6);p.rotation.x=Math.PI/2;S.add(p)}
for(let i=-5;i<=3;i++)S.add(cil(.05,8,mat('#8f8a86'),i*5.6+1.5,4,-4.3,8));
const malla=red.clone();malla.needsUpdate=true;malla.wrapS=malla.wrapT=THREE.RepeatWrapping;malla.repeat.set(26,4);const mv=new THREE.Mesh(new THREE.PlaneGeometry(45,7.6),new THREE.MeshBasicMaterial({map:malla,transparent:true,opacity:.10,side:2,depthWrite:false}));mv.position.set(-4.1,4.2,-4.3);S.add(mv);
// porterias pequeñas apoyadas en la banda y detras
{const p7=(x,z,a)=>{const G=new THREE.Group(),m=mat('#eceeee');G.add(cil(.05,2,m,-2.9,1,0,10),cil(.05,2,m,2.9,1,0,10));const t=cil(.05,5.9,m,0,2,0,10);t.rotation.z=Math.PI/2;G.add(t);for(const s of[-2.9,2.9]){const c=cil(.035,2.3,m,s,1,-.62,8);c.rotation.x=.55;G.add(c)}const tx=red.clone();tx.needsUpdate=true;tx.wrapS=tx.wrapT=THREE.RepeatWrapping;tx.repeat.set(4,1.5);const n=new THREE.Mesh(new THREE.PlaneGeometry(5.8,2.25),new THREE.MeshBasicMaterial({map:tx,transparent:true,opacity:.45,side:2,depthWrite:false}));n.position.set(0,1,-.62);n.rotation.x=.55;G.add(n);G.position.set(x,0,z);G.rotation.y=a;S.add(G)};
 p7(13.5,-2.6,0);p7(33.6,16,-Math.PI/2);p7(33.6,50,-Math.PI/2);
 // caseta gris y banquillos con gente sentada
 caja(22,1.2,-5.2,3.4,2.4,1.2,liso('#aeb0b4'));for(let i=0;i<7;i++)caja(20.6+i*.47,1.2,-4.58,.05,2.3,.05,liso('#8d9095'));
 const cr=new THREE.MeshLambertMaterial({color:col('#dfe8ea'),transparent:true,opacity:.55,side:2});for(const z of[30,43]){caja(35.0,1.05,z,.06,2.1,5,cr);caja(34.3,2.1,z,1.5,.06,5,cr);for(const e of[-2.5,2.5])caja(34.3,1.05,z+e,1.5,2.1,.05,cr);caja(34.6,.42,z,.5,.08,4.8,liso('#2f55a0'));
  for(let i=0;i<6;i++){const zz=z-2+i*.8,c=['#5b2340','#2b3a63','#7a2747','#2c2f3a'][(i+(z>35?1:0))%4];const b=cil(.17,.55,mat(c),34.6,.75,zz,10),h=new THREE.Mesh(new THREE.SphereGeometry(.12,14,10),mat('#e0a57c'));h.position.set(34.58,1.17,zz);const k=new THREE.Mesh(new THREE.SphereGeometry(.128,14,8,0,6.3,0,1.5),mat('#2b201c'));k.position.copy(h.position);S.add(b,h,k)}}}
// torres de luz
for(const[x,z]of[[37.5,8],[37.5,34],[37.5,58],[-37,8],[-37,58]]){const m=mat('#7f8489');S.add(cil(.13,14,m,x,7,z,10));for(const d of[-1.1,-.35,.4,1.15])for(const y of[13.7,14.3])entinta(caja(x,y,z+d,.35,.42,.6,mat('#d9dee2')))}
""")
r("for(let i=0;i<15;i++)mata(-44+i*2.3,1.1,-11-az(),1.5,1.35,46,ver[i%3],.85);","")
cut(" for(const[x,z,k]of[[-14,-16,1.15]","{const H=cil("," for(const[x,z,k]of[[4.5,-14,.62],[9.5,-15,.85],[14,-18,.5],[-42,20,1.2],[-43,36,1],[-41,52,1.25],[-26,74,1.2],[-8,76,1.3],[12,75,1.1],[28,74,1.3]])")
r("const H=cil(.16*k,3*k,tro,x,1.5*k,z,8);H.castShadow=false;S.add(H);mata(x,4.6*k,z,","const y0=z<0?7.6*paso(0,19,-6.6-z):0,H=cil(.16*k,3*k,tro,x,y0+1.5*k,z,8);H.castShadow=false;S.add(H);mata(x,y0+4.6*k-(z<0?1.1*k:0),z,")
r("gris,34.5,.52,-6+i*4","gris,-33,.52,-4+i*5.5");r("cil(.035,54,gris,34.5,1.05,20)","cil(.05,74,gris,-33,1.05,32)")
r("col('#a9aa9c')","col('#8f8a72')")
# GOLPEOS
cut("// el tiro de Alejandro","\nfor(const k in GOL){const o=GOL[k],n=","""// Miguel: casi parado tras el recorte, poca carrera. Cubero y Oscar, de interior
GOL.M=Object.assign({},GOL.G,{t:10.2,b:[-6.05,12.3],d:[2.9,-12.35],ini:-.46,fin:[.5,.95]});for(const q of['pg','pa','c']){const a0=kf(GOL.G[q],0)[0];GOL.M[q]=GOL.G[q].map(e=>{e=[...e];if(e[0]<0)e[1]=a0+(e[1]-a0)*.62;return e})}
GOL.C=Object.assign({},GOL.S,{t:7.55,b:[2.5,22.8],d:[-8.45,-5.2],giro:.30,ini:-.6,pase:1});GOL.O=Object.assign({},GOL.S,{t:5.0,b:[-6.0,30.8],d:[11,-5.8],giro:-.30,ini:-.5,pase:-1});{const o=GOL.O,S_=GOL.S,m=K=>K.map(([t,a,l,...r])=>[t,a,-l,...r]);o.pie=1;o.pg=m(S_.pg);o.pa=m(S_.pa);o.c=m(S_.c);o.x=S_.x.map(([t,g,l,i,w])=>[t,-g,-l,i,-w]);o.bd=S_.bi;o.bi=S_.bd}delete GOL.G;delete GOL.S;""")
r("DT=new THREE.Vector3(GOL.G.d[0],0,GOL.G.d[1])","DT=new THREE.Vector3(GOL.M.d[0],0,GOL.M.d[1])")
r("(j==G.pie&&k=='S'?-.25:0)","(j==G.pie&&G.pase?-.25*G.pase:0)")
r("paso(9.38,9.48,t)*(1-.75*paso(9.55,9.95,t))","paso(11.27,11.37,t)*(1-.75*paso(11.45,11.9,t))")
# PORTERO: se abre hacia su derecha y acaba sentado con la pierna estirada
r("d1=k=='K'?paso(6.70,6.98,t)*(1-paso(8.0,8.45,t)):0,d2=k=='K'?paso(9.06,9.36,t):0,dv=Math.max(d1,d2),agach=k=='K'?paso(8.0,8.4,t)*(1-paso(9.0,9.2,t)):0;","dv=k=='K'?paso(10.55,11.0,t):0;")
r("k=='M'||k=='C'?.35:.5",".45")
cut("  if(k=='K'){const pr=","\n","  if(k=='K'){const pr=paso(8.6,9.4,t)*(1-dv);hy=lerp(hy-.02-.13*pr,.15,dv);inc=lerp(.45+.1*pr,.30,dv);ry=lerp(ry,-.42,dv);lad-=.10*pr;brz[0]=[lerp(-.75-.3*pr,-.25,dv),lerp(.55+.2*pr,1.25,paso(0,.5,dv))-.35*paso(11.1,11.7,t),lerp(-.7,-.12,dv)];brz[1]=[lerp(-.75-.3*pr,.25,dv),lerp(.55+.2*pr,.85,dv),lerp(-.7,-.45,dv)];tw=-.15*dv}")
r("lad-1.42*dv","lad+.42*dv*(1-.6*paso(11.2,11.9,t))")
cut("  if(dv>0)(d1>d2?","=>{const[a,c]=o.pi[j],fk=","  if(dv>0)[[-.28,-1.62,.06],[-.75,.62,1.75]].forEach((e,j)")
# CAMARAS
cut("const FOCO=","\n","const FOCO={heroe:'M',lado:'M',cerca:'O',robo:'M'},CAMS={tele:['📺 Modo tele','El gol contado con varias cámaras. Solo hay que mirar.'],grada:['Desde la grada','Arrastra para girar alrededor de la jugada. Con dos dedos, acercas o alejas.'],M:['Ojos de Miguel','Lo que ve Miguel. Arrastra para mirar a los lados; al soltar, vuelve al balón.'],C:['Ojos de Cubero','Lo que ve Cubero. Arrastra para mirar a los lados; al soltar, vuelve al balón.'],K:['Ojos del portero','Lo que ve el portero. Arrastra para mirar a los lados; al soltar, vuelve al balón.'],B:['Tras el balón','La cámara persigue al balón. Arrastra para girar.'],robo:['Cerca de Miguel',''],heroe:['El recorte de Miguel',''],lado:['El tiro de Miguel',''],cerca:['Cerca de Óscar',''],red:['Desde la portería',''],salva:['Junto al portero',''],banda:['Alejandro lo ve así','']};")
cut("const TELE=","\n","const TELE=[['robo',1.2,3.3,.8],['grada',3.0,4.75,1],['cerca',4.5,5.5,.55],['grada',5.3,7.35,1],['B',7.2,8.45,.55],['heroe',8.3,10.5,.55],['red',10.05,11.9,.42],['lado',9.6,10.75,.27],['salva',10.1,11.8,.38],['banda',9.9,11.9,.5],['grada',8.2,12.4,.8]];")
s=s.replace("az0=.72","az0=-.80");r("az0-.72","az0+.80")
s=s.replace("['heroe','cerca','red','lado','salva']","['heroe','cerca','red','lado','salva','robo','banda']")
r("if(k=='grada'){const G=pos('G',t),b=pos('B',t);v3.set(lerp(b[0],G[0],.3),.6,lerp(b[2],Math.min(G[1],b[2]),.45)-.8)","if(k=='grada'){const G=pos('M',t),b=pos('B',t);v3.set(lerp(b[0],G[0],.4),.6,lerp(b[2],G[1],.45)-.5)")
cut(" else if(k=='heroe'){"," else if(k=='lado'){"," else if(k=='heroe'){const p=J.M.g.position,u=paso(9.5,10.1,t);v3.set(lerp(p.x,GOL.M.b[0],.3*u),.66,lerp(p.z,GOL.M.b[1],.3*u));mira.lerp(v3,corte?1:1-Math.exp(-dt*8));C.position.set(-9.9,1.0,lerp(15.2,14.3,paso(8.4,9.6,t)));C.lookAt(mira);fov=as<1?56:44}\n else if(k=='robo'){const p=J.M.g.position,b=pos('B',t),q=.3*(1-paso(1.2,3.5,Math.hypot(b[0]-p.x,b[2]-p.z)));v3.set(lerp(p.x,b[0],q),.75,lerp(p.z,b[2],q));mira.lerp(v3,corte?1:1-Math.exp(-dt*7));C.position.set(mira.x+1.6,1.1,mira.z-3.3);C.lookAt(mira);fov=as<1?58:46}\n else if(k=='banda'){const b=pos('B',t),p=J.A.g.position;v2_.set(-4.5-p.x,0,7-p.z).normalize();C.position.set(p.x-v2_.x*2.5-v2_.z*.55,1.5,p.z-v2_.z*2.5+v2_.x*.55);mira.lerp(v3.set(lerp(p.x+v2_.x*12,b[0],.3),1.15,lerp(p.z+v2_.z*12,b[2],.3)),corte?1:1-Math.exp(-dt*5));C.lookAt(mira);fov=as<1?50:40}\n else if(k=='salva'){const b=pos('B',t);mira.lerp(v3.set(lerp(-2.6,b[0],.35),.55,lerp(3.6,b[2],.12)),corte?1:1-Math.exp(-dt*9));C.position.set(-.6,1.15,8.9);C.lookAt(mira);fov=as<1?64:50}\n")
r("const p=J.G.g.position;v3.set(p.x+DT.x*.30","const p=J.M.g.position;v3.set(p.x+DT.x*.30")
r("C.position.set(mira.x-DT.z*2.7-DT.x*.25,.80,mira.z+DT.x*2.7-DT.z*.25)","C.position.set(mira.x+DT.z*2.7+DT.x*.5,.80,mira.z-DT.x*2.7+DT.z*.5)")
r("const p=J.A.g.position,b=pos('B',t)","const p=J.O.g.position,b=pos('B',t)");r("C.position.set(mira.x+1.9,1.05,mira.z-2.7)","C.position.set(mira.x+1.5,1.05,mira.z-3.1)")
r("C.position.set(-1.9,.95,-1.5)","C.position.set(1.6,1.0,-1.5)");r("lerp(b[0],1.9,.45),lerp(b[1]+.5,.7,.3),lerp(b[2],2.4,.35)","lerp(b[0],-3.0,.45),lerp(b[1]+.5,.7,.3),lerp(b[2],3.2,.35)")
r("a=paso(5.4,5.8,t),n=1,an=lerp(.62,.10,a)+.35*paso(7.0,7.6,t)","a=paso(4.9,5.6,t),n=1,an=lerp(lerp(-.2,-1.15,a),lerp(.95,-.15,paso(8.5,9.4,t)),paso(6.3,7.4,t))")
# quien mira
r("t<6.7||t>8.45&&t<9.1","t<10.6");r("const w=k=='G'?paso(8.95,9.3,t):0;","const w=k=='M'?paso(10.15,10.5,t):0;")
r("1-Math.max(paso(6.7,6.9,t)*(1-paso(8.2,8.5,t)),paso(9.05,9.2,t)):1","1-paso(10.55,10.8,t):1")
cut("  if(k=='G'){m.x=lerp(","\n","  if(k=='M'){m.x=lerp(m.x,-2.4,w*.35);m.z=lerp(m.z,0,w*.35)}")
cut("  if(k=='G'||k=='A'){const q=","\n","  if(k=='M'||k=='C'){const q=k=='M'?10.2:7.55,w3=paso(q-.42,q-.15,t)*(1-paso(q+.02,q+.25,t)),b=pos('B',t);m.lerp(v3.set(b[0],b[1],b[2]),w3*.9)}")
r("roll=-.75*Math.max(paso(6.72,6.95,t)*(1-paso(8.05,8.4,t)),paso(9.08,9.34,t))","roll=.30*paso(10.6,10.95,t)*(1-.6*paso(11.2,11.9,t))")
cut("const ROT=","\n","const ROT=[[1.2,'El robo','Miguel lee el pase y se la queda'],[2.9,'Miguel arranca','Conduce hacia el área con un rival detrás'],[4.4,'El primer pase','Entre dos rivales, se la deja a Óscar'],[5.02,'La apertura','Óscar encuentra a Cubero'],[6.1,'Cubero la controla','Y Miguel sigue corriendo'],[7.4,'La asistencia','Pase de Cubero, Carlos la deja pasar y llega a Miguel'],[8.9,'El recorte','Un rival se lanza y Miguel se va hacia dentro'],[10.0,'El tiro','De derecha y raso'],[11.15,'¡Gol de Miguel!','Empieza y acaba la jugada']];")
r("seg>5?'Repetición: '","seg>6?'Repetición: '")
r("Math.max(paso(5.5,5.7,t)*(1-paso(6.1,6.3,t)),paso(8.55,8.75,t)*(1-paso(9.5,9.7,t)))","Math.max(.8*paso(7.3,7.5,t)*(1-paso(8.2,8.5,t)),paso(8.9,9.1,t)*(1-paso(11.0,11.3,t)))")
r("else if(t>=10)t=k=='A'?3:k=='K'?5.3:k=='grada'?T0:7;","else if(t>=12)t=k=='C'?4.9:k=='K'?7.6:T0;")
r("if(hd<3)m.y=lerp(m.y,.75,.5*su)}","if(hd<3)m.y=lerp(m.y,.75,.5*su);if(k!='K')m.y=lerp(m.y,.2,.85*(1-paso(.7,1.9,hd)))}")
r('[1,2,3,5,11].includes','[1,2,3,4,5,6,11].includes')
r("a.rotation.set(e[0],0,(j?1:-1)*e[1],'ZXY');c.rotation.set(e[2],(j?-1:1)*.35*Math.min(1,-e[2]),0)","const g=e[3]||0;a.rotation.set(e[0],(j?1:-1)*g,(j?1:-1)*e[1],'ZXY');c.rotation.set(e[2],(j?-1:1)*.35*Math.min(1,-e[2])*(1-g/1.57),0)")
# Alejandro se lleva las manos a la cabeza al ver el tiro, como en el video
r("  if(k=='K'){const pr=","  if(k=='A'){const w=paso(10.2,10.55,t)*(1-paso(10.95,11.25,t));if(w>0)for(const j of[0,1])brz[j]=[lerp(brz[j][0],-.12,w),lerp(brz[j][1],2.38,w),lerp(brz[j][2],-2.0,w),1.45*w]}\n  if(k=='K'){const pr=")
r('const FOCO=','const v2_=new THREE.Vector3();const FOCO=')
VID=open('/tmp/k3').read().strip()
s=re.sub(r"fetch\('../../videos/[^']+'\)",f"fetch('../../{VID}')",s)
assert s.count('modelo.js?v=3')==1
hx=lambda n:'#%02x%02x%02x'%tuple(int(x) for x in cv2.imread(n+'_cara.jpg')[8,8][::-1])
b=lambda f,m:f"data:{m};base64,"+base64.b64encode(open(f,'rb').read()).decode()
n=dict(G='miguel',O='oscar',C='cubero',R='carlos',X='alex',T='martin',A='alejandro')
caras="const "+",".join(f"CARA_{k}='{b(v+'_cara.jpg','image/jpeg')}',PIEL_{k}='{hx(v)}'" for k,v in n.items())+f",ESCUDO='{b('escudo.png','image/png')}';"
D='a3/pub';os.makedirs(D,exist_ok=True);open(D+'/caras.js','w').write(caras);shutil.copy('modelo.js',D);shutil.copy('pub4/three.min.js',D)
open('a3/visor.html','w').write(s)
e=s.replace('../three.min.js','three.min.js').replace('../modelo.js?v=3','modelo.js').replace('caras.js?v=1','caras.js').replace(f'../../{VID}','real.mp4').replace('<title>El gol desde dentro</title>','<title>Boceto gol de Miguel al Helmántico en 3D</title>\n<meta name="claude:search" content="Boceto de una repetición 3D de un gol de fútbol con jugadores de dibujo anime: se reproduce la jugada y se cambia de cámara (grada, ojos de los jugadores, tras el balón), girando con el dedo y comparando con el vídeo real.">')
open(D+'/index.html','w').write(e);shutil.copy('/home/claude/hergar-live/'+VID,D+'/real.mp4')
import subprocess;j=e[e.rindex('<script>')+8:e.rindex('</script>')];open('/tmp/j.js','w').write(j);print(subprocess.run(['node','--check','/tmp/j.js'],capture_output=True,text=True).stderr[:600])
