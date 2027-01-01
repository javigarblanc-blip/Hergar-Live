import base64,cv2,os,shutil,re,subprocess
# parte de la pagina del gol de Miguel al Helmantico
s=open('/home/claude/hergar-live/gol3d/2026-10-17-miguel/index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
cut('const DATOS=','\n',open('a4/data.js').read())
r('T0=1.2,T1=12.4','T0=0,T1=7.4');r('min="1.2" max="12.4" step="0.01" value="1.2"','min="0" max="7.4" step="0.01" value="0"')
r('<script src="../modelo.js?v=3"></script>','<script src="../modelo.js?v=3"></script>\n<script src="../modelo-b.js?v=1"></script>')
# campo
r("for(const x of[-21.5,21.5]){g.beginPath();g.moveTo(px(x),pz(0));g.lineTo(px(x),pz(64));g.stroke()}g.lineWidth=9;for(const x of[-31,21.5]){g.beginPath();g.moveTo(px(x),pz(32));g.lineTo(px(x+9.5),pz(32));g.stroke()}","for(const l of[[-18.7,0,-18.7,66],[-21.7,10,-21.7,37.9],[-21.7,37.9,-29,37.9],[-21.7,10,-29,10],[-18.7,48.3,29,48.3],[20,9,29,9]]){g.beginPath();g.moveTo(px(l[0]),pz(l[1]));g.lineTo(px(l[2]),pz(l[3]));g.stroke()}")
r("L('#e0b64a',2.4)","L('#e59a2c',3.4)")
r("r(-31,0,31,70);","r(-29,0,29,80);");r("pz(44.5)","pz(50.2)",3);r("px(-31),","px(-29),");r("px(31),","px(29),")
r("'#3d8639':'#4b9642'","'#39803c':'#438a43'")
r("new THREE.Fog(col('#d5dce2'),60,210)","new THREE.Fog(col('#cbd4db'),24,112)")
r("col('#8f8a72')","col('#7d8570')")
# equipaciones
cut("const EQ=","\n","const EQ={H:{c:'#d8142c',s:'70,0,12',p:'#cf1229',m:'#c41026',b:'#f4f1ea',u:'#3a3a40',r:'#f0eeee',n:'#ffffff'},V:{c:'#f5f6f8',s:'110,120,150',p:'#f1f2f5',m:'#f0f1f4',b:'#ef8f7c',u:'#35323a',r:'#d3263c',n:'#d3263c'},P:{c:'#86d552',s:'20,70,10',p:'#23262b',m:'#a3322f',b:'#3a3d44',u:'#35323a',r:'#23262b',n:'#23262b'}};")
r("if(e=='H'&&esc_.width){g.globalCompositeOperation='multiply';g.drawImage(esc_,X(.050),Y(1.112),88,88);g.globalCompositeOperation='source-over'}","if(e=='H'&&esc_.width){g.save();g.beginPath();g.arc(X(.050)+44,Y(1.112)+44,45,0,7);g.clip();g.drawImage(esc_,X(.050),Y(1.112),88,88);g.restore()}") if s.count("g.globalCompositeOperation='multiply';g.drawImage(esc_") else None
r("const k=a*255/150,l=Math.max(0,k-1.0);return","const k=a*255/150,l=Math.max(0,k-1.0);if(k>1.57)return[.80*(k-.82),.60*(k-.82),.20*(k-.82)];return")
cut("const J={M:","\nconst bt=","""const J={D:jugador('D','H',10,'Diego','diego','#4b302b',PIEL_D,CARA_D),R:jugador('R','H',8,'Rubén','ruben','#25252c',PIEL_R,CARA_R),L:jugador('L','H',7,'Alex','alex','#b47a40',PIEL_L,CARA_L),A:jugador('A','H',12,'Adrián','rizos','@PA@',PIEL_A,CARA_A),S:jugador('S','H',18,'Marcos','marcos','#5d4232',PIEL_S,CARA_S),M:jugador('M','H',2,'Mateo','mateo','#45302a',PIEL_M,CARA_M),J:jugador('J','H',11,'Jaime','jaime','#6d4632',PIEL_J,CARA_J),C:jugador('C','H',4,'Marco','marco','#33271f',PIEL_C,CARA_C),K:jugador('K','P','','','corto','#2a1d17','#e0a57c',0,'#3c2415'),
v2:jugador('v2','V',2,'','flequi','#2b1f1a','#eaa97c',0,'#4a2a14'),v4:jugador('v4','V',4,'','corto','#241b19','#e6a173',0,'#3c2415'),v5:jugador('v5','V',5,'','lado','#3a271c','#f0b48a',0,'#5a3b1c'),v8:jugador('v8','V',8,'','corto','#1f1815','#dfa074',0,'#3c2415'),v10:jugador('v10','V',10,'','corto','#1c1614','#8a5a3c',0,'#2c1a10')};
// coleta de la defensa
{const m=new THREE.Mesh(new THREE.SphereGeometry(.034,12,10),mat('#2b1f1a'));m.scale.set(1,2.5,1);m.position.set(0,.045,-.135);m.rotation.x=.35;J.v2.ci.add(entinta(m))}""")
a=open('/home/claude/hergar-live/gol3d/2026-11-07-miguel/index.html').read();m=re.search(r"'Adrián','(\w+)','(#\w+)'",a);print('adrian',m.groups());r("'rizos','@PA@'",f"'{m.group(1)}','{m.group(2)}'")
# entorno: campo entre niebla, cerramiento gris, postes blancos, arboles sin hojas
cut("const aren=","// seto y arboles","""caja(0,.5,-6.2,76,1.0,.25,liso('#66727a'));caja(33.4,.5,34,.25,1.0,96,liso('#66727a'));caja(0,1.1,-15,90,2.2,.2,liso('#b5ab90'));
{const b=mat('#8d979d');for(const y of[1.25,1.6]){const q=cil(.03,76,b,0,y,-6.2,6);q.rotation.z=Math.PI/2;S.add(q);const p=cil(.03,96,b,33.4,y,34,6);p.rotation.x=Math.PI/2;S.add(p)}for(let i=0;i<20;i++)S.add(cil(.03,.7,b,-38+i*4,1.3,-6.2,6));for(let i=0;i<24;i++)S.add(cil(.03,.7,b,33.4,1.3,-12+i*4,6))}
{const w=mat('#e3e8ea');for(let i=0;i<13;i++)S.add(cil(.07,7.5,w,35.2,3.75,-4+i*6.6,8));for(let i=-4;i<5;i++)S.add(cil(.05,7,mat('#7c868c'),i*7.5,3.5,-7.4,8));
 const malla=red.clone();malla.needsUpdate=true;malla.wrapS=malla.wrapT=THREE.RepeatWrapping;malla.repeat.set(34,4);const mv=new THREE.Mesh(new THREE.PlaneGeometry(62,6.8),new THREE.MeshBasicMaterial({map:malla,transparent:true,opacity:.10,side:2,depthWrite:false}));mv.position.set(0,3.6,-7.4);S.add(mv)}
{const p7=(x,z,a,w=2.9,h=2)=>{const G=new THREE.Group(),m=mat('#eceeee');G.add(cil(.05,h,m,-w,h/2,0,10),cil(.05,h,m,w,h/2,0,10));const t=cil(.05,2*w+.1,m,0,h,0,10);t.rotation.z=Math.PI/2;G.add(t);for(const s of[-w,w]){const c=cil(.035,h*1.15,m,s,h/2,-.62,8);c.rotation.x=.55;G.add(c)}const tx=red.clone();tx.needsUpdate=true;tx.wrapS=tx.wrapT=THREE.RepeatWrapping;tx.repeat.set(4,1.5);const n=new THREE.Mesh(new THREE.PlaneGeometry(2*w,h*1.12),new THREE.MeshBasicMaterial({map:tx,transparent:true,opacity:.45,side:2,depthWrite:false}));n.position.set(0,h/2,-.62);n.rotation.x=.55;G.add(n);G.position.set(x,0,z);G.rotation.y=a;S.add(G)};
 p7(12.5,-4.6,0);p7(31.6,33,-Math.PI/2,3.66,2.44);
 // marquesinas de los banquillos, en la banda de la camara
 const cr=new THREE.MeshLambertMaterial({color:col('#dfe8ea'),transparent:true,opacity:.5,side:2}),al=mat('#dfe4e6');for(const z of[43,54]){const q=new THREE.Mesh(new THREE.CylinderGeometry(1.9,1.9,7,18,1,true,0,Math.PI*.62),cr);q.rotation.set(Math.PI/2,0,0);q.rotation.order='YXZ';q.position.set(-33.4,.1,z);S.add(q);for(const e of[-3.5,0,3.5])S.add(cil(.04,1.9,al,-35.2,.95,z+e,8));caja(-34.6,.42,z,.5,.08,6.6,liso('#8d979d'))}}
for(const[x,z]of[[37.5,8],[37.5,48],[-38,4],[-38,60]]){const m=mat('#8d979d');S.add(cil(.13,14,m,x,7,z,10));for(const d of[-1.1,-.35,.4,1.15])entinta(caja(x,13.9,z+d,.35,.42,.6,mat('#d9dee2')))}
""")
r("[['#27452c','#5d8443'],['#33502c','#7b9a4a'],['#3b5436','#8ba463']]","[['#868b8b','#b1b6b6'],['#8f8d87','#b9b6ae'],['#818a8b','#abb4b6']]")
cut(" for(const[x,z,k]of[[4.5,-14,.62]","\n"," for(const[x,z,k]of[[-32,-19,1.3],[-24,-22,1.5],[-17,-18,1.2],[-9,-21,1.45],[-2,-19,1.25],[5,-22,1.5],[12,-18,1.3],[19,-21,1.4],[27,-19,1.3],[35,-16,1.3],[43,-6,1.3],[44,6,1.45],[43,17,1.2],[45,28,1.4],[43,39,1.25],[45,50,1.4],[42,62,1.3],[-46,10,1.3],[-47,26,1.4],[-46,44,1.3],[-44,62,1.4],[-26,80,1.3],[-8,82,1.4],[10,80,1.3],[27,79,1.4]]){const H=cil(.11*k,4.2*k,tro,x,2.1*k,z,8);H.castShadow=false;S.add(H);mata(x,4.9*k,z,1.75*k,2.7*k,95,ver[(az()*3)|0],.62*k)}")
r("'#8fa3b8'","'#a3b4c4'");r("'#b9c6d2'","'#bccad5'");r("'#dbe1e6'","'#cfd8de'");r("'#e9ecee'","'#d2dae0'")
r("for(let i=0;i<11;i++)nube(i*188+az()*90,506-az()*12,.2+az()*.3);for(let i=0;i<7;i++)nube(i*300+az()*150,310+az()*110,.12+az()*.16);","g.filter='none';")
# GOLPEOS
cut("// Miguel: casi parado tras el recorte","\nfor(const k in GOL){const o=GOL[k],n=","""// Alex, en largo con la derecha; Diego, con la izquierda; Ruben, de volea con la izquierda (plantilla de derecha, en espejo)
{const corta=(o,f)=>{for(const q of['pg','pa','c']){const a0=kf(o[q],0)[0];o[q]=o[q].map(e=>{e=[...e];if(e[0]<0)e[1]=a0+(e[1]-a0)*f;return e})}return o},m=K=>K.map(([t,a,l,...r])=>[t,a,-l,...r]),g=GOL.G;
GOL.L=corta(Object.assign({},g,{t:.83,b:[13.2,39.75],d:[-13,-14.45],ini:-.5,fin:[.5,.95]}),.62);
GOL.D=corta(Object.assign({},g,{t:5.55,b:[-9.75,7.7],d:[.15,-.99],giro:-.30,ini:-.46,fin:[.45,.9],pie:1,pg:m(g.pg),pa:m(g.pa),c:m(g.c),x:g.x.map(([t,a,l,i,w])=>[t,-a,-l,i,-w]),bd:g.bi,bi:g.bd}),.72);for(const q of['pg','pa','c'])GOL.D[q]=GOL.D[q].map(([t,a,l,...r])=>[t,a,l+.42*cl((-t-.1)/.24,0,1),...r])}
GOL.R={t:2.467,b:[.2,25.3],d:[-.17,-.98],giro:0,pie:0,ini:-.5,fin:[.5,1.0],
 pg:[[-.34,-1.02,.02,.10,.4],[-.2,-.98,.05,.34,1.0],[-.09,-.60,.04,.60,.8],[0,-.19,0,.80,.35],[.07,-.04,0,.92,.1],[.2,-.14,0,.62,.3],[.40,-.36,.03,.10,0],[1.2,-.36,.03,.08,0]],
 pa:[[-.34,-.62,-.17,.08,0],[.40,-.62,-.17,.08,0],[1.2,-.60,-.17,.08,0]],
 c:[[-.34,-.80,-.10,.72],[-.1,-.72,-.11,.73],[0,-.67,-.11,.745],[.1,-.63,-.11,.75],[.40,-.52,-.09,.74],[1.2,-.46,-.07,.745]],
 x:[[-.34,0,0,.12,0],[-.14,-.22,-.06,-.08,.22],[0,.12,-.10,-.26,-.12],[.1,.24,-.06,-.28,-.25],[.4,.05,0,.08,0],[1.2,0,0,.08,0]],
 bd:[[-.34,.1,.6,-.7],[-.12,.4,1.2,-.5],[0,.5,1.35,-.4],[.15,.2,1.2,-.5],[.5,0,.5,-.6],[1.2,0,.15,-.4]],
 bi:[[-.34,-.1,.6,-.7],[-.12,-.5,1.1,-.6],[0,-.6,1.3,-.4],[.15,-.3,1.2,-.5],[.5,0,.5,-.6],[1.2,0,.15,-.4]]};
{const o=GOL.R,m=K=>K.map(([t,a,l,...r])=>[t,a,-l,...r]);o.pie=1;o.pg=m(o.pg);o.pa=m(o.pa);o.c=m(o.c);o.x=o.x.map(([t,g,l,i,w])=>[t,-g,-l,i,-w]);[o.bd,o.bi]=[o.bi,o.bd]}delete GOL.G;delete GOL.S;""")
r("DT=new THREE.Vector3(GOL.M.d[0],0,GOL.M.d[1])","DT=new THREE.Vector3(.5,0,-.866)")
r("em=paso(11.27,11.37,t)*(1-.75*paso(11.45,11.9,t))","em=paso(6.42,6.52,t)*(1-.75*paso(6.62,7.05,t))")
# PORTERO: no llega, lanza la pierna izquierda y cae sentado
r("dv=k=='K'?paso(10.55,11.0,t):0;","dv=k=='K'?paso(5.78,6.02,t):0,cae=k=='K'?paso(6.08,6.45,t):0;")
cut("  if(k=='A'){const w=","\n","")
cut("  if(k=='K'){const pr=","\n","  if(k=='K'){const pr=paso(4.4,5.2,t)*(1-dv);hy=lerp(hy-.02-.13*pr,lerp(.66,.15,cae),dv);inc=lerp(.45+.1*pr,lerp(-.15,.12,cae),dv);ry=lerp(ry,-.25,dv);lad+=.10*pr;brz[1]=[lerp(-.75-.3*pr,-.35,dv),lerp(.55+.2*pr,lerp(1.75,.8,cae),dv),lerp(-.7,-.15,dv)];brz[0]=[lerp(-.75-.3*pr,lerp(-1.25,.3,cae),dv),lerp(.55+.2*pr,lerp(.15,.8,cae),dv),lerp(-.7,-.45,dv)];tw=.30*dv*(1-.6*cae)}")
r("lad+.42*dv*(1-.6*paso(11.2,11.9,t))","lad+.30*dv*(1-.55*cae)")
r("[[-.28,-1.62,.06],[-.75,.62,1.75]].forEach","[[lerp(.05,-.8,cae),lerp(-.34,-.6,cae),lerp(.12,1.8,cae)],[lerp(-.55,-.3,cae),lerp(.95,1.2,cae),.08]].forEach")
# CAMARAS
cut("const FOCO=","\n","const FOCO={heroe:'D',lado:'D',cerca:'R',robo:'L'},CAMS={tele:['📺 Modo tele','El gol contado con varias cámaras. Solo hay que mirar.'],grada:['Desde la grada','Arrastra para girar alrededor de la jugada. Con dos dedos, acercas o alejas.'],D:['Ojos de Diego','Lo que ve Diego. Arrastra para mirar a los lados; al soltar, vuelve al balón.'],R:['Ojos de Rubén','Lo que ve Rubén. Arrastra para mirar a los lados; al soltar, vuelve al balón.'],K:['Ojos del portero','Lo que ve el portero. Arrastra para mirar a los lados; al soltar, vuelve al balón.'],B:['Tras el balón','La cámara persigue al balón. Arrastra para girar.'],robo:['Cerca de Alex',''],heroe:['Diego encara al portero',''],lado:['El tiro de Diego',''],cerca:['La volea de Rubén',''],red:['Desde la portería',''],salva:['Junto al portero','']};")
cut("const TELE=","\n","const TELE=[['robo',0,1.25,.7],['grada',1.1,2.15,.9],['cerca',1.95,2.85,.5],['grada',2.65,4.15,1],['heroe',3.95,5.72,.55],['red',5.45,7.1,.42],['cerca',2.05,2.9,.28],['lado',4.95,5.95,.27],['salva',5.3,6.9,.35],['grada',3.4,7.4,.8]];")
r("if(k=='grada'){const G=pos('M',t)","if(k=='grada'){const G=pos('D',t)")
cut(" else if(k=='heroe'){"," else if(k=='salva'){"," else if(k=='heroe'){const p=J.D.g.position,u=paso(4.6,5.4,t);v3.set(lerp(p.x,GOL.D.b[0],.3*u),.66,lerp(p.z,GOL.D.b[1],.3*u));mira.lerp(v3,corte?1:1-Math.exp(-dt*8));C.position.set(lerp(-11.4,-13.1,paso(4,5.3,t)),1.05,lerp(9.6,5.2,paso(4.0,5.5,t)));C.lookAt(mira);fov=as<1?56:44}\n else if(k=='robo'){const p=J.L.g.position,b=pos('B',t),q=.3*(1-paso(1.2,3.5,Math.hypot(b[0]-p.x,b[2]-p.z)));v3.set(lerp(p.x,b[0],q),.75,lerp(p.z,b[2],q));mira.lerp(v3,corte?1:1-Math.exp(-dt*7));C.position.set(mira.x-3.7,1.1,mira.z-1.5);C.lookAt(mira);fov=as<1?58:46}\n")
cut(" else if(k=='salva'){","\n"," else if(k=='salva'){const b=pos('B',t);mira.lerp(v3.set(lerp(-4.6,b[0],.25),.72,lerp(3.6,b[2],.15)),corte?1:1-Math.exp(-dt*9));C.position.set(.3,1.05,6.2);C.lookAt(mira);fov=as<1?50:40}")
r("else if(k=='lado'){const p=J.M.g.position","else if(k=='lado'){const p=J.D.g.position")
r("const p=J.O.g.position,b=pos('B',t);v3.set(lerp(p.x,b[0],.25),.78,lerp(p.z,b[2],.25))","const p=J.R.g.position,b=pos('B',t),q=.25*(1-paso(1.5,4,Math.hypot(b[0]-p.x,b[1]-1,b[2]-p.z)));v3.set(lerp(p.x,b[0],q),.86,lerp(p.z,b[2],q))")
r("C.position.set(mira.x+1.5,1.05,mira.z-3.1)","C.position.set(mira.x-3.1,1.1,mira.z-2.0)")
r("C.position.set(1.6,1.0,-1.5)","C.position.set(-1.9,.95,-1.0)");r("lerp(b[0],-3.0,.45),lerp(b[1]+.5,.7,.3),lerp(b[2],3.2,.35)","lerp(b[0],-5.5,.40*(1-paso(5.95,6.3,t))),lerp(b[1]+.35,.8,.4),lerp(b[2],5,.40*(1-paso(5.95,6.3,t)))")
r("a=paso(4.9,5.6,t),n=1,an=lerp(lerp(-.2,-1.15,a),lerp(.95,-.15,paso(8.5,9.4,t)),paso(6.3,7.4,t))","n=1,an=lerp(lerp(.75,.10,paso(2.3,2.8,t)),-.75,paso(5.0,5.7,t))")
r("t<10.6)","t<5.85)");r("const w=k=='M'?paso(10.15,10.5,t):0;","const w=k=='D'?paso(5.5,5.85,t):0;")
r("1-paso(10.55,10.8,t):1","1-paso(5.8,6.05,t):1")
cut("  if(k=='M'){m.x=lerp(","\n","  if(k=='D'){m.x=lerp(m.x,1.5,w*.4);m.z=lerp(m.z,0,w*.4)}")
r("if(k=='M'||k=='C'){const q=k=='M'?10.2:7.55,","if(k=='D'||k=='R'){const q=k=='D'?5.55:2.467,")
r("roll=.30*paso(10.6,10.95,t)*(1-.6*paso(11.2,11.9,t))","roll=.16*paso(5.85,6.1,t)*(1-.6*paso(6.4,6.9,t))")
cut("const ROT=","\n","const ROT=[[0,'El pase largo','Alex la pone larga hacia el ataque'],[1.9,'La asistencia','Rubén, de volea, deja a Diego camino del gol'],[3.3,'Diego gana la carrera','Se lleva el balón y deja atrás a la defensa'],[4.5,'El uno contra uno','Encara al portero por la izquierda'],[5.3,'El tiro','De izquierda y cruzado'],[6.3,'¡Gol de Diego!','Al palo largo, a media altura']];")
r("seg>6?'Repetición: '","seg>5?'Repetición: '")
r("Math.max(.8*paso(7.3,7.5,t)*(1-paso(8.2,8.5,t)),paso(8.9,9.1,t)*(1-paso(11.0,11.3,t)))","Math.max(.8*paso(1.9,2.2,t)*(1-paso(2.6,2.85,t)),paso(4.7,5.0,t)*(1-paso(6.4,6.7,t)))")
r("else if(t>=12)t=k=='C'?4.9:k=='K'?7.6:T0;","else if(t>=7)t=k=='D'?2.3:k=='R'?1.0:k=='K'?3.8:T0;")
VID=open('/tmp/k4').read().strip()
s=re.sub(r"fetch\('../../videos/[^']+'\)",f"fetch('../../{VID}')",s)
hx=lambda n:'#%02x%02x%02x'%tuple(int(x) for x in cv2.imread(n+'_cara.jpg')[8,8][::-1])
b=lambda f,m:f"data:{m};base64,"+base64.b64encode(open(f,'rb').read()).decode()
n=dict(D='diego',R='ruben',L='alex',A='adrian',S='marcos',M='mateo',J='jaime',C='marco')
caras="const "+",".join(f"CARA_{k}='{b(v+'_cara.jpg','image/jpeg')}',PIEL_{k}='{hx(v)}'" for k,v in n.items())+f",ESCUDO='{b('escudo.png','image/png')}';"
D='a4/pub';os.makedirs(D,exist_ok=True);open(D+'/caras.js','w').write(caras)
for f in('modelo.js','modelo-b.js'):shutil.copy(f,D)
shutil.copy('pub4/three.min.js',D);open('a4/visor.html','w').write(s)
e=s
for a,c in(('../three.min.js','three.min.js'),('../modelo.js?v=3','modelo.js'),('../modelo-b.js?v=1','modelo-b.js'),('caras.js?v=1','caras.js'),(f'../../{VID}','real.mp4'),('<title>El gol desde dentro</title>','<title>Boceto gol de Diego al Navega en 3D</title>\n<meta name="claude:search" content="Boceto de una repetición 3D de un gol de fútbol con jugadores de dibujo anime: se reproduce la jugada y se cambia de cámara (grada, ojos de los jugadores, tras el balón), girando con el dedo y comparando con el vídeo real.">')):
    assert a in e,a;e=e.replace(a,c)
open(D+'/index.html','w').write(e);shutil.copy('/home/claude/hergar-live/'+VID,D+'/real.mp4')
j=e[e.rindex('<script>')+8:e.rindex('</script>')];open('/tmp/j.js','w').write(j);print(subprocess.run(['node','--check','/tmp/j.js'],capture_output=True,text=True).stderr[:600])
