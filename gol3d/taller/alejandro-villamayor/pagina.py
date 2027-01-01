import base64,cv2,os,shutil,re,subprocess
# parte de la pagina base (sin mejorar) del gol de Diego; el cielo, del de Miguel al Carbajosa
s=open('/home/claude/hergar-live/gol3d/taller/graficos/base/2026-12-12-diego.txt').read();SOLP=open('/home/claude/hergar-live/gol3d/taller/graficos/base/2026-11-07-miguel.txt').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
cut('const DATOS=','\n',open('a6/data.js').read())
r('T0=0,T1=7.4,V0=0','T0=0,T1=6.5,V0=1.3');r('max="7.4"','max="6.5"')
r("const q=t-V0,r=rit();if(play){","const q=Math.max(0,t-V0),r=rit();if(play&&t>V0){")
# luz y cielo de un dia de sol
r("new THREE.Fog(col('#cbd4db'),24,112)","new THREE.Fog(col('#d3e4ec'),55,220)")
r("new THREE.DirectionalLight(col('#fdf6ea'),.58);sol.position.set(12,26,-4)","new THREE.DirectionalLight(col('#fff2dc'),.66);sol.position.set(10,26,-13)")
r("new THREE.HemisphereLight(col('#e6ecf6'),col('#c4c6bd'),.66)","new THREE.HemisphereLight(col('#dfe9ff'),col('#c9c4b4'),.60)")
k="// cielo pintado\n";i=SOLP.index(k);cut(k,"// JUGADORES",SOLP[i:SOLP.index("// JUGADORES",i)])
r("smoothstep(60.,210.,d)","smoothstep(55.,220.,d)")
# campo: blancas de F11 y naranjas de los dos campos de F7
i=s.index("for(const l of[[-18.7,0");j=s.index("}",s.index("g.stroke()",i))+1
s=s[:i]+"for(const l of[[-18,0,-18,80],[-21,0,-21,40],[18,0,18,80],[21,0,21,40],[-29.4,40,-21,40],[21,40,29.4,40],[26.7,31,29.4,29.6],[26.7,31,29.4,32.4]]){g.beginPath();g.moveTo(px(l[0]),pz(l[1]));g.lineTo(px(l[2]),pz(l[3]));g.stroke()}"+s[j:]
r("r(-29,0,29,80);","r(-29.4,0,29.4,92);");r("pz(50.2)","pz(46)",3);r("px(-29),","px(-29.4),");r("px(29),","px(29.4),")
r("'#39803c':'#438a43'","'#3c8638':'#459040'");r("col('#7d8570')","col('#c0aa74')")
# equipaciones
cut("const EQ=","\n","const EQ={H:{c:'#d8142c',s:'70,0,12',p:'#cf1229',m:'#c41026',b:'#f4f1ea',u:'#3a3a40',r:'#f0eeee',n:'#ffffff'},V:{c:'#232f5c',s:'4,6,24',p:'#f1f2f5',m:'#1d2130',b:'#f0efe9',u:'#35323a',r:'#e9ecf4',n:'#f4f6fa'},P:{c:'#b4ee2c',s:'50,80,0',p:'#20232a',m:'#20232a',b:'#e9e8e2',u:'#35323a',r:'#20232a',n:'#20232a'}};")
a=open('/home/claude/hergar-live/gol3d/2026-10-17-miguel/index.html').read()+SOLP+s
def quien(n):
    m=re.search(rf"jugador\('\w+','H',(\d+),'{n}','(\w+)','(#\w+)'",a);print(n,m.groups());return m.groups()
J=dict(A='Alejandro',O='Óscar',G='Adrián',M='Marcos',I='Miguel',L='Carlos',W='Mario',U='Cubero',D='Diego')
n=dict(A='alejandro',O='oscar',G='adrian',M='marcos',I='miguel',L='carlos',W='mario',U='cubero',D='diego');t=[]
for k,v in J.items():
    d,e,c=(16,'mario','#2b211f') if k=='W' else quien(v)
    t.append(f"{k}:jugador('{k}','H',{d},'{v}','{e}','{c}',PIEL_{k},CARA_{k})")
