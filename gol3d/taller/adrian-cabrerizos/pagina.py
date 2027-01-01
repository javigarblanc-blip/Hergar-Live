import base64,cv2,os,shutil,sys
s=open('/home/claude/hergar-live/gol3d/2026-11-07-miguel/index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
cut('const DATOS=','\n',open('a2/data.js').read())
r('T0=4.5,T1=11.5','T0=2,T1=10.3');r('min="4.5" max="11.5" step="0.01" value="4.5"','min="2" max="10.3" step="0.01" value="2"')
# luz de dia nublado que acompaña al balon
r("col('#dfe9ff'),col('#c9c4b4'),.60","col('#e6ecf6'),col('#c4c6bd'),.66");r("col('#fff2dc'),.66","col('#fdf6ea'),.58");r("sol.position.set(10,26,-13)","sol.position.set(12,26,-4)")
r("S.fog=new THREE.Fog(col('#cfe6f2'),60,230)","S.fog=new THREE.Fog(col('#d5dce2'),60,210)")
# equipaciones de ese dia
cut("const EQ=","\n","const EQ={H:{c:'#d8142c',s:'70,0,12',p:'#cf1229',m:'#c41026',b:'#f4f1ea',u:'#3a3a40',r:'#f0eeee',n:'#ffffff'},V:{c:'#f4f5f8',s:'40,55,110',p:'#1d2c63',m:'#f2f2f4',b:'#e9ecef',u:'#35323a',r:'#22357c',n:'#d8142c'},P:{c:'#24262d',s:'0,0,0',p:'#1f2127',m:'#1b1c21',b:'#e7e9ec',u:'#35323a',r:'#d9ef5a',n:'#ffffff'}};")
cut("   if(e=='V'){","\n","   if(e=='V'){g.fillStyle='#2443a0';for(let i=-4;i<5;i++)g.fillRect(X(i*.082)-26,0,52,H)}")
cut("   if(e=='P'){","\n","")
r("else{if(e=='H'&&esc_.width){g.globalCompositeOperation='multiply';g.drawImage(esc_,X(.050),Y(1.112),88,88);g.globalCompositeOperation='source-over'}","else{if(e=='H'&&esc_.width){g.save();g.beginPath();g.arc(X(.050)+44,Y(1.112)+44,45,0,7);g.clip();g.drawImage(esc_,X(.050),Y(1.112),88,88);g.restore()}")
cut("const J={S:","\n","""const J={S:jugador('S','H',21,'Samuel','samuel','#5a3a26','#e28a58',CARA_S),A:jugador('A','H',3,'Alejandro','alejandro','#7a4f2c',PIEL_J,CARA_J),G:jugador('G','H',12,'Adrián','rizos','#7b5230',PIEL_A,CARA_A),M:jugador('M','H',6,'Miguel','miguel','#3c2822','#f4ad7f',CARA_G),C:jugador('C','H',17,'Cubero','cubero','#3f2d28',PIEL_C,CARA_C),K:jugador('K','P','','','corto','#3a271c','#efb088',0,'#5a3418'),
r2:jugador('r2','V','','','lado','#241b19','#eaa97c',0,'#4a2a14'),r3:jugador('r3','V','','','corto','#3a271c','#f0b48a',0,'#5a3b1c'),r4:jugador('r4','V','','','flequi','#2a1f1b','#e6a173',0,'#3c2415'),r5:jugador('r5','V','','','flequi','#8a6236','#f3bd95',0,'#3f5a2c'),r6:jugador('r6','V','','','corto','#2c211d','#eaa97c',0,'#4a2a14'),r7:jugador('r7','V',10,'','lado','#1f1815','#dfa074',0,'#3c2415')};""")
# entorno de Cabrerizos: vallas, casas de ladrillo, pabellon azul y cielo gris
cut("const gris=","// cielo pintado","""const gris=mat('#c8cdd0'),liso=(c)=>new THREE.MeshLambertMaterial({color:col(c)});
const caja=(x,y,z,w,h,d,m)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);o.position.set(x,y,z);S.add(o);return o};
// paseo, vallas de publicidad (sin marcas) y red alta
caja(0,-.03,-11,120,.05,10,liso('#b9b3a8'));
{const P=['#24479f','#f1f2ee','#c9283a','#f1f2ee','#2b3a78','#e9ebe6','#24479f','#f4f4f0'];const V=i=>lienzo(512,128,g=>{const c=P[i%8],cl_=c[1]>'d';g.fillStyle=c;g.fillRect(0,0,512,128);g.strokeStyle=cl_?'#c5c9cc':'rgba(255,255,255,.35)';g.lineWidth=5;g.strokeRect(5,5,502,118);g.fillStyle=cl_?['#2b3a78','#c9283a','#3d7a3f'][i%3]:'#fff';g.globalAlpha=.9;g.beginPath();if(i%3==0){g.arc(80,64,32,0,7)}else if(i%3==1){g.moveTo(50,94);g.lineTo(84,30);g.lineTo(118,94)}else{g.rect(50,36,60,56)}g.fill();g.fillRect(150,42,230+i%4*25,18);g.globalAlpha=.55;g.fillRect(150,74,160+i%5*28,10);g.globalAlpha=1});
 const M_V=[...Array(8)].map((_,i)=>new THREE.MeshLambertMaterial({map:V(i)}));for(let i=0;i<22;i++)caja(-46+i*4.3,.55,-5.6,4.24,1.05,.07,M_V[(i*5+2)%8])}
for(let i=-7;i<=7;i++)S.add(cil(.05,7,mat('#e4e8ea'),i*6+1,3.5,-6.3));
const malla=red.clone();malla.needsUpdate=true;malla.wrapS=malla.wrapT=THREE.RepeatWrapping;malla.repeat.set(44,3);const mv=new THREE.Mesh(new THREE.PlaneGeometry(88,6),new THREE.MeshBasicMaterial({map:malla,transparent:true,opacity:.18,side:2,depthWrite:false}));mv.position.set(0,4,-6.3);S.add(mv);
// casas
{const lad=lienzo(512,256,g=>{g.fillStyle='#a2594a';g.fillRect(0,0,512,256);for(let y=0;y<256;y+=6)for(let x=(y/6%2)*8;x<512;x+=16){g.fillStyle=`rgba(${az()>.5?'255,200,170':'60,15,10'},${.05+az()*.09})`;g.fillRect(x,y,15,5)}
  for(const x of[40,190,340]){g.fillStyle='#e8e4dc';g.fillRect(x-5,38,92,72);g.fillStyle='#5d7387';g.fillRect(x,43,82,62);g.fillStyle='rgba(255,255,255,.28)';g.beginPath();g.moveTo(x+8,105);g.lineTo(x+44,43);g.lineTo(x+62,43);g.lineTo(x+26,105);g.fill();g.fillStyle='#e8e4dc';g.fillRect(x+39,43,4,62)}
  g.fillStyle='#d9d3c8';g.fillRect(0,126,512,8);g.fillStyle='#e9e6df';g.fillRect(60,160,120,96);g.fillStyle='#8d9aa4';for(let y=168;y<256;y+=12)g.fillRect(66,y,108,8);g.fillStyle='#5f3a2c';g.fillRect(250,162,54,94);g.fillStyle='#5d7387';g.fillRect(350,164,100,56)});
 const ml=new THREE.MeshLambertMaterial({map:lad}),te=liso('#7b4438'),ch=liso('#8a4b3d');for(let i=0;i<7;i++){const x=-4+i*11.2;caja(x,3.4,-27,11.2,6.8,9,ml);const t=new THREE.Mesh(new THREE.CylinderGeometry(.01,6.6,2.1,4,1),te);t.rotation.y=Math.PI/4;t.scale.set(1.25,1,1.02);t.position.set(x,7.85,-27);S.add(t);caja(x+2.4,8.6,-26,1.5,1.8,1.3,ch)}
 // casas del lateral izquierdo, mas lejos, y pabellon azul
 for(let i=0;i<4;i++)caja(-30-i*11,2.8,-38-i*3,10,5.6,9,ml);
 const az_=liso('#2a5ea8');for(let i=0;i<8;i++){const c=cil(.16,7.5,az_,-43,3.7,-2+i*6);S.add(c);S.add(cil(.16,7.5,az_,-58,3.7,-2+i*6))}
 const te2=new THREE.Mesh(new THREE.CylinderGeometry(13,13,46,24,1,true,-.72,1.44),new THREE.MeshLambertMaterial({color:col('#9fb6c8'),side:2}));te2.rotation.x=Math.PI/2;te2.rotation.z=0;te2.position.set(-50.5,-2.2,19);te2.rotation.set(Math.PI/2,Math.PI,0);S.add(te2)}
// coches aparcados tras la valla
for(const[x,c]of[[-3,'#e9ecee'],[2.4,'#dfe3e6'],[12,'#9c2433'],[18,'#e4e7ea']]){const m=mat(c);entinta(caja(x,.75,-13.5,4.1,.75,1.7,m));entinta(caja(x-.2,1.35,-13.5,2.4,.62,1.5,mat('#516474')))}
// seto y arboles
const ram=lienzo(256,256,g=>{for(let i=0;i<85;i++){const a=az()*6.28,d=Math.sqrt(az())*92,X=128+Math.cos(a)*d,Y=128+Math.sin(a)*d,v=(175+az()*80)|0;g.fillStyle=`rgb(${v},${v},${v})`;g.save();g.translate(X,Y);g.rotate(az()*6.28);g.beginPath();g.moveTo(-17,0);g.quadraticCurveTo(0,-13,19,0);g.quadraticCurveTo(0,13,-17,0);g.fill();g.restore()}});
{const p=[],n=[],u=[],c=[],ix=[];let b=0;const tro=mat('#7d6a58'),O=new THREE.Vector3(),X=new THREE.Vector3(),Y=new THREE.Vector3(),N=new THREE.Vector3();
 const mata=(x,cy,z,rx,ry,nh,cs,k)=>{const A=cs.map(col);for(let i=0;i<nh;i++){const h=1-2*(i+.5)/nh,a=i*2.39996+x,q=Math.sqrt(1-h*h);N.set(Math.cos(a)*q,h,Math.sin(a)*q);const e=.8+az()*.26;O.set(x+N.x*rx*e,cy+N.y*ry*e,z+N.z*rx*e);X.set(az()-.5,az()-.5,az()-.5).cross(N).normalize();Y.copy(N).cross(X).addScaledVector(N,(az()-.5)*.9).normalize();const s=(.7+az()*.4)*k;
  for(const[i_,j_]of[[-1,-1],[1,-1],[1,1],[-1,1]]){p.push(O.x+X.x*i_*s+Y.x*j_*s,O.y+X.y*i_*s+Y.y*j_*s,O.z+X.z*i_*s+Y.z*j_*s);n.push(N.x,N.y*.8+.1,N.z);u.push((i_+1)/2,(j_+1)/2);const l=cl(.5+h*.45+(az()-.5)*.25,0,1);c.push(lerp(A[0].r,A[1].r,l),lerp(A[0].g,A[1].g,l),lerp(A[0].b,A[1].b,l))}ix.push(b,b+1,b+2,b,b+2,b+3);b+=4}};
 const ver=[['#27452c','#5d8443'],['#33502c','#7b9a4a'],['#3b5436','#8ba463']];
 for(let i=0;i<15;i++)mata(-44+i*2.3,1.1,-11-az(),1.5,1.35,46,ver[i%3],.85);
 for(const[x,z,k]of[[-14,-16,1.15],[-9.5,-17,1.3],[20,-18,1.2],[33,-16,1],[-33,-18,1.1],[46,10,1.2],[48,24,1],[47,40,1.3],[-40,56,1.2],[-20,62,1.3],[4,64,1.1],[26,62,1.3]]){const H=cil(.16*k,3*k,tro,x,1.5*k,z,8);H.castShadow=false;S.add(H);mata(x,4.6*k,z,2.3*k,2.4*k,190,ver[(az()*3)|0],k)}
 const g=new THREE.BufferGeometry(),f=(k,a,z)=>g.setAttribute(k,new THREE.Float32BufferAttribute(a,z));f('position',p,3);f('normal',n,3);f('uv',u,2);f('color',c,3);g.setIndex(ix);
 S.add(new THREE.Mesh(g,new THREE.ShaderMaterial({side:2,uniforms:{m:{value:ram},s:{value:sol.position.clone().normalize()},fc:{value:S.fog.color}},vertexShader:'attribute vec3 color;varying vec2 u;varying vec3 c;varying float l,d;uniform vec3 s;void main(){u=uv;c=color;l=dot(normalize(normal),s);vec4 q=modelViewMatrix*vec4(position,1.);d=-q.z;gl_Position=projectionMatrix*q;}',fragmentShader:'uniform sampler2D m;uniform vec3 fc;varying vec2 u;varying vec3 c;varying float l,d;void main(){vec4 t=texture2D(m,u);if(t.a<.5)discard;vec3 o=c*(.55+.33*smoothstep(-.25,.05,l)+.2*smoothstep(.3,.6,l))*t.r*1.1;o=mix(o,fc,smoothstep(60.,210.,d));gl_FragColor=LinearTosRGB(vec4(o,1.));}'})))}
for(let i=0;i<14;i++)S.add(cil(.035,1.05,gris,34.5,.52,-6+i*4));{const b=cil(.035,54,gris,34.5,1.05,20);b.rotation.x=Math.PI/2;S.add(b)}
""")
r("d.addColorStop(0,'#1e62c4');d.addColorStop(.6,'#4ba0e6');d.addColorStop(.93,'#b9e2f6');d.addColorStop(1,'#e6f4f8')","d.addColorStop(0,'#8fa3b8');d.addColorStop(.6,'#b9c6d2');d.addColorStop(.93,'#dbe1e6');d.addColorStop(1,'#e9ecee')")
r("p('#a9cdee',4,10,1);p('#d4e7f8',2,4,.98);p('#f2f9ff',-1,-2,.93);p('#ffffff',-5,-8,.72)","p('#c3ccd5',4,8,1);p('#ced6dd',2,4,.98);p('#d8dfe4',-1,-2,.93);p('#dfe5e9',-5,-8,.72)")
r("col('#c2a06d')","col('#a9aa9c')")
# GOLPEOS
i=s.index("const GOL={G:{");j=s.index("for(const k in GOL){const o=GOL[k]",i);g=s[i:j]
g=g.replace("t:9.60,b:[9.05,10.5],d:[5.87-9.05,6.44-10.5]","t:9.0,b:[2.1,4.4],d:[.8,-4.25]").replace("t:8.62,b:[8.05,6.35],d:[1,4.15],giro:.92,pie:0,ini:-.80","t:2.3,b:[-14.9,25.9],d:[7,.85],giro:.30,pie:0,ini:-.80")
g+="""// el tiro de Alejandro: mismo golpeo, con la pierna acabando alta
GOL.A=Object.assign({},GOL.G,{t:5.9,b:[-.7,22.5],d:[.75,-.67],giro:.05,fin:[.55,1.0]});GOL.A.pg=GOL.G.pg.map(r=>{r=[...r];const u=r[0];if(u>=.055&&u<=.35){r[3]+=.30*Math.sin(Math.min(1,(u-.0)/.13)*Math.PI/2)*(u>.3?.0:u>.2?.45:1);r[4]=u<.2?.55:-.1}return r});for(const q of['pg','pa','c'])GOL.A[q]=[[-.62,GOL.A[q][0][1]-1.25,...GOL.A[q][0].slice(2)],...GOL.A[q]];GOL.A.ini=-.62;
"""
s=s[:i]+g+s[j:]
r("paso(10.56,10.68,t)*(1-.75*paso(10.72,11.1,t))","paso(9.38,9.48,t)*(1-.75*paso(9.55,9.95,t))")
# PORTERO: cae hacia su izquierda y la saca con las piernas; se queda de rodillas; se vence otra vez y no llega
r("dv=k=='K'?paso(9.99,10.28,t):0;","d1=k=='K'?paso(6.70,6.98,t)*(1-paso(8.0,8.45,t)):0,d2=k=='K'?paso(9.06,9.36,t):0,dv=Math.max(d1,d2),agach=k=='K'?paso(8.0,8.4,t)*(1-paso(9.0,9.2,t)):0;")
r("k=='G'?paso(7.6,8.3,t)*.95+.15:k=='W1'||k=='W2'?.25:.5","k=='M'||k=='C'?.35:.5")
cut("  if(k=='K'){const pr=","\n","  if(k=='K'){const pr=paso(6.1,6.6,t)*(1-dv);hy=lerp(hy-.02-.06*pr,.19,dv)+.07*Math.sin(Math.PI*dv)*(d2?1:.4);hy=lerp(hy,.43,agach);inc=lerp(lerp(.45+.1*pr,.75,agach),.02,dv);ry=lerp(ry,.12,Math.max(d1,d2));lad-=.15*pr;const m=d1>d2?1:0;brz[1]=[lerp(-.75-.3*pr,m?-.5:.05,dv),lerp(.55,m?1.2:3.02,dv),lerp(-.7,m?-.6:-.05,dv)];brz[0]=[lerp(-.75-.3*pr,m?-.9:.10,dv),lerp(.55,m?.7:3.2,dv),lerp(-.7,m?-.5:-.08,dv)];tw=-.15*dv}")
r("lad+1.50*dv","lad-1.42*dv")
r("[[-.15,.12,.25],[-.55,-.12,.95]]","(d1>d2?[[-1.05,-.10,.20],[-.55,.16,.35]]:[[-.55,.12,.95],[-.15,-.12,.25]])")
# sombras junto a la jugada; quien tape la camara, no se ve; contornos solo de cerca
r("function pose(t){const b=pos('B',t)","function pose(t){{const q=pos('B',t);sol.target.position.set(q[0]*.8,0,q[2]*.85+1);sol.position.set(sol.target.position.x+11,26,sol.target.position.z-12)}const b=pos('B',t)")
i=s.index("function camara(dt){");j=s.index("\n",i)
ln=s[i:j];assert "'heroe','cerca','red','lado'" in ln;s=s[:i]+ln.replace("['heroe','cerca','red','lado']","['heroe','cerca','red','lado','salva']")+"\n for(const j in J)J[j].g.visible=j==k||J[j].id==FOCO[k]||Math.hypot(J[j].g.position.x-C.position.x,J[j].g.position.z-C.position.z)>1.25;"+s[j:]
# en las camaras de ojos, del propio cuerpo solo se ven antebrazos, pantalon y piernas
r("o.ci.visible=!h;","o.ci.visible=!h;{const g=o.ropa[0].geometry;if(!g.todo){const I=g.index.array,K=g.attributes.skinIndex.array,W=[];for(let i=0;i<I.length;i+=3)if(![0,1,2].some(q=>[1,2,3,5,11].includes(K[4*I[i+q]])))W.push(I[i],I[i+1],I[i+2]);g.todo=g.index;g.mio=new THREE.BufferAttribute(new Uint16Array(W),1)}const w=h?g.mio:g.todo;if(g.index!==w)g.setIndex(w)}")
# CAMARAS
cut("const CAMS=","\n","const FOCO={heroe:'G',lado:'G',cerca:'A'},CAMS={tele:['📺 Modo tele','El gol contado con varias cámaras. Solo hay que mirar.'],grada:['Desde la grada','Arrastra para girar alrededor de la jugada. Con dos dedos, acercas o alejas.'],G:['Ojos de Adrián','Lo que ve Adrián. Arrastra para mirar a los lados; al soltar, vuelve al balón.'],A:['Ojos de Alejandro','Lo que ve Alejandro. Arrastra para mirar a los lados; al soltar, vuelve al balón.'],K:['Ojos del portero','Lo que ve el portero. Arrastra para mirar a los lados; al soltar, vuelve al balón.'],B:['Tras el balón','La cámara persigue al balón. Arrastra para girar.'],heroe:['Cerca de Adrián',''],lado:['El remate de Adrián',''],cerca:['Cerca de Alejandro',''],red:['Desde la portería',''],salva:['La parada','']};")
cut("const TELE=","\n","const TELE=[['grada',2,5.0,1],['cerca',4.7,6.12,.6],['B',5.95,6.75,.6],['salva',6.45,8.2,.6],['heroe',8.1,9.3,.42],['red',9.0,10.0,.35],['lado',8.45,9.7,.26],['grada',8.3,10.3,.7]];")
r("lerp(b[0],lerp(G[0],1,.35),.35),.6,lerp(b[2],6.5,.45)","lerp(b[0],G[0],.3),.6,lerp(b[2],Math.min(G[1],b[2]),.45)-.8")
r("(as<1?16.5:14)*dist","(as<1?18.5:15)*dist")
cut(" else if(k=='heroe'){"," else if(k=='lado'){"," else if(k=='heroe'){const p=J.G.g.position,u=paso(8.5,9.05,t);v3.set(lerp(p.x,GOL.G.b[0],.3*u),.70,lerp(p.z,GOL.G.b[1],.3*u));mira.lerp(v3,corte?1:1-Math.exp(-dt*8));C.position.set(4.35,1.0,2.75);C.lookAt(mira);fov=as<1?52:42}\n else if(k=='salva'){const b=pos('B',t);mira.lerp(v3.set(lerp(.6,b[0],.35),lerp(.6,b[1],.5),lerp(2.3,b[2],.25)),corte?1:1-Math.exp(-dt*9));C.position.set(4.6,1.25,7.2);C.lookAt(mira);fov=as<1?62:48}\n")
i=s.index(" else if(k=='cerca'){");j=s.index("\n",i);s=s[:i]+" else if(k=='cerca'){const p=J.A.g.position,b=pos('B',t);v3.set(lerp(p.x,b[0],.25),.78,lerp(p.z,b[2],.25));mira.lerp(v3,corte?1:1-Math.exp(-dt*7));C.position.set(mira.x+1.9,1.05,mira.z-2.7);C.lookAt(mira);fov=as<1?54:42}"+s[j:]
r("C.position.set(3.0,.75,-1.45)","C.position.set(-1.9,.95,-1.5)");r("lerp(b[0],2.2,.35),lerp(b[1]+.5,.6,.3),b[2]","lerp(b[0],1.9,.45),lerp(b[1]+.5,.7,.3),lerp(b[2],2.4,.35)")
i=s.index(" else if(k=='B'){");j=s.index("const ",i);j2=s.index("mira.lerp(",i);s=s[:i]+" else if(k=='B'){const b=pos('B',t),a=paso(5.4,5.8,t),n=1,an=lerp(.62,.10,a)+.35*paso(7.0,7.6,t)+az0-.72;"+s[j2:]
# quien mira
r("t<10.05","t<6.7||t>8.45&&t<9.1");r("const w=k=='G'?paso(9.5,9.9,t):0;","const w=k=='G'?paso(8.95,9.3,t):0;");r("m.x=lerp(m.x,.1,w*.35)","m.x=lerp(m.x,2.6,w*.35)")
r("1-paso(9.98,10.14,t):1","1-Math.max(paso(6.7,6.9,t)*(1-paso(8.2,8.5,t)),paso(9.05,9.2,t)):1")
cut("  if(k=='G'){const w3=","\n","  if(k=='G'||k=='A'){const q=k=='G'?9:5.9,w3=paso(q-.42,q-.15,t)*(1-paso(q+.02,q+.25,t)),b=pos('B',t);m.lerp(v3.set(b[0],b[1],b[2]),w3*.9)}")
cut("  if(k=='S'){const w2=","\n","")
r("roll=.8*paso(10.06,10.3,t)","roll=-.75*Math.max(paso(6.72,6.95,t)*(1-paso(8.05,8.4,t)),paso(9.08,9.34,t))")
cut("const ROT=","\n","const ROT=[[2,'Samuel se la da a Alejandro','Con un rival encima'],[3.1,'Alejandro se la prepara','Conduce hacia el centro, en la frontal'],[5.35,'El tiro','De derecha y por alto'],[6.72,'El portero la saca','Cae y la despeja con las piernas'],[7.5,'El rechace','Adrián va a por él'],[8.75,'El remate','De derecha, antes de que se levante el portero'],[9.28,'¡Gol de Adrián!','Raso, a la izquierda del portero']];")
r("seg==5?","seg>5?",0) if 0 else None
r("seg>4?'Repetición: '","seg>5?'Repetición: '")
r("paso(9.3,9.45,t)*(1-paso(10.6,10.8,t))","Math.max(paso(5.5,5.7,t)*(1-paso(6.1,6.3,t)),paso(8.55,8.75,t)*(1-paso(9.5,9.7,t)))")
s=s.replace("az0=1.18","az0=.72")
import re
s=s.replace("['G','K','B'].includes(cam)?8:T0","T0")
r("else if(t>=11)t=k=='S'?6.5:k=='grada'?T0:8;","else if(t>=10)t=k=='A'?3:k=='K'?5.3:k=='grada'?T0:7;")
r("['heroe','cerca','red','lado'].includes(s)","['heroe','cerca','red','lado','salva'].includes(s)")
VID=open('/tmp/k2').read().strip()
s=re.sub(r"fetch\('../../videos/[^']+'\)",f"fetch('../../{VID}')",s)
r("window.__b={","window.__b={J,pose,pos,",0) if 0 else None
hx=lambda n:'#%02x%02x%02x'%tuple(int(x) for x in cv2.imread(n+'_cara.jpg')[8,8][::-1])
b=lambda f,m:f"data:{m};base64,"+base64.b64encode(open(f,'rb').read()).decode()
n=dict(S='samuel',J='alejandro',A='adrian',G='miguel',C='cubero')
caras="const "+",".join(f"CARA_{k}='{b(v+'_cara.jpg','image/jpeg')}',PIEL_{k}='{hx(v)}'" for k,v in n.items())+f",ESCUDO='{b('escudo.png','image/png')}';"
D='a2/pub';os.makedirs(D,exist_ok=True);open(D+'/caras.js','w').write(caras);shutil.copy('modelo.js',D);shutil.copy('pub4/three.min.js',D)
open('a2/visor.html','w').write(s)
e=s.replace('../three.min.js','three.min.js').replace('../modelo.js?v=1','modelo.js').replace('caras.js?v=1','caras.js').replace(f'../../{VID}','real.mp4').replace('<title>El gol desde dentro</title>','<title>Boceto gol de Adrián en 3D</title>\n<meta name="claude:search" content="Boceto de una repetición 3D de un gol de fútbol con jugadores de dibujo anime: se reproduce la jugada y se cambia de cámara (grada, ojos de los jugadores, tras el balón), girando con el dedo y comparando con el vídeo real.">')
open(D+'/index.html','w').write(e);shutil.copy('/home/claude/hergar-live/'+VID,D+'/real.mp4')
