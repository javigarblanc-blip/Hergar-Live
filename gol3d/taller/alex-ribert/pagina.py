import base64,cv2,os,shutil,re,subprocess
# parte de la pagina base del gol de Alejandro; cielo gris del de Diego
T_='/home/claude/hergar-live/gol3d/taller/graficos/base/';s=open(T_+'2026-09-19-alejandro.txt').read();GR=open(T_+'2026-12-12-diego.txt').read();HE=open(T_+'2026-10-17-miguel.txt').read();GENTE=open('a7/gente.txt').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
cut('const DATOS=','\n',open('a7/data.js').read())
r('T0=0,T1=6.5,V0=1.3','T0=0,T1=9.5,V0=0');r('max="6.5"','max="9.5"')
# dia nublado, con claridad
r("new THREE.Fog(col('#d3e4ec'),55,220)","new THREE.Fog(col('#cdd6dd'),45,210)")
r("new THREE.DirectionalLight(col('#fff2dc'),.66);sol.position.set(10,26,-13)","new THREE.DirectionalLight(col('#fdf6ea'),.58);sol.position.set(12,26,-4)")
r("new THREE.HemisphereLight(col('#dfe9ff'),col('#c9c4b4'),.60)","new THREE.HemisphereLight(col('#e6ecf6'),col('#c4c6bd'),.66)")
k="// cielo pintado\n";i=HE.index(k);cut(k,"// JUGADORES",HE[i:HE.index("// JUGADORES",i)]);r("smoothstep(55.,220.,d)","smoothstep(45.,210.,d)")
# campo
i=s.index("for(const l of[[-18,0,-18,80]");j=s.index("}",s.index("g.stroke()",i))+1
s=s[:i]+"for(const l of[[-20.5,0,-20.5,34.7],[-20.5,34.7,-31,34.7],[-18.2,0,-18.2,66],[20.5,0,20.5,34.7],[20.5,34.7,31,34.7],[18.2,0,18.2,66],[-18.2,42.5,18.2,42.5]]){g.beginPath();g.moveTo(px(l[0]),pz(l[1]));g.lineTo(px(l[2]),pz(l[3]));g.stroke()}"+s[j:]
r("r(-29.4,0,29.4,92);","r(-31,0,31,91);");r("pz(46)","pz(45.4)",3);r("px(-29.4),","px(-31),");r("px(29.4),","px(31),")
r("'#3c8638':'#459040'","'#3f8236':'#47893b'");r("col('#c0aa74')","col('#8f9468')")
cut("const EQ=","\n","const EQ={H:{c:'#f6f6f4',s:'120,135,165',p:'#f3f3f1',m:'#d21f33',b:'#f4633f',u:'#d93a58',r:'#e9e9ea',n:'#1f2547'},V:{c:'#dc1a2e',s:'70,0,12',p:'#d4172b',m:'#f2f2f0',b:'#d9e9e2',u:'#35323a',r:'#f0eeee',n:'#ffffff'},P:{c:'#35d255',s:'0,70,20',p:'#20232a',m:'#20232a',b:'#f0efe9',u:'#35323a',r:'#20232a',n:'#20232a'}};")
a=HE+GR+s+open(T_+'2026-11-07-miguel.txt').read()
def quien(n):
    m=re.search(rf"jugador\('\w+','H',(\d+),'{n}','(\w+)','(#\w+)'",a);print(n,m.groups());return m.groups()
J=dict(A='Alex',D='Diego',U='Cubero',L='Carlos',S='Samuel',M='Miguel');n=dict(A='alex',D='diego',U='cubero',L='carlos',S='samuel',M='miguel');t=[]
for k,v in J.items():
    d,e,co=quien(v);t.append(f"{k}:jugador('{k}','H',{d},'{v}','{e}','{co}',PIEL_{k},CARA_{k})")
