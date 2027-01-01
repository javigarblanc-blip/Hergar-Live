# tira.py puerto[/ruta] salida toma... : tira de fotos pequenas
import asyncio,sys
from playwright.async_api import async_playwright as P
from PIL import Image
async def m():
  async with P() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--no-sandbox'])
    g=await b.new_page(viewport=dict(width=390,height=560),device_scale_factor=1);g.on('pageerror',lambda e:print('ERR',e))
    a=sys.argv[1].split('/',1);await g.goto(f'http://localhost:{a[0]}/{a[1] if len(a)>1 else "index.html"}');await g.wait_for_timeout(7000);await g.evaluate('__b.cal&&__b.cal(0)')
    S=sys.argv[3:];n=min(6,len(S));W=Image.new('RGB',(390*n,400*-(-len(S)//n)))
    for i,k in enumerate(S):
      await g.evaluate('__b.'+k);await g.wait_for_timeout(900);await g.screenshot(path='yt.png');W.paste(Image.open('yt.png').crop((0,0,390,400)),(390*(i%n),400*(i//n)))
    W.save(sys.argv[2]);await b.close()
asyncio.run(m())
