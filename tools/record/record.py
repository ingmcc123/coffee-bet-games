import asyncio,sys,base64,subprocess,time
from playwright.async_api import async_playwright as P
# 사용법: python3 record.py <게임 index.html 경로> <난수 숫자> <결과 이름> <최대 초>
import os,pathlib
page,seed,out,mx=pathlib.Path(sys.argv[1]).resolve(),sys.argv[2],sys.argv[3],float(sys.argv[4])
HERE=pathlib.Path(__file__).parent
FPS=30
async def main():
  async with P() as p:
    b=await p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox','--hide-scrollbars'])
    pg=await b.new_page(viewport={'width':432,'height':768},device_scale_factor=2.5);er=[]
    pg.on('pageerror',lambda e:er.append(str(e)))
    await pg.add_init_script(open(HERE/'inject.js').read().replace('__SEED__',seed))
    await pg.goto(page.as_uri(),wait_until='domcontentloaded');await pg.wait_for_timeout(1500)
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',f'{out}.v.mp4'],stdin=subprocess.PIPE)
    t=0;started=False;end=None;hold=0;wait=0;n=0
    while t<mx:
      t=await pg.evaluate(f'__step(1/{FPS})')
      if not started and t>1.6:started=True;await pg.evaluate("document.getElementById('start').click()")
      if started and await pg.locator('#play:visible').count():
        if hold>0:
          hold-=1
          if hold==0:await pg.evaluate("dispatchEvent(new Event('pointerup'))");wait=30
        elif wait>0:wait-=1
        else:
          n+=1;hold=[6,34,6,20,6,44][n%6];await pg.evaluate("document.getElementById('pour').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true}))")
      if started and end is None and await pg.is_visible('#res'):end=t+2.5
      if end and t>end:break
      ff.stdin.write(await pg.screenshot(type='jpeg',quality=93))
    ff.stdin.close();ff.wait()
    a=base64.b64decode(await pg.evaluate('__audio()'));open(f'{out}.pcm','wb').write(a)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{out}.v.mp4','-f','s16le','-ar','48000','-ac','1','-i',f'{out}.pcm','-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',f'{out}.mp4'],check=True)
    os.remove(f'{out}.v.mp4');os.remove(f'{out}.pcm')
    print(out,round(t,1),'done' if end else 'CUT',er,await pg.evaluate("document.querySelector('#facts')?.innerText||''"),flush=True)
asyncio.run(main())
