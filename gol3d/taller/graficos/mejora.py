# mejora.py: convierte la pagina de un gol en la version con mejor dibujo
import sys,shutil,subprocess,re
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
DI='2026-12-12' in s or "col('#cbd4db'),24,112" in s   # campo de Navega (niebla y arboles sin hojas)
SOL="col('#fff2dc'),.66" in s        # dia de sol
al=int(re.search(r'lienzo\(2100,(\d+),g=>',s)[1]);AL=al//30   # largo del campo dibujado
# ---------- motor: la profundidad viaja en el canal alfa para poder enfocar
r("let R;try{R=new THREE.WebGLRenderer({antialias:true})}","""let R;const GL2=(()=>{try{return!!document.createElement('canvas').getContext('webgl2')}catch(e){return false}})();
THREE.ShaderChunk.dithering_fragment+='\\n#ifdef USE_FOG\\n if(opacity>.9995)gl_FragColor.a=min(1.,sqrt(1./gl_FragCoord.w/100.));\\n#endif';
try{R=new THREE.WebGLRenderer({antialias:!GL2})}""")
r("fragmentShader:'void main(){gl_FragColor=vec4(.085,.05,.06,1.);}'","fragmentShader:'void main(){gl_FragColor=vec4(.30,.20,.23,min(1.,sqrt(1./gl_FragCoord.w/100.)));}'")
r("(.0013+.00085*min(-q.z,22.))","(.0010+.00062*min(-q.z,20.))")
# ---------- luz
cut("S.add(new THREE.HemisphereLight(","\n","S.add(new THREE.HemisphereLight(col('#e9f0fb'),col('#b9c4a4'),.60));")
r("new THREE.DirectionalLight(col('#fff2dc'),.66)" if SOL else "new THREE.DirectionalLight(col('#fdf6ea'),.58)","new THREE.DirectionalLight(col('#ffe6bd'),.90)" if SOL else "new THREE.DirectionalLight(col('#fff0d8'),.72)")
r("sol.position.set(10,26,-13)" if SOL else "sol.position.set(12,26,-4)","sol.position.set(15,21,-9)")
r("sol.shadow.bias=-.0004;sol.shadow.normalBias=.012","sol.shadow.bias=-.0011;sol.shadow.normalBias=.02")
r("sol.shadow.radius=2","sol.shadow.radius=3.5")
r("const f=(a,b)=>{const t=Math.min","const f=(a,b)=>{const t=Math.min",0) if False else None
r("a[i]=255*(.62*f(.02,.13)+.38*f(.25,.85))","a[i]=255*(.60*f(-.02,.20)+.40*f(.20,.95))")
i=s.index("const filo=(m,k)=>");j=s.index("const mat=(c,o)=>")
s=s[:i]+"""const CAP='vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;';
// sombra con color (fria en la ropa, calida en la piel), contraluz del cielo y brillo del pelo
const filo=(m,k,tipo)=>{m.onBeforeCompile=h=>{h.fragmentShader=h.fragmentShader.replace(CAP,CAP+`
 {float lu_=dot(diffuseColor.rgb,vec3(.3333))+1e-4,lit_=clamp(dot(reflectedLight.directDiffuse,vec3(.3333))/(lu_*.68),0.,1.);
 vec3 dn_=diffuseColor.rgb/(max(diffuseColor.r,max(diffuseColor.g,diffuseColor.b))+1e-4);
 float pi_=smoothstep(.34,.50,dn_.g)*smoothstep(.95,.80,dn_.g)*smoothstep(.05,.2,dn_.g-dn_.b)*step(.99,dn_.r);
 outgoingLight*=mix(mix(vec3(.80,.83,1.02),vec3(1.0,.86,.82),pi_),vec3(1.),lit_);
 vec3 vu_=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz),vd_=normalize(vViewPosition);float fr_=1.-saturate(dot(vd_,normal));
 outgoingLight+=(diffuseColor.rgb*.75+vec3(.10,.12,.15))*smoothstep(.55,.95,fr_)*saturate(dot(normal,vu_)*.7+.45)*${k.toFixed(2)};
 ${tipo=='pelo'?'float an_=dot(normal,normalize(vu_*1.15+vd_*.55));outgoingLight+=(diffuseColor.rgb*1.1+vec3(.045,.05,.06))*smoothstep(.72,.92,an_)*(.35+.65*lit_)*.42;':''}
 ${tipo=='pelo'?'':'float am_=pi_*smoothstep(.36,.14,dn_.b);outgoingLight*=vec3(1.,1.-.07*am_,1.+.60*am_);'}}`)};m.customProgramCacheKey=()=>'filo'+k+(tipo||'');return m};
"""+s[j:]
r("mat=(c,o)=>filo(new THREE.MeshToonMaterial(Object.assign({color:col(c),gradientMap:gm},o)),.45)","mat=(c,o,tp)=>filo(new THREE.MeshToonMaterial(Object.assign({color:col(c),gradientMap:gm},o)),.50,tp)")
r("mat('#fff',{vertexColors:true}));hp.castShadow","mat('#fff',{vertexColors:true},'pelo'));hp.castShadow")
# ---------- campo con mas resolucion y briznas
r("const E=30,","const E=44,")
r(f"lienzo(2100,{al},g=>{{",f"lienzo(70*E,{AL}*E,g=>{{");r(f"g.fillRect(0,0,2100,{al})",f"g.fillRect(0,0,70*E,{AL}*E)")
r(f"X=az()*2100,Y=az()*{al},q=60+az()*170",f"X=az()*70*E,Y=az()*{AL}*E,q=E*(2+az()*5.6)")
s=re.sub(r"L\('#([0-9a-f]{6})',(\d\.\d)\)",lambda m:f"L('#{m[1]}',{float(m[2])*1.4:.1f})",s)
r("pz(11),4,0,7)","pz(11),5.5,0,7)")
r("suelo.receiveShadow=true;S.add(suelo);","""suelo.receiveShadow=true;S.add(suelo);cesped.anisotropy=Math.min(6,cesped.anisotropy);
// briznas de cesped alrededor de lo que se mira en los planos cortos
const NB=22000,brz_=(()=>{const g=new THREE.InstancedBufferGeometry(),p=[],n=[];for(let i=0;i<4;i++){const a=i*1.57+.4,d=.012+.016*((i*7)%4)/4,x=Math.cos(a)*d,z=Math.sin(a)*d,b=a*2.1,w=.0042,h=.036+.014*((i*3)%4)/4,cx=Math.cos(b)*w,cz=Math.sin(b)*w;p.push(x-cx,0,z-cz,x+cx,0,z+cz,x+Math.cos(a)*.016,h,z+Math.sin(a)*.016);for(let q=0;q<3;q++)n.push(0,1,0)}
 g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(n,3));const o=new Float32Array(NB*4);for(let i=0;i<NB;i++){o[4*i]=az()*9;o[4*i+1]=az()*9;o[4*i+2]=az()*6.283;o[4*i+3]=.65+az()*.6}g.setAttribute('of',new THREE.InstancedBufferAttribute(o,4));g.instanceCount=NB;
 const m=new THREE.MeshLambertMaterial({color:0xffffff,side:2}),u={cen:{value:new THREE.Vector2()},cmap:{value:cesped}};m.onBeforeCompile=h=>{Object.assign(h.uniforms,u);
  h.vertexShader=h.vertexShader.replace('#include <common>','#include <common>\\nattribute vec4 of;uniform vec2 cen;uniform sampler2D cmap;varying vec3 vC;varying float vH;').replace('#include <begin_vertex>',`vec2 b_=mod(of.xy-cen+4.5,9.)-4.5,w_=b_+cen;float e_=of.w*(1.-smoothstep(3.3,4.45,length(b_))),ca=cos(of.z),sa=sin(of.z);vH=position.y/.045;
  vec3 transformed=vec3(w_.x+(position.x*ca-position.z*sa)*(.4+.6*e_),position.y*e_,w_.y+(position.x*sa+position.z*ca)*(.4+.6*e_));vec4 c_=texture2D(cmap,vec2((w_.x+35.)/70.,1.-(w_.y+10.)/LARGO.));vC=pow(c_.rgb,vec3(2.2))*(.86+.3*fract(of.z*3.7));`);
  h.fragmentShader=h.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 vC;varying float vH;').replace('#include <map_fragment>','diffuseColor.rgb=vC*mix(.58,1.48,vH)*mix(vec3(1.),vec3(1.10,1.06,.72),vH);')
   .replace(/gl_FrontFacing/g,'true')};
 const M=new THREE.Mesh(g,m);M.frustumCulled=false;M.receiveShadow=true;M.visible=false;M.u=u;S.add(M);return M})();""".replace('LARGO',str(AL)))