t.append("K:jugador('K','P','','','corto','#1f1815','#dfa074',0,'#3c2415')")
for k,num,e,c,p in(('v3',3,'flequi','#201816','#dfa277'),('v4',4,'lado','#2b1f1a','#eaa97c'),('v5',2,'corto','#1f1815','#e6a173'),('v6',6,'corto','#241b19','#d99a6c'),('v7',7,'flequi','#3a271c','#f0b48a'),('v8',8,'lado','#1c1614','#dfa074'),('v12',12,'corto','#2b1f1a','#e9aa7e'),('v14',14,'corto','#1c1614','#e6a173'),('v18',18,'flequi','#4a3326','#f0b48a')):t.append(f"{k}:jugador('{k}','V',{num},'','{e}','{c}','{p}',0,'#3c2415')")
cut("const J={D:","\nconst bt=","const J={"+",\n".join(t)+"};")
# entorno de Villamayor: muro gris, talud seco con camino, pinos y una nave de tejado rojo
cut("caja(0,.5,-6.2,76","// seto y arboles","""{const m=new THREE.MeshLambertMaterial({map:(()=>{const t=ruido(512,128,'#a3a39e',g=>{for(let i=0;i<900;i++){g.fillStyle=`rgba(${az()>.5?'255,255,250':'60,60,62'},${az()*.07})`;g.fillRect(az()*512,az()*128,4+az()*30,2+az()*8)}g.fillStyle='rgba(50,50,54,.55)';for(let x=0;x<512;x+=128)g.fillRect(x,0,5,128);g.fillStyle='rgba(240,240,235,.5)';g.fillRect(0,0,512,7)});t.wrapS=THREE.RepeatWrapping;t.repeat.x=9;return t})()});caja(0,.62,-5.2,92,1.24,.22,m);const q=m.clone();caja(33,.62,38,.22,1.24,88,q);caja(-36,.62,38,.22,1.24,88,q)}
{const b=mat('#8b8f90');for(let i=-9;i<=9;i++)S.add(cil(.05,7,b,i*4.9,3.5,-5.6,8));
 const malla=red.clone();malla.needsUpdate=true;malla.wrapS=malla.wrapT=THREE.RepeatWrapping;malla.repeat.set(40,3);const mv=new THREE.Mesh(new THREE.PlaneGeometry(92,5.8),new THREE.MeshBasicMaterial({map:malla,transparent:true,opacity:.12,side:2,depthWrite:false}));mv.position.set(0,4.1,-5.6);S.add(mv)}
// talud de hierba seca con piedras y el camino claro
{const g=new THREE.PlaneGeometry(190,34,90,24),P=g.attributes.position;for(let i=0;i<P.count;i++){const x=P.getX(i),v=(P.getY(i)+17)/34,h=3.1*paso(.02,.30,v)+(v>.38?2.6*paso(.42,.78,v):0);P.setXYZ(i,x,h+(v>.05?Math.sin(x*.21)*.16+Math.sin(x*.63+v*9)*.10:0),-6.2-v*34)}g.computeVertexNormals();
 const tx=ruido(2048,512,'#b7a263',g=>{for(let i=0;i<7000;i++){const x=az()*2048,y=az()*512,l=3+az()*7;g.strokeStyle=['rgba(214,193,124,.5)','rgba(140,126,70,.45)','rgba(122,136,70,.40)','rgba(232,214,150,.4)'][(az()*4)|0];g.lineWidth=1+az()*1.6;g.beginPath();g.moveTo(x,y);g.lineTo(x+(az()-.5)*7,y-l);g.stroke()}
  for(let i=0;i<520;i++){const x=az()*2048,y=50+az()*170,w=2+az()*az()*9;const c=az()*44|0;g.fillStyle=`rgba(${158+c},${146+c},${122+c},.9)`;g.beginPath();g.ellipse(x,y,w,w*.55,az()*.6,0,7);g.fill();g.fillStyle='rgba(70,56,40,.35)';g.beginPath();g.ellipse(x,y+w*.35,w,w*.28,0,0,7);g.fill()}
  g.fillStyle='#e0d2ab';g.beginPath();g.moveTo(0,352);for(let x=0;x<=2048;x+=40)g.lineTo(x,346+Math.sin(x/2048*12.566)*5);for(let x=2048;x>=0;x-=40)g.lineTo(x,318+Math.sin(x/2048*12.566)*5);g.fill()});tx.wrapS=THREE.RepeatWrapping;tx.repeat.x=3;
 const m=new THREE.Mesh(g,new THREE.MeshLambertMaterial({map:tx,side:2}));S.add(m)}
// nave del fondo
{const m=liso('#dcd8cf'),q=liso('#b4583f');caja(-58,7.5,-52,26,4.5,10,m);const t1=caja(-58,10.5,-49.4,27,.4,7.2,q);t1.rotation.x=.45}
{const p7=(x,z,a,w=2.9,h=2)=>{const G=new THREE.Group(),m=mat('#eceeee');G.add(cil(.05,h,m,-w,h/2,0,10),cil(.05,h,m,w,h/2,0,10));const t=cil(.05,2*w+.1,m,0,h,0,10);t.rotation.z=Math.PI/2;G.add(t);for(const s of[-w,w]){const c=cil(.035,h*1.15,m,s,h/2,-.62,8);c.rotation.x=.55;G.add(c)}const tx=red.clone();tx.needsUpdate=true;tx.wrapS=tx.wrapT=THREE.RepeatWrapping;tx.repeat.set(4,1.5);const n=new THREE.Mesh(new THREE.PlaneGeometry(2*w,h*1.12),new THREE.MeshBasicMaterial({map:tx,transparent:true,opacity:.45,side:2,depthWrite:false}));n.position.set(0,h/2,-.62);n.rotation.x=.55;G.add(n);G.position.set(x,0,z);G.rotation.y=a;S.add(G)};
 p7(30.2,21,-Math.PI/2);p7(-30.2,21,Math.PI/2);p7(30.2,62,-Math.PI/2);
 // banquillo con cubierta redonda, en la banda de la camara
 const cr=new THREE.MeshLambertMaterial({color:col('#d9dee0'),side:2}),al=mat('#dfe4e6');for(const z of[40,54]){const q=new THREE.Mesh(new THREE.CylinderGeometry(1.9,1.9,6,18,1,true,Math.PI*.38,Math.PI*.62),cr);q.rotation.set(Math.PI/2,0,0);q.position.set(31.2,.1,z);S.add(q);caja(32,.42,z,.5,.08,5.6,liso('#3c5f8a'))}}
// banderines de corner
for(const x of[-29.4,29.4]){S.add(cil(.02,1.5,mat('#f4f4f0'),x,.75,0,8));const b=new THREE.Mesh(new THREE.PlaneGeometry(.36,.26),new THREE.MeshLambertMaterial({color:col('#e0232e'),side:2}));b.position.set(x+.19,1.35,0);S.add(b)}
""")
i=s.index("const ver=[[");j=s.index("\n",i);s=s[:i]+"const ver=[['#25472e','#4f7c40'],['#2f5232','#6a8f48'],['#3a5a35','#86a050']];"+s[j:]
cut(" for(const[x,z,k]of[[-32,-19,1.3]","\n"," {const Q=[];for(let i=0;i<19;i++)Q.push([-76+i*8.4+az()*4,-38-az()*9,1.5+az()*.7,5.6]);for(let i=0;i<11;i++)Q.push([45+az()*6,-14+i*8.5+az()*3,1.2+az()*.4,0]);for(let i=0;i<11;i++)Q.push([-47-az()*6,-14+i*8.5+az()*3,1.2+az()*.4,0]);for(let i=0;i<12;i++)Q.push([-46+i*8.5+az()*4,92+az()*6,1.3+az()*.5,0]);for(const[x,z,k,y]of Q){const H=cil(.13*k,3.2*k,tro,x,y+1.6*k,z,8);H.castShadow=false;S.add(H);mata(x,y+4.3*k,z,2.0*k,2.5*k,120,ver[(az()*3)|0],.85*k)}}")
# GOLPEOS
cut("// Alex, en largo con la derecha","delete GOL.G;delete GOL.S;","""// Alejandro remata con la derecha; Diego saca el corner con la izquierda (mismo gesto en espejo)
{const corta=(o,f)=>{for(const q of['pg','pa','c']){const a0=kf(o[q],0)[0];o[q]=o[q].map(e=>{e=[...e];if(e[0]<0)e[1]=a0+(e[1]-a0)*f;return e})}return o},m=K=>K.map(([t,a,l,...r])=>[t,a,-l,...r]),g=GOL.G;
GOL.A=corta(Object.assign({},g,{t:4.2,b:[1.62,5.0],d:[-3.45,-5.1],ini:-.5,fin:[.5,.95]}),.62);
GOL.D=corta(Object.assign({},g,{t:.8,b:[-29.2,.25],d:[32.4,5.35],ini:-.5,fin:[.5,1.0],pie:1,pg:m(g.pg),pa:m(g.pa),c:m(g.c),x:g.x.map(([t,a,l,i,w])=>[t,-a,-l,i,-w]),bd:g.bi,bi:g.bd}),.72)}""")
r("const mirar=(k,t)=>","// Oscar recibe de espaldas al balon\n{const A=RUM.O,f0=A[100],F=f0+Math.atan2(Math.sin(1.21-f0),Math.cos(1.21-f0));for(let i=0;i<A.length;i++){const t=T0+i*.02,w=paso(1.75,2.25,t)*(1-paso(3.0,3.7,t));A[i]+=(F-A[i])*w}}\nconst mirar=(k,t)=>")
r("DT=new THREE.Vector3(.5,0,-.866)","DT=new THREE.Vector3(-.56,0,-.83)")
r("em=paso(6.42,6.52,t)*(1-.75*paso(6.62,7.05,t))","em=paso(4.47,4.56,t)*(1-.75*paso(4.66,5.0,t))")
r("dv=k=='K'?paso(5.78,6.02,t):0,cae=k=='K'?paso(6.08,6.45,t):0;","dv=k=='K'?paso(4.30,4.56,t):0,cae=k=='K'?paso(4.62,5.0,t):0;")
cut("  if(k=='K'){const pr=","lerp(","""  // la espalda: se encoge, saca los codos y la deja caer
  if(k=='O'){const w=paso(2.25,2.62,t)*(1-paso(2.95,3.4,t)),g=Math.exp(-Math.pow((t-2.74)/.10,2));inc=lerp(inc,.52-.22*g,w);hy-=.05*w-.02*g;brz[0]=[lerp(brz[0][0],.15,w),lerp(brz[0][1],.95,w),lerp(brz[0][2],-.9,w)];brz[1]=[lerp(brz[1][0],.15,w),lerp(brz[1][1],.95,w),lerp(brz[1][2],-.9,w)]}
  // gol: brazos arriba
  {const C_={A:4.95,G:5.15,O:5.2,M:5.3,L:5.3,I:5.35,W:5.4}[k];if(C_){const w=paso(C_,C_+.4,t),v=Math.sin(t*9+C_*7)*.10;for(const j of k=='A'||k=='O'?[0,1]:[k=='M'||k=='L'?0:1])brz[j]=[lerp(brz[j][0],-2.95+v,w),lerp(brz[j][1],-.50,w),lerp(brz[j][2],-.35,w)];if(k=='A')hy+=.03*w*Math.abs(Math.sin(t*8))}}
  if(k=='K'){const pr=paso(3.2,4.0,t)*(1-dv);hy=""")
