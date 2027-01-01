import base64,cv2,os,shutil,re,subprocess
# parte de la pagina base del gol de Alex
T_='/home/claude/hergar-live/gol3d/taller/graficos/base/';s=open(T_+'2026-11-15-alex.txt').read();GENTE=open('a7/gente.txt').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
cut('const DATOS=','\n',open('a8/data.js').read())
r('T0=0,T1=9.5,V0=0','T0=2.9,T1=11.4,V0=0');r('min="0" max="9.5" step="0.01" value="0"','min="2.9" max="11.4" step="0.01" value="2.9"')
# tarde de invierno: cielo con claros dorados
r("new THREE.Fog(col('#cdd6dd'),45,210)","new THREE.Fog(col('#d6d4d0'),45,210)")
r("new THREE.DirectionalLight(col('#fdf6ea'),.58)","new THREE.DirectionalLight(col('#fdf6ea'),.58)")
# campo: 53 m de ancho, lineas de F7 en azul
i=s.index("for(const l of[[-20.5,0,-20.5,34.7]");j=s.index("}",s.index("g.stroke()",i))+1
s=s[:i]+"for(const l of[[-17,0,-17,80],[17,0,17,80],[-26.7,40,-17,40],[17,40,26.7,40],[-26.7,8,-15,8],[26.7,8,15,8],[-26.7,32,-15,32],[26.7,32,15,32],[-15,8,-15,32],[15,8,15,32]]){g.beginPath();g.moveTo(px(l[0]),pz(l[1]));g.lineTo(px(l[2]),pz(l[3]));g.stroke()}"+s[j:]
i=s.index("for(const l of[[-17,0");k=s.rindex("L('#",0,i);e=s.index(")",k);print(s[k:e+1]);s=s[:k]+"L('#3f6fa8',3.0)"+s[e+1:]
r("r(-31,0,31,91);","r(-26.7,0,26.7,92);");r("pz(45.4)","pz(46)",3);r("px(-31),","px(-26.7),");r("px(31),","px(26.7),")
r("'#3f8236':'#47893b'","'#3e7a3a':'#45813f'");r("col('#8f9468')","col('#93886c')")
cut("const EQ=","\n","const EQ={H:{c:'#f6f6f4',s:'120,135,165',p:'#cf1f33',m:'#d21f33',b:'#f0efe9',u:'#35323a',r:'#e9e9ea',n:'#1f2547'},V:{c:'#232f5c',s:'4,6,24',p:'#f1f2f5',m:'#1d2130',b:'#f4633f',u:'#35323a',r:'#e9ecf4',n:'#f4f6fa'},P:{c:'#5fe02c',s:'20,80,0',p:'#20232a',m:'#20232a',b:'#e9e8e2',u:'#35323a',r:'#20232a',n:'#20232a'}};")
a=''.join(open(T_+f).read() for f in sorted(os.listdir(T_)))
def quien(n):
    m=re.search(rf"jugador\('\w+','H',(\d+),'{n}','(\w+)','(#\w+)'",a);print(n,m.groups());return m.groups()
J=dict(O='Óscar',A='Adrián',H='Martín',W='Mario',N='Mingo');n=dict(O='oscar',A='adrian',H='martin',W='mario',N='mingo');t=[]
for k,v in J.items():
    d,e,co=(5,'mingo','#2a201d') if k=='N' else quien(v);t.append(f"{k}:jugador('{k}','H',{d},'{v}','{e}','{co}',PIEL_{k},CARA_{k})")
