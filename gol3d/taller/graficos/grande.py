# grande.py puerto salida toma... : fotos grandes
import asyncio,sys
from playwright.async_api import async_playwright as P
from PIL import Image
async def m():
  async with P() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--no-sandbox'])
    g=await b.new_page(viewport=dict(width=390,height=780),device_scale_factor=2);g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda e:e.type in('error','warning') and 'GPU stall' not in e.text and 'load resource' not in e.text and print(e.text[:1500]))
    await g.goto(f'http://localhost:{sys.argv[1].split('/')[0]}/'+(sys.argv[1].split('/',1)[1]+'/' if '/' in sys.argv[1] else '')+'index.html');await g.wait_for_timeout(8000)
    S=sys.argv[3:];n=min(3,len(S));W=Image.new('RGB',(780*n,1000*-(-len(S)//n)))
    for i,k in enumerate(S):
      await g.evaluate('__b.cal('+('1' if k[0]=='!' else '2')+')');k=k.lstrip('!')
      await g.evaluate('__b.'+k);await g.wait_for_timeout(1700);await g.evaluate('__b.cal(2)');await g.wait_for_timeout(800);await g.screenshot(path='y.png');W.paste(Image.open('y.png').crop((0,0,780,1000)),(780*(i%n),1000*(i//n)))
    W.save(sys.argv[2]);await b.close()
asyncio.run(m())
