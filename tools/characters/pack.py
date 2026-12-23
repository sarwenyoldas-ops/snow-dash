"""Zet de 3D-plaatjes (map met PNG's) om naar kleine webp's in art/ en stopt ze in game.html.
gebruik: python3 pack.py <map met png's>   |   zonder map: alleen opnieuw in game.html zetten"""
import sys,os,base64,json,glob
from PIL import Image
root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); art=os.path.join(root,'art')
GEN=['beanie','santa','elf','viking','wizard','pirate','hero']
if len(sys.argv)>1:
    for f in sorted(glob.glob(sys.argv[1]+'/*_*_*.png')):
        n=os.path.basename(f)[:-4]
        if n.endswith('_m'): continue
        t,v,g=n.split('_'); key=t+'_'+v[0]+('_b' if g=='boy' else '')
        im=Image.open(f).convert('RGBA'); im.save(f'{art}/{key}.webp',quality=84,method=6,alpha_quality=90)
        m=Image.open(f[:-4]+'_m.png').convert('RGBA'); k=Image.new('RGBA',m.size,(0,0,0,255)); k.alpha_composite(m); k=k.convert('RGB')
        r,gr,_=k.split(); p=f'{art}/{key}_m.webp'
        if max(r.getextrema()[1],gr.getextrema()[1])<40:
            if os.path.exists(p): os.remove(p)
            continue
        k.resize((k.width//2,k.height//2),Image.BOX).point(lambda x:int(round(x/17))*17).save(p,lossless=True,method=6)
d={os.path.basename(f)[:-5]:base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob(art+'/*.webp'))}
p=os.path.join(root,'game.html'); s=open(p).read(); a='<script type="application/json" id="art">'; i=s.index(a)+len(a); j=s.index('</script>',i)
s=s[:i]+json.dumps(d,separators=(',',':'))+s[j:]; open(p,'w').write(s); print(len(d),'plaatjes, game.html',len(s)//1024,'KB')
