import os
from PIL import Image, ImageDraw
os.chdir("android")
from PIL import ImageFilter
SRC=Image.open("../icons/icon.png").convert("RGBA")
def art(S, fg_only=False, round_=False):
    k=4; N=S*k
    im=Image.new('RGBA',(N,N),(0,0,0,0)); d=ImageDraw.Draw(im)
    if not fg_only:
        bg=Image.new('RGBA',(N,N)); bd=ImageDraw.Draw(bg)
        for y in range(N):
            t=y/N; bd.line([(0,y),(N,y)],fill=(int(70+40*t),int(160+50*t),int(225+20*t),255))
        m=Image.new('L',(N,N),0); md=ImageDraw.Draw(m)
        if round_: md.ellipse([0,0,N-1,N-1],fill=255)
        else: md.rounded_rectangle([0,0,N-1,N-1],radius=int(N*.22),fill=255)
        im.paste(bg,(0,0),m)
    sc=0.66 if fg_only else 1.0
    cx=cy=N/2
    P=lambda x,y:(cx+(x-.5)*N*sc, cy+(y-.5)*N*sc)
    d.ellipse([*P(.08,.70),*P(.92,1.05)],fill=(255,255,255,255))
    d.rounded_rectangle([*P(.28,.50),*P(.72,.64)],radius=int(N*.04*sc),fill=(214,60,60,255))
    d.line([P(.22,.70),P(.74,.70)],fill=(60,70,90,255),width=int(N*.035*sc))
    d.arc([*P(.16,.60),*P(.30,.76)],90,270,fill=(60,70,90,255),width=int(N*.035*sc))
    for x in (.36,.64): d.line([P(x,.64),P(x,.70)],fill=(60,70,90,255),width=int(N*.03*sc))
    d.ellipse([*P(.42,.30),*P(.58,.46)],fill=(255,214,170,255))
    d.pieslice([*P(.40,.24),*P(.60,.44)],180,360,fill=(40,100,200,255))
    d.ellipse([*P(.47,.20),*P(.53,.26)],fill=(255,255,255,255))
    for y in (.34,.44): d.line([P(.14,y),P(.30,y)],fill=(255,255,255,200),width=int(N*.02*sc))
    return im.resize((S,S),Image.LANCZOS)
def legacy(S,round_):
    im=SRC.resize((S,S),Image.LANCZOS)
    m=Image.new('L',(S*4,S*4),0); md=ImageDraw.Draw(m)
    if round_: md.ellipse([0,0,S*4-1,S*4-1],fill=255)
    else: md.rounded_rectangle([0,0,S*4-1,S*4-1],radius=int(S*4*.18),fill=255)
    m=m.resize((S,S),Image.LANCZOS)
    out=Image.new('RGBA',(S,S),(0,0,0,0)); out.paste(im,(0,0),m); return out
def fore(S):
    base=SRC.resize((S,S),Image.LANCZOS).filter(ImageFilter.GaussianBlur(S/10))
    inner=SRC.resize((int(S*.68),int(S*.68)),Image.LANCZOS)
    o=(S-inner.size[0])//2
    base.paste(inner,(o,o)); return base
for n,(a,f) in {'mdpi':(48,108),'hdpi':(72,162),'xhdpi':(96,216),'xxhdpi':(144,324),'xxxhdpi':(192,432)}.items():
    p=f'app/src/main/res/mipmap-{n}/'
    legacy(a,False).save(p+'ic_launcher.png'); legacy(a,True).save(p+'ic_launcher_round.png'); fore(f).save(p+'ic_launcher_foreground.png')
open('app/src/main/res/values/ic_launcher_background.xml','w').write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#DCEBF7</color>\n</resources>\n')


# opstartscherm: ons eigen icoon op sneeuwkleur in plaats van het standaardlogo
import glob
for f in glob.glob('app/src/main/res/drawable*/splash.png'):
    w,h=Image.open(f).size; S=int(min(w,h)*.4)
    im=Image.new('RGBA',(w,h),(234,245,253,255)); ic=legacy(S,False); im.paste(ic,((w-S)//2,(h-S)//2),ic); im.convert('RGB').save(f)

# ook het stukje scherm naast de camera gebruiken (geen zwarte balk bovenin)
st=open('app/src/main/res/values/styles.xml').read()
# sneeuwkleur achter het spel, ook als de telefoon op donker staat
nb='<item name="android:background">@null</item>'
if nb not in st: print('WARNING: background line not found in styles.xml')
st=st.replace(nb,nb+'\n        <item name="android:windowBackground">@color/snow</item>')
open('app/src/main/res/values/styles.xml','w').write(st)
open('app/src/main/res/values/snow.xml','w').write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="snow">#EEF6FD</color>\n</resources>\n')
cut='        <item name="android:windowLayoutInDisplayCutoutMode">shortEdges</item>\n    </style>'
os.makedirs('app/src/main/res/values-v28',exist_ok=True)
open('app/src/main/res/values-v28/styles.xml','w').write(st.replace('    </style>',cut))

m=open('app/src/main/AndroidManifest.xml').read()
m=m.replace('android:launchMode="singleTask"','android:launchMode="singleTask"\n            android:screenOrientation="portrait"')
import re
m=re.sub(r'\s*<!-- Permissions -->\s*<uses-permission android:name="android.permission.INTERNET" />','',m)
m=m.replace('</manifest>','    <uses-permission android:name="android.permission.VIBRATE" />\n</manifest>')
m=m.replace('android:allowBackup="true"','android:allowBackup="false"')
open('app/src/main/AndroidManifest.xml','w').write(m)
g=open('app/build.gradle').read()
if 'versionCode 1' not in g or 'versionName "1.0"' not in g: print('WARNING: version lines not found in build.gradle')
g=g.replace('versionCode 1','versionCode 6',1).replace('versionName "1.0"','versionName "1.5"',1)
g=g.replace('    buildTypes {\n        release {','''    signingConfigs {
        release {
            if (System.getenv("KEYSTORE_FILE")) {
                storeFile file(System.getenv("KEYSTORE_FILE"))
                storePassword System.getenv("KEYSTORE_PASSWORD")
                keyAlias System.getenv("KEY_ALIAS")
                keyPassword System.getenv("KEYSTORE_PASSWORD")
            }
        }
    }
    buildTypes {
        release {
            if (System.getenv("KEYSTORE_FILE")) { signingConfig signingConfigs.release }''',1)
open('app/build.gradle','w').write(g)
