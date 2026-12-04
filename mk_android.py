import os
from PIL import Image, ImageDraw
os.chdir("android")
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
for n,(a,f) in {'mdpi':(48,108),'hdpi':(72,162),'xhdpi':(96,216),'xxhdpi':(144,324),'xxxhdpi':(192,432)}.items():
    p=f'app/src/main/res/mipmap-{n}/'
    art(a).save(p+'ic_launcher.png'); art(a,round_=True).save(p+'ic_launcher_round.png'); art(f,fg_only=True).save(p+'ic_launcher_foreground.png')
open('app/src/main/res/values/ic_launcher_background.xml','w').write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#58B4F0</color>\n</resources>\n')


m=open('app/src/main/AndroidManifest.xml').read()
m=m.replace('android:launchMode="singleTask"','android:launchMode="singleTask"\n            android:screenOrientation="portrait"')
import re
m=re.sub(r'\s*<!-- Permissions -->\s*<uses-permission android:name="android.permission.INTERNET" />','',m)
m=m.replace('android:allowBackup="true"','android:allowBackup="false"')
open('app/src/main/AndroidManifest.xml','w').write(m)
g=open('app/build.gradle').read()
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