t.append("K:jugador('K','P','','','corto','#1f1815','#dfa074',0,'#3c2415')")
for k,num,e,co,p in(('v3',3,'corto','#1f1815','#dfa277'),('v4',4,'lado','#2b1f1a','#eaa97c'),('v6',6,'flequi','#2a1d17','#e6a173'),('v8',8,'flequi','#201816','#dfa074'),('v10',10,'lado','#6a4a30','#f0b48a'),('v11',11,'corto','#241b19','#d99a6c'),('v12',12,'corto','#2b1f1a','#e9aa7e'),('v14',14,'flequi','#1c1614','#e6a173'),('v17',17,'flequi','#2b1f1a','#eaa97c')):t.append(f"{k}:jugador('{k}','V',{num},'','{e}','{co}','{p}',0,'#3c2415')")
cut("const J={A:","\nconst bt=","const J={"+",\n".join(t)+"};\n// coletas de dos rivales\nfor(const k of['v6','v17']){const m=new THREE.Mesh(new THREE.SphereGeometry(.034,12,10),mat('#2b1f1a'));m.scale.set(1,2.5,1);m.position.set(0,.045,-.135);m.rotation.x=.35;J[k].ci.add(entinta(m))}")
# entorno: edificio blanco con mural azul tras la porteria, valla, muro de ladrillo y tapia
i=s.index("{const q=mat('#8d979d');for(let i=-7;i<=9;i++)");j=s.index("// seto y arboles",i)
s=s[:i]+"""{const t=lienzo(2048,560,g=>{g.fillStyle='#d9dad6';g.fillRect(0,0,2048,560);for(let i=0;i<500;i++){g.fillStyle=`rgba(${az()>.5?'255,255,255':'90,96,100'},${az()*.06})`;g.fillRect(az()*2048,az()*560,20+az()*90,4+az()*20)}
 g.fillStyle='#c3c6c4';g.fillRect(0,196,2048,12);for(let i=0;i<11;i++){const x=18+i*186;g.fillStyle='#aeb0a4';g.fillRect(x,110,168,76);g.fillStyle='#d8d6bf';g.fillRect(x+5,115,158,66);g.fillStyle='rgba(120,126,120,.45)';g.fillRect(x+5,115,158,20);g.fillStyle='#e6e7e4';g.fillRect(x+(i%2?112:52),110,8,76)}
 // mural de formas azules
 sem=31;for(let i=0;i<13;i++){const x=330+i*96,h=120+az()*80,w=58+az()*34;g.fillStyle=['#8fc4de','#79b4d6','#a5d0e4'][i%3];g.strokeStyle='#4f7f9c';g.lineWidth=5;g.beginPath();g.moveTo(x,560);g.quadraticCurveTo(x-22,560-h*.7,x+w*.3,560-h);g.quadraticCurveTo(x+w*.8,560-h*1.1,x+w,560-h*.55);g.quadraticCurveTo(x+w*1.1,560-h*.2,x+w*.8,560);g.fill();g.stroke();if(i%3==1){g.fillStyle='#e0c26a';g.beginPath();g.ellipse(x+w*.5,560-h*.45,w*.2,h*.14,.4,0,7);g.fill()}}
 g.fillStyle='rgba(60,64,70,.25)';g.fillRect(0,548,2048,12)}),m=new THREE.MeshLambertMaterial({map:t}),o=liso('#d0d2ce');const c=new THREE.Mesh(new THREE.BoxGeometry(21,5.7,9),[o,o,o,o,m,o]);c.position.set(-1.9,2.85,-8.4);S.add(c);const q=caja(-1.9,5.85,-8.4,21.6,.3,9.6,liso('#b9bcba'));caja(10.9,1.55,-6.3,4.6,3.1,4,liso('#dcdcd8'));caja(-14.6,1.35,-5.6,4.2,2.7,2.6,liso('#e2e3df'));
 const k=caja(.2,.5,-3.45,4.2,1.05,.06,mat('#f0f0ec'));k.rotation.x=-.22;caja(-.2,.55,-3.40,3.0,.16,.04,liso('#4a4f58')).rotation.x=-.22}
// muro de ladrillo rojo y tapia ocre hacia la izquierda, con la valla
{const t=ruido(512,128,'#8f3a34',g=>{for(let y=0;y<128;y+=9)for(let x=(y/9%2)*12;x<512;x+=24){g.fillStyle=`rgba(${az()>.5?'200,110,90':'60,16,16'},${.08+az()*.14})`;g.fillRect(x,y,22,8)}});caja(-21.5,1.15,-4.6,10,2.3,.3,new THREE.MeshLambertMaterial({map:t}));for(let i=0;i<3;i++)caja(-18.4-i*2.9,.85,-4.2,2.7,1.5,.2,liso('#e4e5e2'));
 const o=ruido(1024,128,'#c9a873',g=>{for(let i=0;i<700;i++){g.fillStyle=`rgba(${az()>.5?'240,220,180':'110,80,50'},${az()*.10})`;g.fillRect(az()*1024,az()*128,10+az()*40,2+az()*9)}g.fillStyle='#9a5a48';g.fillRect(0,104,1024,24)});o.wrapS=THREE.RepeatWrapping;o.repeat.x=6;const m=new THREE.MeshLambertMaterial({map:o});caja(-30.4,1.2,38,.3,2.4,85,m);caja(-28,1.2,-4.6,5,2.4,.3,m);caja(-32.5,1.7,22,4,3.4,6,liso('#dedcd6'));caja(-30.45,1.25,22,.2,2.5,3,liso('#7c2f38'));caja(-32.5,3.5,22,4.6,.3,6.8,liso('#a8573f'));
 const b=mat('#39413f');for(let i=-9;i<=9;i++)S.add(cil(.045,7,b,i*4.1,3.5,-3.75,6));const malla=red.clone();malla.needsUpdate=true;malla.wrapS=malla.wrapT=THREE.RepeatWrapping;malla.repeat.set(44,4.5);const mv=new THREE.Mesh(new THREE.PlaneGeometry(74,7),new THREE.MeshBasicMaterial({map:malla,transparent:true,opacity:.07,side:2,depthWrite:false}));mv.position.set(0,3.5,-3.75);S.add(mv)}
// valla de la banda de la camara, con sus postes
{const b=mat('#5a625f');for(const y of[.35,.85,1.3]){const q=cil(.02,90,b,32.4,y,40,5);q.rotation.x=Math.PI/2;S.add(q)}for(let i=0;i<31;i++)S.add(cil(.045,1.4,mat('#8d979d'),32.4,.7,-4+i*3,6))}
for(const[x,z]of[[34,12],[34,48],[34,80]]){const m=mat('#8d979d');S.add(cil(.13,14,m,x,7,z,10));for(const d of[-1.1,-.35,.4,1.15])entinta(caja(x,13.9,z+d,.35,.42,.6,mat('#d9dee2')))}
// porterias de F7 en las bandas y banderines
{const p7=(x,z,a,w=2.9,h=2)=>{const G=new THREE.Group(),m=mat('#eceeee');G.add(cil(.05,h,m,-w,h/2,0,10),cil(.05,h,m,w,h/2,0,10));const t=cil(.05,2*w+.1,m,0,h,0,10);t.rotation.z=Math.PI/2;G.add(t);for(const s of[-w,w]){const c=cil(.035,h*1.15,m,s,h/2,-.62,8);c.rotation.x=.55;G.add(c)}const tx=red.clone();tx.needsUpdate=true;tx.wrapS=tx.wrapT=THREE.RepeatWrapping;tx.repeat.set(4,1.5);const n=new THREE.Mesh(new THREE.PlaneGeometry(2*w,h*1.12),new THREE.MeshBasicMaterial({map:tx,transparent:true,opacity:.45,side:2,depthWrite:false}));n.position.set(0,h/2,-.62);n.rotation.x=.55;G.add(n);G.position.set(x,0,z);G.rotation.y=a;S.add(G)};p7(28,20,-Math.PI/2);p7(-28,20,Math.PI/2);p7(28,62,-Math.PI/2);
 for(const x of[-26.7,26.7]){S.add(cil(.02,1.5,mat('#e8d24a'),x,.75,0,8));const b=new THREE.Mesh(new THREE.PlaneGeometry(.30,.42),new THREE.MeshLambertMaterial({color:col('#e6f01e'),side:2}));b.position.set(x+.16,1.3,0);S.add(b)}}
"""+GENTE+""" for(let i=0;i<20;i++)pone(33.6+az()*.9,6+i*2.6+az()*1.8,-Math.PI/2);pone(11.5,-3.2,0);pone(13.2,-3.4,0)}
"""+s[j:]
i=s.index("const ver=[[");j=s.index("\n",i);s=s[:i]+"const ver=[['#6a5a4c','#93816b'],['#5f5248','#877560'],['#4c5a3c','#75814f'],['#70604f','#9a866d']];"+s[j:]
cut(" for(const[x,z,rx,ry]of[[-17.5,-9","\n"," for(const[x,z,k]of[[-18,-13,1.3],[-23,-12,1.5],[-28,-14,1.3],[-34,-10,1.4],[-37,-2,1.2],[-38,8,1.4],[-37,34,1.3],[-38,46,1.5],[-37,60,1.3],[-38,74,1.4],[15,-14,1.1],[21,-13,1.3],[28,-12,1.2],[40,-4,1.2],[42,14,1.3],[41,32,1.2],[43,52,1.4],[41,72,1.2],[-24,99,1.3],[-6,101,1.2],[12,99,1.4],[30,100,1.2]]){const H=cil(.13*k,3.4*k,tro,x,1.7*k,z,8);H.castShadow=false;S.add(H);mata(x,4.6*k,z,1.9*k,2.5*k,105,ver[(az()*4)|0],.72*k)}")
# GOLPEOS
g0=s.index("GOL.A=corta(");g1=s.index("}",s.index("bd:g.bi,bi:g.bd}),.72)",g0)+22)
print(s[g1-60:g1+10])
i=s.index("GOL.A=corta(");j=s.index("delete GOL.G",i)
s=s[:i]+"""GOL.A=corta(Object.assign({},g,{t:3.68,b:[-1.75,6.95],d:[-.15,-4.35],ini:-.5,fin:[.5,.95]}),.62);
GOL.v12=corta(Object.assign({},g,{t:5.45,b:[-1.75,3.2],d:[-6.05,.35],ini:-.46,fin:[.45,.9]}),.45);
GOL.v10=corta(Object.assign({},g,{t:6.05,b:[-7.8,3.55],d:[-.2,8.05],ini:-.46,fin:[.45,.9]}),.45);
const zu=q=>({pie:1,pg:m(q.pg),pa:m(q.pa),c:m(q.c),x:q.x.map(([t,a,l,i,w])=>[t,-a,-l,i,-w]),bd:q.bi,bi:q.bd});
GOL.O=corta(Object.assign({},g,zu(g),{t:8.72,b:[-8.2,14.75],d:[6.02,-11.01],ini:-.44,fin:[.5,1.0]}),.60)}"""+s[j:]
i=s.index("// Alex celebra de cara al campo");j=s.index("const mirar=",i)
s=s[:i]+"// Oscar celebra de cara al campo\n{const A=RUM.O,n0=Math.round((9.9-T0)/.02),f0=A[n0],F=f0+Math.atan2(Math.sin(.75-f0),Math.cos(.75-f0));for(let i=0;i<A.length;i++)A[i]+=(F-A[i])*paso(10.0,10.5,T0+i*.02)}\n"+s[j:]
r("DT=new THREE.Vector3(.95,0,-.31)","DT=new THREE.Vector3(.48,0,-.877)")
r("em=.0;","em=paso(10.10,10.20,t)*(1-.75*paso(10.32,10.7,t));")
r("dv=k=='K'?paso(7.62,7.9,t):0,cae=k=='K'?paso(7.86,8.15,t):0;","dv=k=='K'?paso(9.50,9.86,t):0,cae=k=='K'?paso(10.02,10.42,t):0;")
r("C_={A:8.45,D:8.55,U:8.6,L:8.7,S:8.8,M:8.9}[k]","C_={O:10.35,A:10.45,H:10.4,W:10.5,N:10.55}[k]");r("k=='A'||k=='D'?[0,1]:[k=='M'||k=='L'?0:1]","k=='O'||k=='H'?[0,1]:[k=='W'?0:1]")
# PORTERO: salta hacia su izquierda con los brazos arriba; el balon le pasa por encima
cut("  if(k=='K'){const pr=","\n","  if(k=='K'){const pr=paso(8.3,9.0,t)*(1-dv);hy=lerp(hy-.02-.13*pr,lerp(.98,.17,cae),dv);inc=lerp(.45+.1*pr,lerp(-.05,.28,cae),dv);ry=lerp(ry,.10,dv);px+=1.0*dv+.45*cae;brz[0]=[lerp(-.75-.3*pr,lerp(-2.5,-1.3,cae),dv),lerp(.55+.35*pr,lerp(-.05,1.2,cae),dv),lerp(-.7,-.2,dv)];brz[1]=[lerp(-.75-.3*pr,lerp(-2.95,-1.6,cae),dv),lerp(.55+.35*pr,lerp(-.10,1.1,cae),dv),lerp(-.7,-.1,dv)];tw=-.20*dv*(1-.6*cae)}")
r("lad-(.35+.85*cae)*dv","lad-(.55+.65*cae)*dv")
# CAMARAS
T=lambda q:f"Lo que ve {q}. Arrastra para mirar a los lados; al soltar, vuelve al balón."
cut("const FOCO=","\n","const FOCO={heroe:'O',lado:'O',cerca:'A',robo:'O'},CAMS={tele:['📺 Modo tele','El gol contado con varias cámaras. Solo hay que mirar.'],grada:['Desde la grada','Arrastra para girar alrededor de la jugada. Con dos dedos, acercas o alejas.'],O:['Ojos de Óscar','"+T('Óscar')+"'],A:['Ojos de Adrián','"+T('Adrián')+"'],K:['Ojos del portero','"+T('el portero')+"'],B:['Tras el balón','La cámara persigue al balón. Arrastra para girar.'],robo:['Óscar espera el rechace',''],heroe:['Cerca de Óscar',''],lado:['El disparo de Óscar',''],cerca:['El tiro de Adrián',''],red:['Desde la portería',''],salva:['Junto al portero','']};")
cut("const TELE=","\n","const TELE=[['cerca',2.9,4.25,.7],['grada',4.1,6.3,.95],['robo',6.15,7.95,.9],['heroe',7.8,9.0,.55],['red',8.95,10.45,.5],['heroe',10.25,11.35,.9],['lado',8.2,9.15,.25],['salva',9.1,10.5,.35],['grada',7.9,11.4,.85]];")
r("seg>7?'Repetición: '","seg>5?'Repetición: '")
r("const G=pos('A',t),b=pos('B',t),q=.45","const G=pos(t<5.6?'A':'O',t),b=pos('B',t),q=t<5.6?.45:lerp(.30,.0,paso(8.8,9.8,t))")
cut(" else if(k=='heroe'){","\n"," else if(k=='heroe'){const p=J.O.g.position,b=pos('B',t),u=.3*(1-paso(8.72,8.9,t)),f=paso(9.7,9.9,t);v3.set(lerp(p.x,b[0],u),.68,lerp(p.z,b[2],u));mira.lerp(v3,corte?1:1-Math.exp(-dt*8));C.position.set(mira.x+lerp(3.0,2.2,f),1.02,mira.z+lerp(-1.2,2.5,f));C.lookAt(mira);fov=as<1?54:44}")
cut(" else if(k=='robo'){","\n"," else if(k=='robo'){const p=J.O.g.position,b=pos('B',t),u=paso(6.9,7.6,t)*.2;v3.set(lerp(p.x,b[0],u),.82,lerp(p.z,b[2],u));mira.lerp(v3,corte?1:1-Math.exp(-dt*9));C.position.set(mira.x+1.9,1.25,mira.z+3.1);C.lookAt(mira);fov=as<1?58:46}")
cut(" else if(k=='salva'){","\n"," else if(k=='salva'){const b=pos('B',t),q=paso(9.5,9.9,t)*.5;mira.lerp(v3.set(lerp(-2.6,b[0],q),lerp(1.1,Math.min(2.2,b[1]),q),lerp(.8,Math.min(4,b[2]),q)),corte?1:1-Math.exp(-dt*9));C.position.set(1.9,1.15,5.9);C.lookAt(mira);fov=as<1?60:46}")
r("const p=J.D.g.position,b=pos('B',t)","const p=J.A.g.position,b=pos('B',t)");r("C.position.set(mira.x-2.6,1.0,mira.z-2.3)","C.position.set(mira.x-3.0,1.05,mira.z-1.3)")
r("else if(k=='lado'){const p=J.A.g.position","else if(k=='lado'){const p=J.O.g.position")
cut(" else if(k=='red'){","\n"," else if(k=='red'){const b=pos('B',t),q=.6*(1-paso(9.3,9.9,t));mira.lerp(v3.set(lerp(b[0],-7.5,q),lerp(b[1],1.0,q),lerp(b[2],14,q)),corte?1:1-Math.exp(-dt*12));C.position.set(1.5,.85,-1.3);C.lookAt(mira);fov=as<1?72:58}")
r("an=lerp(lerp(.9,.15,paso(2.1,2.9,t)),-1.15,paso(6.0,7.3,t))","an=lerp(lerp(.3,2.9,paso(5.6,6.5,t)),-.50,paso(7.5,8.4,t))")
r("t<7.7)","t<9.6)");r("const w=k=='A'?paso(7.5,7.8,t):0;","const w=k=='O'?paso(8.75,9.1,t):0;");r("1-paso(7.66,7.9,t):1","1-paso(9.6,9.9,t):1")
i=s.index("if(k=='A'){m.x=lerp(m.x,1,w*.5)");j=s.index("\n",i);s=s[:i]+"if(k=='O'){m.x=lerp(m.x,0,w*.4);m.z=lerp(m.z,0,w*.4)}"+s[j:]
r("if(k=='A'||k=='D'){const q=k=='A'?7.5:2.2,","if(k=='O'||k=='A'){const q=k=='O'?8.72:3.68,")
r("roll=-.20*paso(7.75,8.05,t)*(1-.6*paso(8.5,9,t))","roll=-.20*paso(9.6,9.9,t)*(1-.6*paso(10.5,11,t))")
cut("const ROT=","\n","const ROT=[[2.9,'El primer tiro','Adrián, de derecha, entre un bosque de piernas'],[4.2,'El rechace','Los defensas la sacan hacia la frontal'],[6.5,'Óscar espera','El balón le cae botando'],[8.25,'El disparo','De izquierda y sin pensárselo'],[9.35,'Por encima del portero','Salta, pero no llega'],[10.05,'¡Gol de Óscar!','Por el centro de la portería']];")
r("Math.max(.8*paso(1.8,2.0,t)*(1-paso(2.4,2.7,t)),paso(6.9,7.2,t)*(1-paso(8.3,8.6,t)))","Math.max(.8*paso(3.3,3.5,t)*(1-paso(4.0,4.3,t)),paso(8.1,8.4,t)*(1-paso(10.2,10.5,t)))")
r("else if(t>=9)t=k=='A'?2.6:k=='K'?5:T0;","else if(t>=10.9)t=k=='O'?6.4:k=='K'?8:T0;")
VID='videos/2026-11-28_villamayor_17_oscar_yk2r.mp4'
s=re.sub(r"fetch\('../../videos/[^']+'\)",f"fetch('../../{VID}')",s)
hx=lambda n:'#%02x%02x%02x'%tuple(int(x) for x in cv2.imread(n+'_cara.jpg')[8,8][::-1])
b=lambda f,m:f"data:{m};base64,"+base64.b64encode(open(f,'rb').read()).decode()
caras="const "+",".join(f"CARA_{k}='{b(v+'_cara.jpg','image/jpeg')}',PIEL_{k}='{hx(v)}'" for k,v in n.items())+f",ESCUDO='{b('escudo.png','image/png')}';"
D='a8/pub';os.makedirs(D,exist_ok=True);open(D+'/caras.js','w').write(caras);open('a8/base.html','w').write(s)
print(subprocess.run(['python3','a5/mejora.py','a8/base.html','a8/visor.html'],capture_output=True,text=True))
e=open('a8/visor.html').read();assert e.count('w3*.55')==1;e=e.replace('w3*.55','w3*(k=="O"?.9:.55)').replace('modelo.js?v=3','modelo.js?v=4').replace('modelo-b.js?v=1','modelo-b.js?v=4');open('a8/visor.html','w').write(e)
for f in('modelo.js','modelo-b.js'):shutil.copy('a8/gen/'+f,D)
shutil.copy('a5/pub/three.min.js',D)
for a,c in(('../three.min.js','three.min.js'),('../modelo.js?v=4','modelo.js'),('../modelo-b.js?v=4','modelo-b.js'),('caras.js?v=1','caras.js'),(f'../../{VID}','real.mp4'),('<title>El gol desde dentro</title>','<title>Boceto gol de Óscar al Villamayor en 3D</title>\n<meta name="claude:search" content="Boceto de una repetición 3D de un gol de fútbol con jugadores de dibujo anime: se reproduce la jugada y se cambia de cámara (grada, ojos de los jugadores, tras el balón), girando con el dedo y comparando con el vídeo real.">')):
    assert a in e,a;e=e.replace(a,c)
open(D+'/index.html','w').write(e);shutil.copy('/home/claude/hergar-live/'+VID,D+'/real.mp4')