# sombra de contacto bajo cada bota
r("// posiciones (cada 0,1 s, suavizadas)","""const MS=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d'),d=g.createRadialGradient(32,32,0,32,32,32);d.addColorStop(0,'rgba(4,16,8,.85)');d.addColorStop(.45,'rgba(4,16,8,.42)');d.addColorStop(1,'rgba(4,16,8,0)');g.fillStyle=d;g.fillRect(0,0,64,64);return new THREE.CanvasTexture(c)})();
const mancha=()=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:MS,transparent:true,opacity:.9,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2}));m.rotation.x=-Math.PI/2;m.renderOrder=1;S.add(m);return m};
const MAN=Object.keys(J).map(k=>[J[k],[mancha(),mancha()],mancha()]),mb=mancha(),vp=new THREE.Vector3();
const manchas=()=>{for(const[o,m,c]of MAN){const v=o.g.visible;c.visible=v;c.position.set(o.g.position.x,.009,o.g.position.z);c.scale.set(.95,.95,1);c.material.opacity=.34;m.forEach((q,j)=>{o.pie[j].getWorldPosition(vp);const h=Math.max(0,vp.y-.07);q.visible=v&&h<.3;q.position.set(vp.x+Math.sin(o.ry)*.05,.011,vp.z+Math.cos(o.ry)*.05);const e=.30+h*.7;q.scale.set(e,e,1);q.material.opacity=.95*Math.max(0,1-h/.3)})}const h=Math.max(0,bal.position.y-.11);mb.position.set(bal.position.x,.012,bal.position.z);const e=.26+h*.35;mb.scale.set(e,e,1);mb.material.opacity=.9*Math.max(0,1-h/1.6)};
// posiciones (cada 0,1 s, suavizadas)""")
# ---------- ropa: costuras, punto de la tela y pliegues suaves con luz y sombra
r("const pl=(x,y,a,l,w,k)=>{g.save();g.translate(X(x),Y(y));g.rotate(a);g.fillStyle=`rgba(${q.s},${k})`;g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(l*.45,-w,l,-w*.2);g.quadraticCurveTo(l*.45,w*.7,0,0);g.fill();g.restore()};","""const pl=(x,y,a,l,w,k)=>{g.save();g.translate(X(x),Y(y));g.rotate(a);for(const[c,d,m]of[[`rgba(${q.s},${(k*.20).toFixed(3)})`,w*.55,1.25]])for(let i=3;i;i--){const v=w*m*(.5+i*.45);g.fillStyle=c;g.beginPath();g.moveTo(0,d);g.quadraticCurveTo(l*.5,d-v,l*1.25,d);g.quadraticCurveTo(l*.5,d+v,0,d);g.fill()}g.restore()};
   g.fillStyle=`rgba(${q.s},.07)`;for(let x=0;x<W;x+=5)g.fillRect(x,0,1.6,H);
   {const d=g.createLinearGradient(0,Y(.90),0,Y(.74));d.addColorStop(0,`rgba(${q.s},0)`);d.addColorStop(1,`rgba(${q.s},.20)`);g.fillStyle=d;g.fillRect(0,0,W,H)}
   g.setLineDash([7,5]);g.strokeStyle=`rgba(${q.s},.55)`;g.lineWidth=1.8;for(const y of[.752,.757]){g.beginPath();g.moveTo(0,Y(y));g.lineTo(W,Y(y));g.stroke()}g.setLineDash([]);""")