t.append("K:jugador('K','P','','','corto','#1f1815','#dfa074',0,'#3c2415')")
for k,num,e,co,p in(('v4',4,'corto','#2b1f1a','#eaa97c'),('v5',5,'lado','#3a271c','#e6a173'),('v10',10,'corto','#1f1815','#b9794f'),('v12',12,'corto','#241b19','#e9aa7e'),('v14',14,'flequi','#1c1614','#e6a173'),('v16',16,'rizos','#171210','#9c6442')):t.append(f"{k}:jugador('{k}','V',{num},'','{e}','{co}','{p}',0,'#3c2415')")
cut("const J={A:","\nconst bt=","const J={"+",\n".join(t)+"};")
# entorno: torres y red altas tras la porteria, casetas de rayas, edificio blanco y, al otro lado, el edificio rojo con publico
i=s.index("{const m=new THREE.MeshLambertMaterial({map:(()=>{const t=ruido(512,128,'#a3a39e'");j=s.index("// seto y arboles",i)
s=s[:i]+"""{const q=mat('#8d979d');for(let i=-7;i<=9;i++){const x=i*4.1+.8;for(const dx of[-.16,.16])S.add(cil(.05,6.6,q,x+dx,3.3,-4.2,6));for(let y=.6;y<6.5;y+=.95){const d=cil(.025,.72,q,x,y,-4.2,5);d.rotation.z=i%2?.62:-.62;d.castShadow=false;S.add(d)}}for(const y of[.2,3.4,6.5]){const b=cil(.05,66,q,4.9,y,-4.2,6);b.rotation.z=Math.PI/2;S.add(b)}
 const malla=red.clone();malla.needsUpdate=true;malla.wrapS=malla.wrapT=THREE.RepeatWrapping;malla.repeat.set(44,4.5);const mv=new THREE.Mesh(new THREE.PlaneGeometry(66,6.5),new THREE.MeshBasicMaterial({map:malla,transparent:true,opacity:.14,side:2,depthWrite:false}));mv.position.set(4.9,3.3,-4.25);S.add(mv)}
// casetas blancas con franjas rojas y negras
{const t=lienzo(1024,384,g=>{g.fillStyle='#eceeec';g.fillRect(0,0,1024,384);for(const[x,w,c]of[[40,110,'#b3202f'],[150,70,'#22262a'],[470,150,'#c0283a'],[930,70,'#22262a']]){g.fillStyle=c;g.fillRect(x,0,w,384)}g.fillStyle='rgba(40,50,60,.14)';for(let x=0;x<1024;x+=16)g.fillRect(x,0,4,384);g.fillStyle='rgba(40,50,60,.35)';for(const x of[222,466,624,926])g.fillRect(x,0,4,384);g.fillStyle='#9aa2a6';g.fillRect(0,0,1024,16)}),m=new THREE.MeshLambertMaterial({map:t});for(const x of[-6.1,-13.2])caja(x,1.25,-7.4,6.6,2.5,2.4,m)}
// edificio blanco con ventanas
{const t=lienzo(1024,512,g=>{g.fillStyle='#d9dcda';g.fillRect(0,0,1024,512);for(let f=0;f<3;f++)for(let i=0;i<14;i++){const x=34+i*71+((i*7+f*5)%3)*9,y=52+f*150;g.fillStyle='#59646e';g.fillRect(x,y,30,86);g.fillStyle='rgba(215,228,238,.55)';g.fillRect(x+3,y+4,24,26);g.fillStyle='#f0f1ef';g.fillRect(x-3,y+86,36,5)}g.fillStyle='rgba(90,98,104,.5)';for(let f=1;f<3;f++)g.fillRect(0,f*150+20,1024,3)}),m=new THREE.MeshLambertMaterial({map:t});caja(-24,4.9,-30,26,9.8,12,m);caja(-22,10.1,-30,10,.7,6,liso('#aeb4b6'));caja(5,2.2,-27,16,4.4,7,m)}
// edificio rojo al otro lado del campo
{const t=lienzo(2048,512,g=>{g.fillStyle='#8e2a2c';g.fillRect(0,0,2048,512);for(let x=0;x<2048;x+=32){g.fillStyle=`rgba(${az()>.5?'190,70,62':'70,16,20'},${.12+az()*.2})`;g.fillRect(x,0,30,512)}g.fillStyle='rgba(40,10,14,.6)';for(const y of[128,256,384])g.fillRect(0,y,2048,5);for(let i=0;i<46;i++){g.fillStyle='rgba(50,34,40,.75)';g.fillRect(az()*2000,[20,148,276,404][(az()*4)|0],30,92)}}),m=new THREE.MeshLambertMaterial({map:t});caja(56,4.6,48,14,9.2,46,m);caja(50,2.2,86,9,4.4,24,liso('#e4e5e2'));caja(50,4.6,86,10,.5,25,liso('#9c3a30'))}
// barandilla blanca y banquillos al otro lado
{const b=mat('#eceeee');for(let i=0;i<60;i++)S.add(cil(.022,1.05,b,34.2,.53,-2+i*1.45,5));for(const y of[.18,1.05]){const q=cil(.03,87,b,34.2,y,41,6);q.rotation.x=Math.PI/2;S.add(q)}
 const cr=new THREE.MeshLambertMaterial({color:col('#cfdde2'),transparent:true,opacity:.6,side:2});for(const z of[38,54]){caja(33.1,2.1,z,1.4,.06,6,cr);caja(33.7,1.05,z,.06,2.1,6,cr);caja(33.3,.42,z,.5,.08,5.6,liso('#3c5f8a'))}}
// farolas altas
for(const[x,z]of[[35.5,14],[35.5,46],[35.5,78],[-36,14],[-36,78]]){const m=mat('#8d979d');S.add(cil(.13,15,m,x,7.5,z,10));for(const d of[-1.1,-.35,.4,1.15])entinta(caja(x,14.9,z+d,.35,.42,.6,mat('#d9dee2')))}
{const p7=(x,z,a,w=2.9,h=2)=>{const G=new THREE.Group(),m=mat('#eceeee');G.add(cil(.05,h,m,-w,h/2,0,10),cil(.05,h,m,w,h/2,0,10));const t=cil(.05,2*w+.1,m,0,h,0,10);t.rotation.z=Math.PI/2;G.add(t);for(const s of[-w,w]){const c=cil(.035,h*1.15,m,s,h/2,-.62,8);c.rotation.x=.55;G.add(c)}const tx=red.clone();tx.needsUpdate=true;tx.wrapS=tx.wrapT=THREE.RepeatWrapping;tx.repeat.set(4,1.5);const n=new THREE.Mesh(new THREE.PlaneGeometry(2*w,h*1.12),new THREE.MeshBasicMaterial({map:tx,transparent:true,opacity:.45,side:2,depthWrite:false}));n.position.set(0,h/2,-.62);n.rotation.x=.55;G.add(n);G.position.set(x,0,z);G.rotation.y=a;S.add(G)};p7(32.2,17,-Math.PI/2);p7(32.2,64,-Math.PI/2)}
// seto bajo tras la red
"""+GENTE+""" for(let i=0;i<34;i++)pone(34.9+az()*.9,8+i*2.0+az()*1.6,-Math.PI/2);for(let i=0;i<9;i++)pone(21+az()*9,-5.4-az()*.5,0)}
"""+s[j:]
i=s.index("const ver=[[");j=s.index("\n",i);s=s[:i]+"const ver=[['#4a5a30','#8a9250'],['#6a6a34','#b3a04e'],['#3d5236','#7a8c4c'],['#8a6a2c','#d0a23c']];"+s[j:]
cut(" {const Q=[];for(let i=0;i<19;i++)Q.push([-76","\n"," for(const[x,z,rx,ry]of[[-17.5,-9,1.6,1.1],[1.5,-7.4,1.7,1.2],[4.6,-8.2,1.5,1.3],[9.5,-7.2,2.2,1.5],[13.5,-8,1.9,1.4],[18.5,-7.6,2.1,1.7],[23.5,-8.4,2.3,1.9],[28,-9,2,1.7],[-22,-9.5,2,1.4]])mata(x,ry*.8,z,rx,ry,130,ver[(az()*4)|0],.62);for(const[x,z,k]of[[31,-16,1.1],[38,-10,1.2],[40,4,1.1],[41,20,1],[-42,0,1.2],[-43,18,1.1],[-42,36,1.3],[-44,54,1.1],[-42,72,1.2],[-20,98,1.2],[0,100,1.1],[20,98,1.3],[44,100,1.2]]){const H=cil(.14*k,3*k,tro,x,1.5*k,z,8);H.castShadow=false;S.add(H);mata(x,4.3*k,z,2.1*k,2.3*k,120,ver[(az()*4)|0],.85*k)}")
# GOLPEOS
r("GOL.A=corta(Object.assign({},g,{t:4.2,b:[1.62,5.0],d:[-3.45,-5.1],","GOL.A=corta(Object.assign({},g,{t:7.5,b:[-7.0,3.05],d:[9.2,-3.0],")
r("t:.8,b:[-29.2,.25],d:[32.4,5.35],","t:2.2,b:[-13.75,32.3],d:[-.35,-4],")
i=s.index("// Oscar recibe de espaldas al balon");j=s.index("const mirar=",i);s=s[:i]+"// Alex celebra de cara al campo\n{const A=RUM.A,f0=A[410],F=f0+Math.atan2(Math.sin(.55-f0),Math.cos(.55-f0));for(let i=0;i<A.length;i++)A[i]+=(F-A[i])*paso(8.0,8.5,T0+i*.02)}\n"+s[j:]
r("DT=new THREE.Vector3(-.56,0,-.83)","DT=new THREE.Vector3(.95,0,-.31)")
r("em=paso(4.47,4.56,t)*(1-.75*paso(4.66,5.0,t))","em=.0")
r("dv=k=='K'?paso(4.30,4.56,t):0,cae=k=='K'?paso(4.62,5.0,t):0;","dv=k=='K'?paso(7.62,7.9,t):0,cae=k=='K'?paso(7.86,8.15,t):0;")
cut("  // la espalda: se encoge","  // gol: brazos arriba","")
r("C_={A:4.95,G:5.15,O:5.2,M:5.3,L:5.3,I:5.35,W:5.4}[k]","C_={A:8.45,D:8.55,U:8.6,L:8.7,S:8.8,M:8.9}[k]");r("k=='A'||k=='O'?[0,1]:[k=='M'||k=='L'?0:1]","k=='A'||k=='D'?[0,1]:[k=='M'||k=='L'?0:1]")
# PORTERO: se vence hacia su izquierda y cae; no llega
cut("  if(k=='K'){const pr=","\n","  if(k=='K'){const pr=paso(5.6,6.6,t)*(1-dv);hy=lerp(hy-.02-.15*pr,lerp(.60,.17,cae),dv);inc=lerp(.45+.1*pr,lerp(.15,.30,cae),dv);ry=lerp(ry,.15,dv);lad+=-.06*pr;px+=.55*cae;brz[0]=[lerp(-.75-.3*pr,lerp(-.6,-.9,cae),dv),lerp(.55+.35*pr,lerp(1.2,1.5,cae),dv),lerp(-.7,-.35,dv)];brz[1]=[lerp(-.75-.3*pr,lerp(-1.2,-1.5,cae),dv),lerp(.55+.35*pr,lerp(1.1,1.25,cae),dv),lerp(-.7,-.15,dv)];tw=-.30*dv*(1-.6*cae)}")
r("lad+.30*dv*(1-.55*cae)","lad-(.35+.85*cae)*dv")
r("[[lerp(.05,-.8,cae),lerp(-.34,-.6,cae),lerp(.12,1.8,cae)],[lerp(-.55,-.3,cae),lerp(.95,1.2,cae),.08]].forEach","[[lerp(-.35,-.15,cae),lerp(-.80,-.25,cae),lerp(.15,.5,cae)],[lerp(-.5,-.55,cae),lerp(.25,.45,cae),lerp(.9,1.5,cae)]].forEach")
# CAMARAS
T=lambda q:f"Lo que ve {q}. Arrastra para mirar a los lados; al soltar, vuelve al balón."
cut("const FOCO=","\n","const FOCO={heroe:'A',lado:'A',cerca:'D',robo:'A'},CAMS={tele:['📺 Modo tele','El gol contado con varias cámaras. Solo hay que mirar.'],grada:['Desde la grada','Arrastra para girar alrededor de la jugada. Con dos dedos, acercas o alejas.'],A:['Ojos de Alex','"+T('Alex')+"'],D:['Ojos de Diego','"+T('Diego')+"'],K:['Ojos del portero','"+T('el portero')+"'],B:['Tras el balón','La cámara persigue al balón. Arrastra para girar.'],robo:['La carrera de Alex',''],heroe:['Cerca de Alex',''],lado:['El tiro de Alex',''],cerca:['Diego conduce',''],red:['Desde la portería',''],salva:['Junto al portero','']};")
cut("const TELE=","\n","const TELE=[['cerca',0,1.15,.9],['robo',1.1,1.95,.9],['cerca',1.75,2.75,.55],['robo',2.6,4.1,.9],['grada',3.9,5.5,1],['heroe',5.3,7.72,.7],['red',7.3,8.55,.45],['heroe',8.4,9.45,.9],['cerca',1.9,2.6,.25],['lado',7.0,7.95,.25],['salva',7.3,8.6,.35],['grada',5.5,9.5,.9]];")
r("seg>6?'Repetición: '","seg>7?'Repetición: '")
r("q=lerp(.75,.4,paso(1.6,2.6,t))","q=.45")
cut(" else if(k=='heroe'){","\n"," else if(k=='heroe'){const p=J.A.g.position,b=pos('B',t),u=.35*(1-paso(7.45,7.7,t))*paso(5,5.6,t),f=paso(8.2,8.35,t);v3.set(lerp(p.x,b[0],u),.68,lerp(p.z,b[2],u));mira.lerp(v3,corte?1:1-Math.exp(-dt*8));C.position.set(mira.x+lerp(2.9,1.7,f),1.02,mira.z+lerp(1.9,2.9,f)*(f>.5?1:-1));C.lookAt(mira);fov=as<1?54:44}")
cut(" else if(k=='robo'){","\n"," else if(k=='robo'){const p=J.A.g.position;v3.set(p.x,.74,p.z-.35);mira.lerp(v3,corte?1:1-Math.exp(-dt*9));C.position.set(mira.x-2.2,.95,mira.z-3.1);C.lookAt(mira);fov=as<1?56:46}")
cut(" else if(k=='salva'){","\n"," else if(k=='salva'){const b=pos('B',t);mira.lerp(v3.set(lerp(-3.0,b[0],.5),.55,lerp(1.1,b[2],.4)),corte?1:1-Math.exp(-dt*9));C.position.set(1.3,1.0,5.4);C.lookAt(mira);fov=as<1?60:46}")
r("const p=J.O.g.position,b=pos('B',t)","const p=J.D.g.position,b=pos('B',t)");r("C.position.set(mira.x-.9,1.05,mira.z-3.3)","C.position.set(mira.x-2.6,1.0,mira.z-2.3)")
cut(" else if(k=='red'){","\n"," else if(k=='red'){const b=pos('B',t),q=.35*(1-paso(7.6,7.9,t));mira.lerp(v3.set(lerp(b[0],-7.2,q),lerp(b[1]+.25,.8,q),lerp(b[2],3.4,q)),corte?1:1-Math.exp(-dt*10));C.position.set(3.05,.75,-1.55);C.lookAt(mira);fov=as<1?70:56}")
r("an=lerp(-1.45,.62,paso(2.4,3.3,t))","an=lerp(lerp(.9,.15,paso(2.1,2.9,t)),-1.15,paso(6.0,7.3,t))")
r("t<4.3)","t<7.7)");r("const w=k=='A'?paso(4.2,4.5,t):0;","const w=k=='A'?paso(7.5,7.8,t):0;");r("1-paso(4.28,4.5,t):1","1-paso(7.66,7.9,t):1")
r("m.x=lerp(m.x,-2,w*.5)","m.x=lerp(m.x,1,w*.5)")
r("const q=k=='A'?4.2:.8,","const q=k=='A'?7.5:2.2,")
r("roll=.14*paso(4.35,4.6,t)*(1-.6*paso(4.9,5.3,t))","roll=-.20*paso(7.75,8.05,t)*(1-.6*paso(8.5,9,t))")
cut("const ROT=","\n","const ROT=[[0,'El desmarque','Diego conduce y Alex arranca al espacio'],[1.9,'El pase en profundidad','Diego, de izquierda, a la espalda de la defensa'],[2.9,'La carrera','Alex gana la espalda por la banda izquierda'],[5.4,'Se mete en el área','Encara hacia la portería, casi sin ángulo'],[7.1,'El tiro','De derecha y cruzado'],[8.3,'¡Gol de Alex!','Al palo largo']];")
r("Math.max(.8*paso(2.3,2.5,t)*(1-paso(2.9,3.1,t)),paso(3.6,3.9,t)*(1-paso(4.8,5.1,t)))","Math.max(.8*paso(1.8,2.0,t)*(1-paso(2.4,2.7,t)),paso(6.9,7.2,t)*(1-paso(8.3,8.6,t)))")
r("else if(t>=6.2)t=k=='A'?2.4:k=='K'?2.6:T0;","else if(t>=9)t=k=='A'?2.6:k=='K'?5:T0;")
VID='videos/2026-11-15_ribert_22_alex_sudu.mp4'
s=re.sub(r"fetch\('../../videos/[^']+'\)",f"fetch('../../{VID}')",s)
hx=lambda n:'#%02x%02x%02x'%tuple(int(x) for x in cv2.imread(n+'_cara.jpg')[8,8][::-1])
b=lambda f,m:f"data:{m};base64,"+base64.b64encode(open(f,'rb').read()).decode()
caras="const "+",".join(f"CARA_{k}='{b(v+'_cara.jpg','image/jpeg')}',PIEL_{k}='{hx(v)}'" for k,v in n.items())+f",ESCUDO='{b('escudo.png','image/png')}';"
D='a7/pub';os.makedirs(D,exist_ok=True);open(D+'/caras.js','w').write(caras);open('a7/base.html','w').write(s)
print(subprocess.run(['python3','a5/mejora.py','a7/base.html','a7/visor.html'],capture_output=True,text=True))
e=open('a7/visor.html').read();assert e.count('w3*.55')==1;e=e.replace('w3*.55','w3*(k=="A"?.9:.55)').replace('modelo.js?v=3','modelo.js?v=4').replace('modelo-b.js?v=1','modelo-b.js?v=3');open('a7/visor.html','w').write(e)
for f in('modelo.js','modelo-b.js'):shutil.copy('a6/gen/'+f,D)
shutil.copy('a5/pub/three.min.js',D)
for a,c in(('../three.min.js','three.min.js'),('../modelo.js?v=4','modelo.js'),('../modelo-b.js?v=3','modelo-b.js'),('caras.js?v=1','caras.js'),(f'../../{VID}','real.mp4'),('<title>El gol desde dentro</title>','<title>Boceto gol de Alex al Ríbert en 3D</title>\n<meta name="claude:search" content="Boceto de una repetición 3D de un gol de fútbol con jugadores de dibujo anime: se reproduce la jugada y se cambia de cámara (grada, ojos de los jugadores, tras el balón), girando con el dedo y comparando con el vídeo real.">')):
    assert a in e,a;e=e.replace(a,c)
open(D+'/index.html','w').write(e);shutil.copy('/home/claude/hergar-live/'+VID,D+'/real.mp4')
