import sys,base64,os
from playwright.sync_api import sync_playwright
G='/home/claude/snow-dash/'; O='/home/claude/store/'; os.makedirs(O,exist_ok=True)
s=open(G+'game.html').read().replace('devicePixelRatio||1,2)','devicePixelRatio||1,3)'); i=s.rindex('}\n</script>'); open('st.html','w').write(s[:i]+"window.__t={ev:s=>eval(s)};\n"+open('bot.js').read()+s[i:])
fonts='\n'.join(l for l in s.split('\n')[:14] if l.startswith('@font-face'))
V='g.objs.filter(q=>q.k==="%s"&&g.sy(q)>%d&&g.sy(q)<%d).length'
free='g.objs.every(q=>q.k==="ice"||q.done||q.k==="gift"||Math.hypot(q.x-g.px,g.sy(q)-370)>62)&&!g.banner'
free='g.objs.every(q=>q.k==="ice"||q.k==="orb"||q.done||q.k==="gift"||Math.hypot(q.x-g.px,g.sy(q)-365)>58)&&!g.banner&&g.inv<=0&&g.air<=0&&!g.dis&&g.px>62&&g.px<g.W-62'
SH=[('menu',None),
 ('play',dict(k='normal',outfit=0,maxT=60,err=.35,hor=.9,stop=f'g.dist>1000&&g.dist<4200&&{V%("gift",120,340)}>=1&&{V%("tree",110,600)}>=3&&{free}')),
 ('perk',dict(k='normal',outfit=14,maxT=30,err=.2,hor=1,stop=f'g.dist>1500&&{V%("orb",190,250)}>=3&&{free}')),
 ('ice',dict(k='normal',outfit=5,maxT=60,err=.2,hor=1,stop=f'!g.ap&&g.dist>2500&&g.dist<30000&&{V%("ice",150,340)}>=1&&{free}')),
 ('night',dict(k='normal',outfit=7,maxT=80,err=.4,hor=.9,stop=f'g.dist>13000&&g.dist<15500&&g.lead<125&&g.lead>45&&{V%("gift",130,340)}>=1&&{V%("tree",110,440)}>=2&&{free}')),
 ('heroes',None)]
CAP=dict(menu='One tap and you are off!',play='Tap to switch sides',perk='Choose your power',ice='Speed up on the ice',night='Escape the avalanche!',heroes='18 fun characters to collect')
if __name__=='__main__':
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); c=b.new_context(viewport={'width':412,'height':732},device_scale_factor=2.7,has_touch=True,is_mobile=True)
    for n,o in SH:
        pg=c.new_page(); pg.set_default_timeout(0); pg.goto('file:///home/claude/t/st.html'); pg.evaluate("localStorage.clear()"); ev=lambda s:pg.evaluate("s=>__t.ev(s)",s)
        ev("sv('sl-runs',9);sv('sl-best',{easy:890,normal:735,hard:380});sv('sl-bank',640);sv('sl-own',['Fox']);sv('sl-daily',{last:dayKey(),streak:3})"); pg.reload(); pg.wait_for_timeout(2500); ev("openDaily(false)")
        if n=='heroes': pg.tap('#wardBtn'); pg.wait_for_timeout(500); pg.tap('.chip[data-v="%d"]'%ev("OUT.findIndex(o=>o.n==='Dragon')<0?0:isOpen(OUT.findIndex(o=>o.n==='Fox'))?OUT.findIndex(o=>o.n==='Fox'):0")); pg.wait_for_timeout(900); pg.evaluate("(()=>{const p=document.querySelector('.panel'),c=document.querySelectorAll('#chipsA .chip')[4];p.scrollTop+=c.getBoundingClientRect().top-p.getBoundingClientRect().top-14})()"); pg.wait_for_timeout(300)
        elif n!='menu':
            ev("best.normal=0;best.hard=0;best.easy=0"); 
            for sd in range(1,60):
                ev('best.normal=0'); r=pg.evaluate("o=>__sim(o)",dict(o,seed=sd))
                if r['stopped']: break
            print(sd,r['stopped'],n,r['T'],r['score'],r['over'],r['gifts']); ev("paused=true;$('pauseL').classList.add('hidden')"); pg.wait_for_timeout(700)
        pg.screenshot(path=O+'raw_'+n+'.png'); pg.close()
    pg=b.new_page(viewport={'width':1080,'height':1920})
    for k,(n,_) in enumerate(SH):
        u=base64.b64encode(open(O+'raw_'+n+'.png','rb').read()).decode()
        pg.set_content(f"<style>{fonts} body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:linear-gradient(#1f7fe0,#8cc9f7 70%,#e8f4fd);font-family:Fredoka;display:flex;flex-direction:column;align-items:center}}h1{{margin:0;height:262px;display:flex;align-items:center;text-align:center;color:#fff;font-size:{78 if len(CAP[n])<28 else 68}px;line-height:1.08;font-weight:700;max-width:960px;text-shadow:0 5px 0 rgba(10,50,100,.35)}}img{{width:900px;border-radius:54px;border:12px solid #fff;box-shadow:0 24px 70px rgba(10,40,90,.4);display:block}}</style><h1>{CAP[n]}</h1><img src='data:image/png;base64,{u}'>"); pg.wait_for_timeout(500)
        pg.screenshot(path=O+f'screenshot-{k+1}-{n}.png')
    from PIL import Image,ImageEnhance
    im=Image.open('/home/claude/chars/icon.png').convert('RGB').crop((40,8,768,736)).resize((512,512),Image.LANCZOS); im=ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.07)).enhance(1.1); im.save(O+'icon-512.png')
    f=Image.open('/home/claude/chars/feat.png').convert('RGB'); ImageEnhance.Color(ImageEnhance.Brightness(f).enhance(1.06)).enhance(1.08).save('feat.png'); u=base64.b64encode(open('feat.png','rb').read()).decode()
    pg.set_viewport_size({'width':1024,'height':500}); pg.set_content(f"<style>{fonts} body{{margin:0;width:1024px;height:500px;background:url(data:image/png;base64,{u});font-family:Fredoka;overflow:hidden}}h1{{position:absolute;left:44px;top:84px;margin:0;font-size:104px;line-height:.92;color:#fff;font-weight:700;-webkit-text-stroke:18px #0f4c6b;paint-order:stroke fill;text-shadow:0 8px 0 rgba(10,50,90,.35)}}p{{position:absolute;left:50px;top:318px;margin:0;background:#ff5a4f;color:#fff;font-weight:600;font-size:34px;padding:10px 30px;border-radius:40px;box-shadow:0 5px 0 rgba(130,20,20,.35)}}</style><h1>Snow<br>Dash</h1><p>Escape the avalanche</p>"); pg.wait_for_timeout(400); pg.screenshot(path=O+'feature-graphic-1024x500.png')
    b.close()
  fs=[Image.open(O+f'screenshot-{k+1}-{n}.png').convert('RGB').resize((405,720)) for k,(n,_) in enumerate(SH)]; o=Image.new('RGB',(415*6,720)); [o.paste(m,(i*415,0)) for i,m in enumerate(fs)]; o.save('st.png')
  o=Image.new('RGB',(1024+20+512+20+120,512),'#777'); o.paste(Image.open(O+'feature-graphic-1024x500.png').convert('RGB'),(0,0)); ic=Image.open(O+'icon-512.png'); o.paste(ic,(1044,0)); o.paste(ic.resize((96,96)),(1576,0)); o.paste(ic.resize((48,48)),(1576,110)); o.save('st2.png')