r("x.fillStyle='#b41438'","x.fillStyle='#b41438'");r("new THREE.SpriteMaterial({map:tx,depthTest:false})","new THREE.SpriteMaterial({map:tx,depthTest:false,opacity:.999,fog:false})")
# botas con cordones, puntera y talon
r("const pinta=(k,f)=>{const o=GEO[k],","const pinta=(k,f)=>{const o=GEO[k],PP=o.g.attributes.position.array,");r("c=f(o.pa?o.pa[i]:0,q);","c=f(o.pa?o.pa[i]:0,q,PP[3*i],PP[3*i+1],PP[3*i+2]);")
r("(p,a)=>{so.copy(pal[p]);const k=.35+.65*a;","(p,a,x,y,z)=>{so.copy(pal[p]);let k=.35+.65*a;if(p==3){const u=Math.abs(Math.abs(x)-.084);so.lerp(pal[2],.92*paso(-.040,-.062,z)*paso(.03,.05,y));if(z>.012&&z<.078&&u<.017&&y>.05)so.setRGB(.10,.10,.12).lerp(pal[3],Math.floor(z*95)%2?.0:.75)}if(p==2&&y>.366&&y<.380)k*=.80;")
# ---------- fondo: arboles sin hojas pintados, horizonte entre niebla y publico
if DI:
 r("new THREE.Fog(col('#cbd4db'),24,112)","new THREE.Fog(new THREE.Color('#d6dee4'),20,125)")
 i=s.index("// seto y arboles");j=s.index("for(let i=0;i<14;i++)S.add(cil(.035,1.05,gris,-33")
 s=s[:i]+"""// arboles de invierno, pintados rama a rama
const arbol=sd=>lienzo(512,768,g=>{sem=sd;g.lineCap='round';const ra=(x,y,a,l,w,n)=>{const X=x+Math.cos(a)*l,Y=y+Math.sin(a)*l,mx=(x+X)/2+(az()-.5)*l*.18,my=(y+Y)/2,v=n/8;g.strokeStyle=`rgb(${(96+70*(1-v))|0},${(92+74*(1-v))|0},${(92+78*(1-v))|0})`;g.lineWidth=w;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(mx,my,X,Y);g.stroke();if(w>5){g.strokeStyle='rgba(225,228,226,.28)';g.lineWidth=w*.28;g.beginPath();g.moveTo(x-w*.26,y);g.quadraticCurveTo(mx-w*.26,my,X-w*.2,Y);g.stroke()}
 if(n<=0||l<7)return;const k=n>5?2:2+(az()>.45);for(let i=0;i<k;i++){const d=(i-(k-1)/2)*(.40+az()*.22)+(az()-.5)*.22;ra(X,Y,lerp(a+d,-1.57,.24),l*(.74+az()*.13),w*(k>2?.58:.66),n-1)}if(n>2&&az()>.35)ra(mx,my,a+(az()>.5?1:-1)*(.5+az()*.4),l*.6,w*.42,n-2)};ra(256,766,-1.57+(az()-.5)*.06,118,17,8)});
{const A=[11,57,203,911].map(arbol);const pone=(x,z,h,o)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(h*.667,h),new THREE.MeshBasicMaterial({map:A[(az()*4)|0],transparent:true,depthWrite:false,opacity:o,color:col('#e4e7ea')}));m.position.set(x,h/2-.15,z);m.rotation.y=Math.atan2(-x,26-z);m.scale.x=az()>.5?1:-1;m.material.side=2;S.add(m)};
 const Q=[];for(let i=0;i<15;i++)Q.push([-50+i*7.2+az()*3,-19-az()*5]);for(let i=0;i<13;i++)Q.push([42+az()*5,-12+i*7.4+az()*3]);for(let i=0;i<9;i++)Q.push([-46-az()*5,-8+i*10+az()*4]);for(let i=0;i<9;i++)Q.push([-38+i*9.5+az()*4,84+az()*5]);
 const F=Q.map(([x,z])=>[x*1.45,26+(z-26)*1.5]);for(const[x,z]of F)pone(x+az()*4,z,10+az()*4,.75);for(const[x,z]of Q)pone(x,z,8.5+az()*4,.998);
 // linea de tejados y arboleda, casi borrada por la niebla
 const ho=lienzo(2048,256,g=>{for(const[c,b,a]of[['rgba(182,193,200,.50)',172,20],['rgba(166,178,186,.55)',192,18]]){g.fillStyle=c;g.beginPath();g.moveTo(0,256);let y=b;for(let x=0;x<=2048;x+=10){const e=Math.sin(x/2048*6.283*3+b)*5+Math.sin(x/2048*6.283*7)*3;y=b+e+(az()-.5)*a*.55;g.lineTo(x,y)}g.lineTo(2048,256);g.fill()}for(let i=0;i<20;i++){const x=az()*2048,w=40+az()*70,h=46+az()*34;g.fillStyle='rgba(168,172,174,.55)';g.fillRect(x,256-h,w,h);g.fillStyle='rgba(176,150,138,.55)';g.beginPath();g.moveTo(x-6,256-h);g.lineTo(x+w/2,256-h-20);g.lineTo(x+w+6,256-h);g.fill()}const d=g.createLinearGradient(0,150,0,256);d.addColorStop(0,'rgba(211,219,224,0)');d.addColorStop(1,'rgba(211,219,224,.95)');g.fillStyle=d;g.fillRect(0,0,2048,256)});ho.wrapS=THREE.RepeatWrapping;ho.repeat.x=2;
 const H=new THREE.Mesh(new THREE.CylinderGeometry(128,128,24,48,1,true),new THREE.MeshBasicMaterial({map:ho,transparent:true,side:1,depthWrite:false,fog:false,opacity:.998}));H.position.set(0,11.5,28);H.renderOrder=-1;S.add(H)}
// publico abrigado tras la barandilla
{const gente=(ab,pa,pe,pi,v)=>lienzo(192,448,g=>{const o=(f,c)=>{g.beginPath();f();g.fillStyle=c;g.fill();g.strokeStyle='#4a3a42';g.lineWidth=3;g.stroke()},som=(f)=>{g.save();g.clip();g.fillStyle='rgba(40,40,80,.22)';g.beginPath();f();g.fill();g.restore()};
  for(const x of[72,104])o(()=>g.rect(x,262,24,160),pa);o(()=>g.ellipse(80,426,20,10,0,0,7),'#3c3a40');o(()=>g.ellipse(116,426,20,10,0,0,7),'#3c3a40');
  o(()=>{g.moveTo(66,112);g.quadraticCurveTo(44,118,42,160);g.lineTo(48,290);g.quadraticCurveTo(96,302,148,290);g.lineTo(152,160);g.quadraticCurveTo(150,118,128,112);g.closePath()},ab);som(()=>g.rect(112,100,60,210));
  g.strokeStyle='rgba(50,40,50,.5)';g.lineWidth=2.5;g.beginPath();g.moveTo(97,118);g.lineTo(97,294);if(v%2){for(let y=150;y<290;y+=28){g.moveTo(46,y);g.quadraticCurveTo(97,y+8,150,y)}}g.stroke();
  if(v%3==0){o(()=>{g.moveTo(44,160);g.quadraticCurveTo(40,215,80,222);g.lineTo(140,200);g.lineTo(136,180);g.lineTo(84,196);g.quadraticCurveTo(70,190,68,160)},ab);o(()=>g.ellipse(140,190,11,11,0,0,7),pi)}else for(const q of[-1,1]){o(()=>{g.moveTo(97+q*50,140);g.quadraticCurveTo(97+q*62,200,97+q*46,236);g.lineTo(97+q*32,230);g.quadraticCurveTo(97+q*42,190,97+q*32,150)},ab)}
  o(()=>g.ellipse(97,70,33,38,0,0,7),pi);som(()=>g.rect(106,20,40,110));g.fillStyle='#2b1d22';for(const x of[84,110]){g.beginPath();g.ellipse(x,72,3.6,6,0,0,7);g.fill()}g.strokeStyle='#8a4a40';g.lineWidth=2.5;g.beginPath();g.arc(97,86,8,.3,2.8);g.stroke();
  if(v%4==1){o(()=>{g.moveTo(62,58);g.quadraticCurveTo(62,20,97,20);g.quadraticCurveTo(132,20,132,58);g.closePath()},pe);o(()=>g.ellipse(97,18,9,9,0,0,7),pe)}else o(()=>{g.moveTo(62,76);g.quadraticCurveTo(54,26,97,26);g.quadraticCurveTo(142,26,132,78);g.quadraticCurveTo(126,50,104,48);g.quadraticCurveTo(76,48,62,76)},pe);
  if(v%2==0)o(()=>{g.moveTo(68,104);g.quadraticCurveTo(97,122,128,104);g.lineTo(130,122);g.quadraticCurveTo(97,138,66,122);g.closePath()},['#c8203a','#e9e4da','#3c5f8a'][v%3])});
 const G=[['#2f4a6d','#39404c','#3a2a24','#f0b995',0],['#8c2f3c','#2f333d','#c9304a','#eeb591',1],['#4d5a46','#4a4038','#8a6038','#f2c09c',2],['#d9d3c6','#39404c','#2a1f1c','#e6a87f',3],['#3b3c46','#2c3546','#b9b2a8','#efbd9a',4],['#b6813e','#3a3f4a','#4a3026','#f0b995',5]].map(a=>gente(...a));
 sem=77;const pone=(x,z,a)=>{const h=1.62+az()*.2,m=new THREE.Mesh(new THREE.PlaneGeometry(h*.43,h),new THREE.MeshBasicMaterial({map:G[(az()*6)|0],alphaTest:.5,side:2,color:col('#dfe3e8')}));m.position.set(x,h/2,z);m.rotation.y=a+(az()-.5)*.3;S.add(m)};
 for(let i=0;i<22;i++)pone(34.6+az()*.9,6+i*2.25+az()*1.5,-Math.PI/2);for(let i=0;i<7;i++)pone(-20+az()*40,-7.0-az()*.3,0)}
"""+s[j:]
# ---------- revelado: enfoque, color y viñeta
r("const mide=()=>{const w=esc.clientWidth,h=esc.clientHeight;R.setSize(w,h,false);","""const PO=GL2?(()=>{const t=new THREE.WebGLMultisampleRenderTarget(4,4,{minFilter:THREE.LinearMipmapLinearFilter,magFilter:THREE.LinearFilter,format:THREE.RGBAFormat,stencilBuffer:true,encoding:THREE.sRGBEncoding});t.samples=4;t.texture.encoding=THREE.sRGBEncoding;
 const m=new THREE.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{f:{value:t.texture},px:{value:new THREE.Vector2()},fo:{value:3},ab:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`varying vec2 u;uniform sampler2D f;uniform vec2 px;uniform float fo,ab;
  float pr_(float a){return 100.*a*a;}float co(float d){float c=(d-fo)/max(d,.3);c=c>0.?max(0.,c-.10)*1.1:min(0.,c+.16);return clamp(c*ab,-ab,ab);}
  void main(){vec4 a=texture2D(f,u);vec3 c=a.rgb;
  if(ab>.001){float d0=pr_(a.a),c0=abs(co(d0));vec3 s=a.rgb;float lo_=clamp(log2(c0*.20+1.),0.,1.5),n=1.,g_=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*.9;
   for(int i=0;i<30;i++){float r=sqrt((float(i)+.5)/30.),t=float(i)*2.39996+g_;vec2 o=vec2(cos(t),sin(t))*r*ab;vec4 q=texture2DLodEXT(f,u+o*px,lo_);float dq=pr_(q.a),cq=abs(co(dq));if(dq>d0)cq=min(cq,c0);float w=smoothstep(r*ab-1.,r*ab+1.,cq);s+=q.rgb*w;n+=w;}c=s/n;}
  float l=dot(c,vec3(.299,.587,.114));c=mix(vec3(l),c,1.10);c=pow(c,vec3(.90));c=mix(c,c*c*(3.-2.*c),.30);c*=mix(vec3(.965,.99,1.045),vec3(1.035,1.01,.955),smoothstep(.15,.8,l));vec2 v=(u-.5)*vec2(.95,.85);c*=1.-.30*pow(dot(v,v)*1.6,1.5);gl_FragColor=vec4(c,1.);}`});
 const e=new THREE.Scene(),q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),m);q.frustumCulled=false;e.add(q);return{t,m,e,c:new THREE.Camera()}})():null;
let cal=2;const TMP=new THREE.Vector2(),dirv=new THREE.Vector3();
function dibuja(){const k=window.__v?'lado':real(),corto=k!='grada'&&k!='B'&&!J[k],bajo=k!='grada'&&C.position.y<2.2;
 manchas();brz_.visible=bajo&&cal>0;if(brz_.visible){C.getWorldDirection(dirv);const n=Math.hypot(dirv.x,dirv.z)||1,e=corto?Math.min(4.2,Math.hypot(mira.x-C.position.x,mira.z-C.position.z)):3.4*Math.min(1,n*1.4);brz_.u.cen.value.set(C.position.x+dirv.x/n*e,C.position.z+dirv.z/n*e)}
 if(!PO||cal<1){R.render(S,C);return}R.getDrawingBufferSize(TMP);if(PO.t.width!=TMP.x||PO.t.height!=TMP.y)PO.t.setSize(TMP.x,TMP.y);PO.m.uniforms.px.value.set(1/TMP.x,1/TMP.y);PO.m.uniforms.fo.value=window.__v?window.__v[2]:C.position.distanceTo(mira);PO.m.uniforms.ab.value=cal>1?(k=='banda'?.0045:corto?.0105:0)*TMP.y:0;
 R.setRenderTarget(PO.t);R.render(S,C);R.setRenderTarget(null);{const g=R.getContext(),x=R.properties.get(PO.t.texture).__webglTexture;R.state.bindTexture(g.TEXTURE_2D,x);g.generateMipmap(g.TEXTURE_2D);R.state.bindTexture(g.TEXTURE_2D,null)}R.render(PO.e,PO.c)}
const mide=()=>{const w=esc.clientWidth,h=esc.clientHeight;R.setSize(w,h,false);""")
r("if(len/45>36&&pr>1){pr=Math.max(1,pr-.35);R.setPixelRatio(pr);mide()}","if(len/45>36){if(pr>1.5){pr=1.5;R.setPixelRatio(pr);mide()}else if(cal>1){cal=1;brz_.geometry.instanceCount=NB>>1}else if(pr>1){pr=1;R.setPixelRatio(pr);mide()}else cal=0}")
r("new THREE.PerspectiveCamera(55,1,.05,260)","new THREE.PerspectiveCamera(55,1,.08,260)")
r("R.render(S,C);requestAnimationFrame(cuadro)","dibuja();requestAnimationFrame(cuadro)")
r("window.__b={J,","window.__b={info:()=>[cal,pr,R.info.render.triangles],cal:x=>cal=x,J,")
i=s.index("{const g=o.ropa[0].geometry;if(!g.todo)");j=s.index("if(o.et)o.et.visible=!h&&",i)
s=s[:i]+"""{const g=o.ropa[0].geometry;if(!g.todo){const I=g.index.array,K=g.attributes.skinIndex.array,W=[];for(let i=0;i<I.length;i+=3)if(![0,1,2].some(q=>[1,2,3,4,5,6,11].includes(K[4*I[i+q]])))W.push(I[i],I[i+1],I[i+2]);g.todo=g.index;g.mio=new THREE.BufferAttribute(new Uint32Array(W),1)}const w=h?g.mio:g.todo;if(g.index!==w)g.setIndex(w)}o.ropa[1].visible=o.ropa[2].visible=o.ropa[3].visible=!h;o.ropa[0].visible=!h||k!='K';"""+s[j:]
r("C.position.lerp(ojo,corte?1:1-Math.exp(-dt*22));C.lookAt(m);","""if(k!='K'){let x=m.x-ojo.x,z=m.z-ojo.z,n=Math.hypot(x,z),q=ojo.y-m.y;const e=.17*paso(.7,1.6,q/(n+.05)),fx=Math.sin(P.ry),fz=Math.cos(P.ry);ojo.x+=fx*e;ojo.z+=fz*e;x=m.x-ojo.x+fx*.12;z=m.z-ojo.z+fz*.12;n=Math.hypot(x,z)||1;const mn=q/2.7;if(x*fx+z*fz<0){x=fx*.01;z=fz*.01;n=.01}if(n<mn){m.x=ojo.x+x/n*mn;m.z=ojo.z+z/n*mn}}
  C.position.lerp(ojo,corte?1:1-Math.exp(-dt*22));C.lookAt(m);""")
r("m.lerp(v3.set(b[0],b[1],b[2]),w3*.9)","m.lerp(v3.set(b[0],b[1]+.25,b[2]),w3*.55)")
open(dst,'w').write(s)
j=s[s.rindex('<script>')+8:s.rindex('</script>')];open('/tmp/j.js','w').write(j);print(subprocess.run(['node','--check','/tmp/j.js'],capture_output=True,text=True).stderr[:900] or 'ok')
