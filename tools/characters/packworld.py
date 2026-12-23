"""Zet de omgeving-plaatjes (map van world.py) klein in art/ (w_*.webp). Daarna: python3 pack.py"""
import sys,os,glob
from PIL import Image,ImageFilter
src=sys.argv[1]; art=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','art')
for f in sorted(glob.glob(src+'/*.png')):
    n=os.path.basename(f)[:-4]
    if n.endswith('_s'): continue
    if n=='snow':
        im=Image.open(f).convert('RGB'); m=(231,240,249); im=Image.merge('RGB',[c.point(lambda v,m=m[i]:max(0,min(255,int(m+(v-m)*1.5)))) for i,c in enumerate(im.split())]); im.save(art+'/w_snow.webp',quality=74,method=6); continue
    a=Image.open(f).convert('RGBA'); s=f[:-4]+'_s.png'
    if os.path.exists(s):
        q=Image.open(s).convert('RGBA').split()[3]; W,H=a.size; e=int(min(W,H)*.13)
        edge=Image.new('L',(W,H),0); edge.paste(255,(e,e,W-e,H-e)); edge=edge.filter(ImageFilter.GaussianBlur(e*.42))
        base=next(i for i,c in enumerate(__import__('itertools').accumulate(q.histogram())) if c>=W*H//4)
        al=q.point(lambda v:int(max(0,min(255,(v-base*.8)*1.25))))
        al=Image.composite(al,Image.new('L',(W,H),0),edge); b=Image.new('RGBA',(W,H),(36,70,122,0)); b.putalpha(al); b.alpha_composite(a); a=b
    if n.startswith('ball'): r,g,b_,al=a.split(); a=Image.merge('RGBA',(r.point(lambda v:int(v*.86)),g.point(lambda v:int(v*.93)),b_,al))
    if n.startswith('hare'): a=a.transpose(Image.FLIP_LEFT_RIGHT)
    a.save(f'{art}/w_{n}.webp',quality=84,method=6,alpha_quality=88)
print(sum(os.path.getsize(x) for x in glob.glob(art+'/w_*'))//1024,'KB')
