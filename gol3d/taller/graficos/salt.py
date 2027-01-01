import asyncio
from playwright.async_api import async_playwright as P
async def m():
  async with P() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--no-sandbox'])
    g=await b.new_page(viewport=dict(width=390,height=780));g.on('pageerror',lambda e:print('ERR',e))
    await g.goto('http://localhost:8144/index.html');await g.wait_for_timeout(3000)
    print(await g.evaluate("""()=>{const J=__b.J,V=new THREE.Vector3(),R=[];for(const k in J){const o=J[k],H={pieD:o.pie[0],pieI:o.pie[1],cab:o.cab,cad:o.cu,manD:o.br[0][1],manI:o.br[1][1],rodD:o.pi[0][1],rodI:o.pi[1][1]},L={},M={};let nan=0;for(let t=0;t<9.5;t+=.01){__b.pose(t);o.g.updateMatrixWorld(true);for(const h in H){H[h].getWorldPosition(V);if(isNaN(V.x))nan++;if(L[h]){const s=L[h].distanceTo(V)/.01;if(!M[h]||s>M[h][0])M[h]=[+s.toFixed(1),+t.toFixed(2)]}L[h]=V.clone()}}R.push(k+' nan'+nan+' '+Object.entries(M).map(e=>e[0]+':'+e[1].join('@')).join('  '))}let K=J.K,m=[];for(let t=5.6;t<6.4;t+=.04){__b.pose(t);K.g.updateMatrixWorld(true);const B=new THREE.Vector3(...__b.pos('B',t)),d=(o,l)=>o.localToWorld(new THREE.Vector3(0,-l,0)).distanceTo(B).toFixed(2);m.push([t.toFixed(2),'manos',d(K.br[0][1],.30),d(K.br[1][1],.30),'cabeza',d(K.cab,-.13),'pies',d(K.pie[0],0),d(K.pie[1],0)].join(' '))}R.push(...m);return R.join('\\n')}"""))
    await b.close()
asyncio.run(m())