# CAMARAS
T=lambda q:f"Lo que ve {q}. Arrastra para mirar a los lados; al soltar, vuelve al balón."
cut("const FOCO=","\n","const FOCO={heroe:'A',lado:'A',cerca:'O',robo:'D'},CAMS={tele:['📺 Modo tele','El gol contado con varias cámaras. Solo hay que mirar.'],grada:['Desde la grada','Arrastra para girar alrededor de la jugada. Con dos dedos, acercas o alejas.'],A:['Ojos de Alejandro','"+T('Alejandro')+"'],D:['Ojos de Diego','"+T('Diego')+"'],K:['Ojos del portero','"+T('el portero')+"'],B:['Tras el balón','La cámara persigue al balón. Arrastra para girar.'],robo:['Diego saca el córner',''],heroe:['Cerca de Alejandro',''],lado:['El remate de Alejandro',''],cerca:['La espalda de Óscar',''],red:['Desde la portería',''],salva:['Junto al palo','']};")
cut("const TELE=","\n","const TELE=[['robo',0,1.45,.8],['grada',1.3,2.35,.9],['cerca',2.1,3.1,.5],['grada',2.95,3.7,.9],['heroe',3.5,4.42,.5],['red',4.1,5.05,.42],['heroe',4.9,6.45,.9],['cerca',2.3,3.05,.25],['lado',3.65,4.6,.25],['salva',3.9,5.2,.35],['grada',2.2,6.5,.8]];")
r("if(k=='grada'){const G=pos('D',t),b=pos('B',t);v3.set(lerp(b[0],G[0],.4),.6,lerp(b[2],G[1],.45)-.5)","if(k=='grada'){const G=pos('A',t),b=pos('B',t),q=lerp(.75,.4,paso(1.6,2.6,t));v3.set(lerp(b[0],G[0],q),.6,lerp(b[2],G[1],q)-.5)")
cut(" else if(k=='heroe'){","\n"," else if(k=='heroe'){const p=J.A.g.position,u=paso(3.6,4.2,t);v3.set(lerp(p.x,GOL.A.b[0],.3*u),.68,lerp(p.z,GOL.A.b[1],.3*u));mira.lerp(v3,corte?1:1-Math.exp(-dt*8));C.position.set(mira.x+lerp(2.1,-2.2,paso(4.75,4.9,t)),1.0,mira.z-lerp(2.5,2.2,paso(4.75,4.9,t)));C.lookAt(mira);fov=as<1?54:44}")
cut(" else if(k=='robo'){","\n"," else if(k=='robo'){const p=J.D.g.position;v3.set(lerp(p.x,-29.2,.5),.74,lerp(p.z,.25,.5));mira.lerp(v3,corte?1:1-Math.exp(-dt*7));C.position.set(mira.x+3.3,1.0,mira.z+2.5);C.lookAt(mira);fov=as<1?56:46}")
cut(" else if(k=='salva'){","\n"," else if(k=='salva'){const b=pos('B',t);mira.lerp(v3.set(lerp(.4,b[0],.45),.72,lerp(1.2,b[2],.35)),corte?1:1-Math.exp(-dt*9));C.position.set(-5.3,1.05,2.9);C.lookAt(mira);fov=as<1?58:46}")
r("else if(k=='lado'){const p=J.D.g.position","else if(k=='lado'){const p=J.A.g.position")
r("const p=J.R.g.position,b=pos('B',t)","const p=J.O.g.position,b=pos('B',t)");r("C.position.set(mira.x+1.9,1.1,mira.z-2.9)","C.position.set(mira.x-.9,1.05,mira.z-3.3)")
cut(" else if(k=='red'){","\n"," else if(k=='red'){const b=pos('B',t),q=.5*(1-paso(4.3,4.5,t));mira.lerp(v3.set(lerp(b[0],1.7,q),lerp(b[1]+.25,.8,q),lerp(b[2],5,q)),corte?1:1-Math.exp(-dt*10));C.position.set(-.35,.95,-1.15);C.lookAt(mira);fov=as<1?74:58}")
r("an=lerp(lerp(.75,.10,paso(2.3,2.8,t)),-.75,paso(5.0,5.7,t))","an=lerp(-1.45,.62,paso(2.4,3.3,t))")
r("t<5.85)","t<4.3)");r("const w=k=='D'?paso(5.5,5.85,t):0;","const w=k=='A'?paso(4.2,4.5,t):0;");r("1-paso(5.8,6.05,t):1","1-paso(4.28,4.5,t):1")
cut("  if(k=='D'){m.x=lerp(","\n","  if(k=='A'){m.x=lerp(m.x,-2,w*.5);m.z=lerp(m.z,0,w*.5)}")
r("if(k=='D'||k=='R'){const q=k=='D'?5.55:2.467,","if(k=='A'||k=='D'){const q=k=='A'?4.2:.8,")
r("roll=.16*paso(5.85,6.1,t)*(1-.6*paso(6.4,6.9,t))","roll=.14*paso(4.35,4.6,t)*(1-.6*paso(4.9,5.3,t))")
r("seg>5?'Repetición: '","seg>6?'Repetición: '")
cut("const ROT=","\n","const ROT=[[0,'El córner','Diego la pone al segundo palo'],[2.2,'La espalda de Óscar','La deja con la espalda en el área'],[3.0,'Queda suelta','Entre Adrián y los defensas'],[3.75,'El remate','Alejandro, de derecha y a la primera'],[4.45,'¡Gol de Alejandro!','Junto al palo']];")
r("Math.max(.8*paso(1.9,2.2,t)*(1-paso(2.6,2.85,t)),paso(4.7,5.0,t)*(1-paso(6.4,6.7,t)))","Math.max(.8*paso(2.3,2.5,t)*(1-paso(2.9,3.1,t)),paso(3.6,3.9,t)*(1-paso(4.8,5.1,t)))")
r("else if(t>=7)t=k=='D'?2.3:k=='R'?1.0:k=='K'?3.8:T0;","else if(t>=6.2)t=k=='A'?2.4:k=='K'?2.6:T0;")
VID='videos/2026-09-19_villamayor_09_alejandro_1ch5.mp4'
s=re.sub(r"fetch\('../../videos/[^']+'\)",f"fetch('../../{VID}')",s)
hx=lambda n:'#%02x%02x%02x'%tuple(int(x) for x in cv2.imread(n+'_cara.jpg')[8,8][::-1])
b=lambda f,m:f"data:{m};base64,"+base64.b64encode(open(f,'rb').read()).decode()
caras="const "+",".join(f"CARA_{k}='{b(v+'_cara.jpg','image/jpeg')}',PIEL_{k}='{hx(v)}'" for k,v in n.items())+f",ESCUDO='{b('escudo.png','image/png')}';"
D='a6/pub';os.makedirs(D,exist_ok=True);open(D+'/caras.js','w').write(caras);open('a6/base.html','w').write(s)
print(subprocess.run(['python3','a5/mejora.py','a6/base.html','a6/visor.html'],capture_output=True,text=True))
e=open('a6/visor.html').read();assert e.count('w3*.55')==1;e=e.replace('w3*.55','w3*(k=="A"?.9:.55)').replace('modelo.js?v=3','modelo.js?v=4').replace('modelo-b.js?v=1','modelo-b.js?v=3');open('a6/visor.html','w').write(e)
for f in('modelo.js','modelo-b.js'):shutil.copy('a6/gen/'+f,D)
shutil.copy('a5/pub/three.min.js',D)
for a,c in(('../three.min.js','three.min.js'),('../modelo.js?v=4','modelo.js'),('../modelo-b.js?v=3','modelo-b.js'),('caras.js?v=1','caras.js'),(f'../../{VID}','real.mp4'),('<title>El gol desde dentro</title>','<title>Boceto gol de Alejandro al Villamayor en 3D</title>\n<meta name="claude:search" content="Boceto de una repetición 3D de un gol de fútbol con jugadores de dibujo anime: se reproduce la jugada y se cambia de cámara (grada, ojos de los jugadores, tras el balón), girando con el dedo y comparando con el vídeo real.">')):
    assert a in e,a;e=e.replace(a,c)
open(D+'/index.html','w').write(e);shutil.copy('/home/claude/hergar-live/'+VID,D+'/real.mp4')
