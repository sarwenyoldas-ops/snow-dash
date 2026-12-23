from lib import *
from mathutils import Vector
HC=(0,-.02,1.86)
# ---------- gedeelde delen ----------
def M():
    return dict(
     skin=mat('skin','#ffcdaa',.48,sss=.35,kind='skin',bump=('noise',60,.04)),
     hair=mat('hair','#dcb05c',.42,kind='hair',sheen=.2),
     steel=mat('steel','#aab7c6',.25,1), dark=mat('dark','#23262f',.55,bump=('noise',30,.15)),
     gold=mat('gold','#f0b63a',.25,1), white=mat('whitefur','#ffffff',.9,sheen=.2,emit=.03), eye=mat('eyew','#fbfbfb',.12,coat=1),
     black=mat('blk','#0c0b0f',.12,coat=1), glint=mat('glint','#ffffff',emit=2.2), rope=mat('rope','#d9c49a',.8,bump=('wave',22,.6)))
def sled(col,dark):
    w=mat('wood',col,.42,coat=.45,col2=dark,mix=('noise',5),bump=('noise',18,.15)); m=M()
    path=[(.8,.3),(.2,.3),(-.5,.3),(-1.1,.3),(-1.42,.36),(-1.56,.5),(-1.52,.64)]
    for x in(-.36,-.18,0,.18,.36): tube([(x,y,z) for y,z in path],.082,w,flat=(1,.3),seg=70)
    for y in(.55,-.2,-.95): tube([(-.46,y,.24),(.46,y,.24)],.05,w,flat=(1,.8),seg=8)
    for s in(-1,1):
        tube([(s*.42,.95,.05),(s*.42,0,.05),(s*.42,-1.1,.05),(s*.42,-1.55,.12),(s*.42,-1.78,.34),(s*.41,-1.66,.55),(s*.36,-1.54,.58)],.032,m['steel'],n=14,seg=80)
        for y in(.55,-.2,-.95): tube([(s*.42,y,.05),(s*.42,y,.25)],.028,m['steel'],n=12,seg=6)
def rope(hy=-.52,hz=.86,hx=.42):
    m=M()
    for s in(-1,1): tube([(s*hx,hy,hz),(s*.42,-1.0,.72),(s*.36,-1.5,.6)],.02,m['rope'],n=10,seg=40)
def legs(m,boot,sole=None,trim=None,puff=.05):
    for s in(-1,1):
        tube([(s*.17,.12,.5),(s*.24,-.42,.8),(s*.24,-.72,.68),(s*.23,-.98,.5)],[.2,.185,.16,.15],m,rf=lambda t:1+puff*math.sin(t*38),seg=80)
        if boot:
            tube([(s*.23,-.86,.57),(s*.23,-1.04,.46)],[.165,.155],boot,seg=10)
            ball((s*.24,-1.13,.53),(.15,.13,.23),boot,rot=(14,0,s*-6))
            tube([(s*.24,-1.2,.34),(s*.245,-1.25,.55),(s*.245,-1.2,.72)],.115,sole or mat('sole','#3a3230',.8,bump=('wave',14,.9)),flat=(1,.35),seg=20)
        if trim: fur(tube([(s*.23,-.83,.59),(s*.23,-.9,.55)],.17,trim,seg=8),2600,.07,.004,trim,comb=(0,0,0),curl=1)
def torso(m,puff=0,prof=None,sy=.86,bands=5):
    prof=prof or [(.02,.4),(.34,.42),(.43,.55),(.43,.75),(.41,.95),(.38,1.12),(.31,1.28),(.17,1.4),(.05,1.44)]
    rf=(lambda a,i,t:1+puff*(abs(math.sin(t*bands*math.pi))**.6-.6)+(puff*.22*math.sin(a*9+i*.5)*NR.uniform(.6,1) if puff else 0)) if puff else None
    return lathe(smooth_prof(prof,110),m,(0,.12,0),sc=(1,sy,1),rf=rf,n=128)
def arms(m,hand,puff=0,cuff=None,hx=.42,hy=-.52,hz=.86,r=(.17,.155,.13),thumb=True):
    for s in(-1,1):
        tube([(s*.3,.08,1.2),(s*.5,.02,1.05),(s*.56,-.16,.88),(s*(hx+.03),hy+.14,hz+.01)],[r[0],r[0],r[1],r[2]],m,rf=(lambda t:1+puff*(abs(math.sin(t*6*math.pi))**.6-.6)) if puff else None,seg=90)
        if hand:
            ball((s*hx,hy,hz),(.125,.15,.125),hand,rot=(0,0,s*12))
            if thumb: ball((s*(hx-.1),hy-.02,hz+.06),(.05,.085,.05),hand,rot=(20,0,s*30))
        if cuff: tube([(s*(hx+.035),hy+.17,hz+.01),(s*(hx+.01),hy+.08,hz+.005)],r[2]*1.12,cuff,seg=8)
def scarf(m,tail=True,knit=True,back=True):
    rf=lambda t:1+.05*math.sin(t*150)
    a=np.linspace(0,2*np.pi,24)
    tube([(.27*math.sin(q),.08-.25*math.cos(q),1.4+.03*math.sin(2*q)) for q in a],.115,m,rf=rf if knit else None,flat=(.95,1),seg=150)
    tube([(.25*math.sin(q+1),.07-.24*math.cos(q+1),1.47+.025*math.cos(2*q)) for q in a],.085,m,rf=rf if knit else None,seg=130)
    if tail:
        tube([(.13,-.25,1.38),(.17,-.36,1.2),(.19,-.38,1.0),(.2,-.36,.84)],[.08,.1,.11,.115],m,rf=lambda t:1+.045*math.sin(t*90),flat=(1,.4),seg=90)
        P=np.array([(x,-.36,.84) for x in np.linspace(.1,.3,60)]); C=P[:,None]+np.linspace(0,1,5)[None,:,None]*np.array([0,0,-.13]); C=C+NR.normal(0,.006,C.shape); strands(C,.008,m)
    if back: tube([(-.1,.33,1.38),(-.13,.47,1.18),(-.12,.5,.98)],[.08,.1,.11],m,rf=lambda t:1+.045*math.sin(t*70),flat=(1,.4),seg=70)
def surf(o,x,z):
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); ok,p,n,_=e.ray_cast(Vector((x,-3,z)),Vector((0,1,0))); return p.y if ok else -.4
def head(m,ears='human',cheeks=True):
    x,y,z=HC; obs=[ball(HC,(.46,.44,.46),m),ball((0,y-.06,z-.24),(.27,.29,.2),m),ball((0,y-.445,z-.085),(.058,.055,.05),m)]
    if cheeks: obs+=[ball((s*.23,y-.25,z-.15),(.17,.15,.14),m) for s in(-1,1)]
    if ears=='human': obs+=[ball((s*.455,y+.03,z-.05),(.05,.08,.11),m,rot=(0,s*12,0)) for s in(-1,1)]
    if ears=='elf': obs+=[tube([(s*.42,y+.02,z-.06),(s*.56,y+.05,z+.02),(s*.74,y+.1,z+.17)],[.1,.085,.02],m,flat=(1,.6),seg=30) for s in(-1,1)]
    return merge(obs,.017,m,8)
def eyes(h,iris='#5a3a22',x=.168,dz=-.03,r=.1,lid=None,brow=None,browdz=.185,lash=True,only=None,angry=0):
    m=M(); ir=mat('iris'+iris,iris,.15,coat=1,col2='#1d120a' if iris=='#5a3a22' else '#10243a',mix=('noise',40))
    for s in(-1,1):
        if only and s!=only: continue
        z=HC[2]+dz; y=surf(h,s*x,z)+r*.52
        ball((s*x,y,z),(r*.98,r*.8,r*1.12),m['eye']); gx=s*x-s*.006
        ball((gx,y-r*.55,z),(r*.72,r*.32,r*.78),ir); ball((gx,y-r*.72,z),(r*.43,r*.2,r*.47),m['black'])
        ball((gx-.026,y-r*.93,z+.034),(.019,.008,.021),m['glint']); ball((gx+.022,y-r*.9,z-.03),(.009,.005,.009),m['glint'])
        if lid:
            a=np.linspace(-1.25,1.25,16); arc=[(s*x+r*1.03*math.sin(q),y-r*.66*math.cos(q*.8),z+r*(1.06*math.cos(q)**.8+.02 if math.cos(q)>0 else 0)) for q in a]
            tube(arc,[.016]+[.03]*14+[.016],lid,n=12,seg=40)
            if lash: tube([(p[0],p[1]-.02,p[2]-.028) for p in arc],[.004]+[.0105]*14+[.004],m['black'],n=8,seg=40)
        if brow:
            pts=[(s*(x-.085),0,z+browdz+.004-angry*.05),(s*(x+.005),0,z+browdz+.024),(s*(x+.1),0,z+browdz-.028+angry*.05)]; pts=[(a,surf(h,a,c)-.012,c) for a,_,c in pts]
            tube(pts,[.02,.027,.012],brow,n=10,seg=20,flat=(1,.6))
def smile(h,w=.13,dz=-.225,open_=.075,cy=.035):
    m=M(); inner=mat('mouth','#7a1f26',.5); teeth=mat('teeth','#ffffff',.2,coat=.6); tong=mat('tongue','#e2707a',.4)
    z0=HC[2]+dz
    def patch(up,lo,mm,e,x0=w):
        n=24;k=6;v=[];f=[]
        for i in range(n+1):
            x=-x0+2*x0*i/n; a,b=up(x),lo(x)
            for j in range(k+1): z=a+(b-a)*j/k; v.append((x,surf(h,x,z)-e,z))
        for i in range(n):
            for j in range(k): q=i*(k+1)+j; f.append((q,q+k+1,q+k+2,q+1))
        mesh('p',v,f,mm)
    up=lambda x:z0+cy*(x/w)**2; lo=lambda x:up(x)-open_*max(0,1-(x/w)**2)**.6
    patch(up,lo,inner,.004); patch(lambda x:up(x)-.001,lambda x:max(lo(x),up(x)-.026),teeth,.009,w*.94)
    patch(lambda x:max(lo(x),z0-open_+.024*(1-(x/w*1.6)**2)),lo,tong,.008,w*.55)
    lip=mat('lip','#c96a5c',.4,sss=.2,kind='skin')
    tube([(x,surf(h,x,lo(x))-.004,lo(x)-.004) for x in np.linspace(-w,w,15)],[.006]+[.013]*13+[.006],lip,n=10,seg=40)
    for s in(-1,1): ball((s*(w+.004),surf(h,s*w,up(w))-.001,up(w)),(.012,.008,.012),lip)
def blush(h):
    c=mat('blush','#f29a86',.6,alpha=.34,kind='skin')
    for s in(-1,1): ball((s*.27,surf(h,s*.27,HC[2]-.14)+.024,HC[2]-.14),(.075,.03,.05),c)
def human(ears='human',iris='#5a3a22',lash=True,sm=True,only=None,angry=0,brow=True):
    m=M(); h=head(m['skin'],ears); eyes(h,iris,lid=m['skin'],brow=m['hair'] if brow else None,lash=lash,only=only,angry=angry)
    if sm: smile(h)
    return h
# ---------- haar ----------
def headpt(az,el,k=1.02): return (HC[0]+.46*k*math.cos(el)*math.sin(az),HC[1]-.44*k*math.cos(el)*math.cos(az),HC[2]+.46*k*math.sin(el))
def hairlocks(n,az0,az1,el0,length,sweep=0,rad=.0045,k=1.03,spread=.04,droop=0):
    """haarlokken die over het hoofd vallen, vanaf hoogte el0"""
    m=M()['hair']; K=10; C=np.empty((n,K,3)); cl=max(3,n//110); ca=NR.uniform(az0,az1,cl); cs=NR.normal(0,.13,cl); cz=NR.uniform(.75,1.1,cl)
    for i in range(n):
        az=NR.uniform(az0,az1); c=np.abs(ca-az).argmin(); L=length*cz[c]*NR.uniform(.85,1.05); e=el0+NR.normal(0,spread)
        for j in range(K):
            t=j/(K-1); a=az+(ca[c]-az)*.75*t+(sweep+cs[c])*t*t; q=e-L*t; lift=.045*math.sin(t*math.pi)+droop*t
            C[i,j]=headpt(a,q,k+lift+NR.normal(0,.004))
    strands(C,rad,m)
def cap(): # onderlaag van haar
    m=M()['hair']; o=ball((HC[0],HC[1]+.045,HC[2]+.03),(.457,.392,.45),m); return o
def locks(n=70):
    m=M()['hair']
    for i in range(n):
        az=i/n*6.283+NR.uniform(-.05,.05); front=abs((az+3.1416)%6.283-3.1416)<1.15
        if front: continue
        L=NR.uniform(1.3,1.6); tube([headpt(az+NR.normal(0,.06)*t,1.45-L*t,1.045+.05*math.sin(t*3.1)) for t in np.linspace(0,1,7)],[.02,.05,.062,.062,.055,.035,.006],m,n=10,seg=26,flat=(1.1,.6))
def braid(s,x=.44,z=1.72,y=.02,L=.62,tie=None,fwd=-.12):
    m=M()['hair']; n=7; K=8
    for i in range(n):
        t=i/(n-1); c=np.array([s*(x+.07*math.sin(t*2)),y+fwd*t,z-L*t]); r=.085*(1-.35*t)
        for d in(-1,1):
            o=ball(c+np.array([d*r*.45,-.01*d,(.02 if d>0 else -.02)]),(r*.62,r*.72,r*1.05),m,rot=(0,d*38,0)); fur(o,420,.05,.0035,m,comb=(-d*1.2,0,-1.4),curl=.1)
    e=c+np.array([0,0,-.07]); tube([e+[0,0,.035],e],.05,tie or mat('tie','#e8505b',.5),seg=6)
    P=e+NR.normal(0,.022,(260,3))*[1,1,.2]; D=np.array([0,0,-1.])+NR.normal(0,.22,(260,3)); strands(P[:,None]+np.linspace(0,1,K)[None,:,None]*D[:,None]*.13,.005,m)
def childhair(g,hat=True,tie=None):
    if hat:
        cap(); ball((HC[0],HC[1]+.07,HC[2]-.12),(.445,.39,.36),M()['hair']) # dicht achterhoofd
        if g=='girl':
            hairlocks(1500,-1.25,1.25,.62,.42,sweep=.18); hairlocks(1800,1.1,5.18,.2,.95,k=1.03,droop=.02)
            for s in(-1,1): braid(s,tie=tie)
        else:
            hairlocks(1500,-1.1,1.1,.62,.36,sweep=.3); hairlocks(700,1.15,1.6,.35,.55); hairlocks(700,-1.6,-1.15,.35,.55); hairlocks(2400,1.6,4.68,.2,.72)
def fluff(loc,r,m,n=5000,L=.09): o=ball(loc,r,m); fur(o,n,L,.004,m,comb=(0,0,-.15),curl=.9,clump=.5); return o
def beanie(m,brim,pom):
    x,y,z=HC; rib=lambda a,i,t:1+.022*math.sin(a*34)+.008*math.sin(i*1.4)
    lathe(smooth_prof([(.485,.06),(.51,.2),(.47,.4),(.33,.55),(.12,.63),(.01,.64)],60),m,(x,y+.04,z+.12),rot=(-11,0,0),rf=rib,n=300)
    lathe(smooth_prof([(.47,.02),(.525,.03),(.54,.12),(.525,.21),(.47,.22)],24),brim,(x,y+.04,z+.11),rot=(-11,0,0),rf=lambda a,i,t:1+.026*math.sin(a*40),n=320)
    fluff((x,y+.17,z+.81),.13,pom)
def zipper():
    m=M(); tube([(0,-.27,1.3),(0,-.262,1.1),(0,-.268,.8),(0,-.262,.55)],.016,m['steel'],n=8,seg=40)
# ---------- personages ----------
def classic(g):
    m=M(); sled('#c56a3c','#9a4824'); rope()
    j=mat('jk','#2f80d1',.42,coat=.12,bump=('noise',45,.12)); legs(mat('pt','#26456f',.6,bump=('noise',50,.15)),mat('bt','#6b4128',.55,bump=('noise',30,.2)),trim=m['white'])
    torso(j,.075); arms(j,mat('gl','#e8505b',.85,sheen=.5,bump=('wave',40,.5)),.09); zipper()
    k=mat('kn','#f7f5ef',.9,sheen=.6,bump=('wave',46,.5)); human(); childhair(g); scarf(k)
    beanie(mat('hat','#e8505b',.9,sheen=.6,bump=('wave',46,.4)),mat('hat2','#fbf8f2',.9,sheen=.6,bump=('wave',46,.4)),m['white'])

def shell(c,r,hole,m,rim=None,rimr=.03,n=220,rot=0):
    """bol met een opening aan de voorkant; hole=(halve breedte, onder, boven) in x/z t.o.v. midden, afgerond"""
    w,lo,hi=hole; cz=(lo+hi)/2; hh=(hi-lo)/2; V=[];F=[]
    el_=np.linspace(-np.pi/2+.001,np.pi/2-.001,n//2); az=np.linspace(0,2*np.pi,n,endpoint=False)
    for e in el_:
        for a in az: V.append((c[0]+r[0]*math.cos(e)*math.sin(a),c[1]-r[1]*math.cos(e)*math.cos(a),c[2]+r[2]*math.sin(e)))
    def inside(p): x=(p[0]-c[0])/w; z=(p[2]-c[2]-cz)/hh; return p[1]<c[1] and abs(x)**3+abs(z)**3<1
    for i in range(len(el_)-1):
        for j in range(n):
            q=(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)
            if not any(inside(V[k]) for k in q): F.append(q)
    o=mesh('shell',V,F,m); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.025
    if rim:
        P=[]
        for q in np.linspace(0,2*np.pi,80):
            ca,sa=math.cos(q),math.sin(q); k=(abs(ca)**3+abs(sa)**3)**(-1/3); x=w*k*ca; z=cz+hh*k*sa
            P.append((c[0]+x,c[1]-r[1]*math.sqrt(max(.01,1-(x/r[0])**2-(z/r[2])**2))-.004,c[2]+z))
        tube(P,rimr,rim,n=14,seg=200)
    return o
def buttons(m,zs,y=-.262,x=0,r=.035):
    for z in zs: ball((x,y,z),(r,r*.5,r),m)
def belt(m,buckle,z=.74,r=.445):
    lathe([(r-.02,z-.06),(r+.012,z-.055),(r+.012,z+.055),(r-.02,z+.06)],m,(0,.12,0),sc=(1,.87,1),n=128)
    if buckle:
        for a in((0,-.29,z+.065,.2,.03),(0,-.29,z-.065,.2,.03)): box(a[:3],(a[3],.05,a[4]),buckle,bev=.01)
        for x in(-.09,.09): box((x,-.29,z),(.03,.05,.16),buckle,bev=.01)
def furring(z,r,m,cnt=6000,L=.08,sy=.87,rad=.07,y=.12):
    a=np.linspace(0,2*np.pi,30); o=tube([(r*math.sin(q),y-r*sy*math.cos(q),z) for q in a],rad,m,seg=90); fur(o,cnt,L,.004,m,comb=(0,0,-.1),curl=.9,clump=.5)
def santa(g):
    m=M(); sled('#8a4b2d','#5d2f1a'); rope(); v=mat('vel','#c4202c',.75,sheen=.9,bump=('noise',70,.25))
    legs(mat('vp','#a81a26',.75,sheen=.9,bump=('noise',70,.25)),mat('bt','#1c1b20',.25,coat=.5),trim=m['white']); torso(v); arms(v,mat('gl','#f7f5ef',.85,sheen=.5,bump=('wave',40,.5)),0)
    for s in(-1,1): fur(tube([(s*.47,-.36,.87),(s*.44,-.42,.865)],.15,m['white'],seg=8),2500,.06,.004,m['white'],comb=(0,0,0),curl=1)
    furring(1.4,.27,m['white'],5000,rad=.09); furring(.5,.4,m['white'],4500)
    fur(tube([(0,-.24,1.32),(0,-.25,1.05),(0,-.27,.84)],.05,m['white'],seg=20),2600,.05,.004,m['white'],curl=1)
    belt(mat('belt','#17161a',.3,coat=.5),m['gold']); human(); childhair(g,tie=v)
    x,y,z=HC
    def bend(p): t=np.clip((p[:,2]-.25)/.75,0,1)[:,None]; return p+np.hstack([.42*t**2,.12*t,-.42*t**2.2])
    lathe(smooth_prof([(.485,.05),(.5,.2),(.42,.42),(.29,.66),(.17,.86),(.06,1.0),(.01,1.02)],70),v,(x,y+.04,z+.12),rot=(-11,0,0),post=bend,n=128,rf=lambda a,i,t:1+.02*math.sin(a*5+t*9)*t)
    a=np.linspace(0,2*np.pi,30); o=tube([(x+.475*math.sin(q),y+.03-.475*math.cos(q),z+.19+.09*-math.cos(q)*-1*-.0+.085*(1-math.cos(q))*-.5+.06) for q in a],.085,m['white'],seg=110); fur(o,9000,.075,.004,m['white'],comb=(0,0,0),curl=.9,clump=.5)
    fluff((x+.46,y+.36,z+.66),.12,m['white'])
def elf(g):
    m=M(); sled('#d9a441','#b07a24'); rope(); gr=mat('felt','#23894a',.9,sheen=.7,bump=('noise',80,.35)); rd=mat('red','#d8323f',.85,sheen=.6,bump=('noise',80,.3)); wh=mat('wh','#f6f3ea',.85,sheen=.5)
    for s in(-1,1):
        P=[(s*.17,.12,.5),(s*.24,-.42,.8),(s*.24,-.72,.68),(s*.23,-.98,.5)]; T=np.array(P); 
        for i in range(9):
            a,b=i/9,(i+1)/9; f=lambda t:tuple(np.array([np.interp(t,[0,.5,.75,1],T[:,k]) for k in range(3)])); tube([f(a),f((a+b)/2),f(b)],.155,rd if i%2 else wh,seg=8)
        tube([(s*.23,-.9,.56),(s*.24,-1.1,.47),(s*.25,-1.32,.52),(s*.25,-1.44,.68),(s*.25,-1.36,.78)],[.17,.16,.12,.07,.03],gr,seg=50); ball((s*.25,-1.33,.8),.05,m['gold'])
    torso(gr); arms(gr,mat('gl','#e9e4d6',.85,sheen=.5,bump=('wave',40,.4)),0,cuff=rd); belt(mat('belt','#5a3a22',.45),m['gold'])
    for k in range(12):
        q=k*2*math.pi/12+.26; c=(.33*math.sin(q),.1-.3*math.cos(q),1.28); prism([(-.1,.09),(.1,.09),(0,-.15)],.03,rd,c,rot=(-28*math.cos(q),0,0) if False else (0,0,math.degrees(q)),bev=.012); ball((.36*math.sin(q),.1-.335*math.cos(q),1.13),.026,m['gold'])
    scarf(rd,tail=False,back=False); human('elf',iris='#2f7d4a'); childhair(g,tie=rd); x,y,z=HC
    def bend(p): t=np.clip((p[:,2]-.3)/.62,0,1)[:,None]; return p+np.hstack([-.3*t**2,.1*t,-.12*t**2.5])
    lathe(smooth_prof([(.485,.05),(.49,.2),(.4,.38),(.27,.58),(.14,.79),(.04,.93),(.01,.95)],70),gr,(x,y+.04,z+.12),rot=(-11,0,0),post=bend,n=128)
    lathe(smooth_prof([(.47,.02),(.52,.03),(.53,.11),(.515,.18),(.47,.19)],24),rd,(x,y+.04,z+.11),rot=(-11,0,0),n=128); ball((x-.31,y+.33,z+.94),.085,m['gold'])
def penguin(g):
    m=M(); sled('#4aa3df','#2b78b4'); bk=mat('feath','#1d2531',.45,sheen=.35,bump=('noise',55,.3)); w=mat('belly','#fbfcfd',.6,sheen=.4,bump=('noise',55,.15)); o=mat('beak','#ff9420',.35,coat=.4)
    merge([ball((0,.12,.95),(.5,.44,.62),bk),ball((0,.02,1.75),(.47,.45,.45),bk),ball((0,.08,1.4),(.4,.38,.3),bk)],.022,bk,14)
    ball((0,.03,.92),(.42,.42,.54),w); h=merge([ball((s*.17,-.09,1.72),(.24,.37,.3),w) for s in(-1,1)]+[ball((0,-.1,1.6),(.3,.355,.22),w)],.018,w,8)
    eyes(h,'#3a2a20',x=.165,dz=-.07,r=.088,brow=None); 
    ball((0,-.53,1.63),(.12,.16,.06),o,rot=(8,0,0)); ball((0,-.5,1.585),(.095,.12,.04),mat('beak2','#e07a10',.4))
    for s in(-1,1):
        tube([(s*.42,.08,1.3),(s*.62,-.02,1.05),(s*.7,-.18,.82)],[.13,.15,.06],bk,flat=(.4,1),seg=40)
        for k in(-1,0,1): tube([(s*.24,-.35,.42),(s*.26+k*.07,-.72,.46),(s*.27+k*.12,-.98,.56)],[.1,.085,.06],o,seg=24)
        ball((s*.29,-.32,1.5),(.07,.04,.05),mat('bl','#ff9a9a',.6,alpha=.45))
    k=mat('kn','#e8404d',.9,sheen=.6,bump=('wave',46,.5)); scarf(k,back=False); a=np.linspace(0,2*np.pi,40); tube([(.41*math.sin(q),.08-.4*math.cos(q),1.34+.02*math.sin(2*q)) for q in a],.1,k,rf=lambda t:1+.05*math.sin(t*190),flat=(.8,1),seg=220); tube([(-.1,.4,1.38),(-.14,.55,1.2),(-.14,.63,1.0),(-.13,.62,.85)],[.08,.1,.11,.11],k,rf=lambda t:1+.045*math.sin(t*70),flat=(1,.4),seg=70)
def snowman(g):
    m=M(); sled('#9b6a43','#6f4526'); sn=mat('snow','#f4f9ff',.75,sss=.25,bump=('noise',26,.5)); co=mat('coal','#1a1c22',.5,bump=('vor',14,.8)); br=mat('bark','#5b3d28',.8,bump=('noise',26,.8))
    def lump(v): 
        c=v.mean(0); d=v-c; return c+d*(1+.018*np.sin(v[:,:1]*9+1)*np.cos(v[:,2:]*8)+.012*np.sin(v[:,1:2]*17+v[:,2:]*13))
    ball((0,.12,.82),(.56,.52,.5),sn,disp=lump); h=ball((0,.04,1.66),(.45,.44,.42),sn,disp=lump)
    for s in(-1,1): ball((s*.23,-.52,.45),(.2,.26,.17),sn,disp=lump); ball((s*.165,surf(h,s*.165,1.74)-.005,1.74),(.066,.045,.076),co); ball((s*.165-.02,surf(h,s*.165,1.74)-.05,1.765),(.016,.01,.018),m['glint'])
    for q in np.linspace(-.85,.85,7): xx=.24*math.sin(q); zz=1.62-.17*math.cos(q); ball((xx,surf(h,xx,zz)-.003,zz),(.028,.022,.028),co)
    tube([(0,-.36,1.65),(.01,-.55,1.635),(.03,-.8,1.6)],[.075,.055,.012],mat('carrot','#ff7d1c',.5,bump=('wave',9,.5)),seg=40)
    for z,y in((1.08,-.385),(.86,-.435),(.64,-.415)): ball((0,y+.03,z),(.05,.04,.05),co)
    for s in(-1,1):
        tube([(s*.45,.05,1.05),(s*.68,-.12,1.02),(s*.62,-.42,.95)],[.04,.034,.026],br,seg=30)
        for d in((.1,-.1,.08),(-.02,-.15,.09),(-.1,-.1,.03)): tube([(s*.62,-.42,.95),(s*(.62+d[0]),-.42+d[1],.95+d[2])],[.022,.012],br,seg=8)
    scarf(mat('kn','#e0333f',.9,sheen=.6,bump=('wave',46,.5))); hf=mat('hatf','#20232c',.6,sheen=.5); 
    lathe(smooth_prof([(.02,0),(.6,.0),(.62,.03),(.58,.055),(.36,.06),(.35,.3),(.38,.58),(.37,.61),(.02,.62)],90),hf,(0,.08,2.0),rot=(-9,5,0)); lathe([(.355,.07),(.367,.08),(.363,.2),(.35,.21)],mat('band','#e0333f',.6,sheen=.4),(0,.08,2.0),rot=(-9,5,0))
    for s in(-1,1): ball((.3+s*.045,-.26,2.14),(.07,.03,.035),mat('holly','#2f9e5b',.5),rot=(0,s*-30,0))
    ball((.3,-.29,2.13),.03,mat('berry','#e0333f',.3,coat=.6))
def astro(g):
    m=M(); sled('#6b7c93','#4b5a6e'); rope(); su=mat('suit','#eef1f5',.5,bump=('noise',50,.12),coat=.1); gr=mat('grey','#8e9aaa',.5); orr=mat('oran','#f58a1f',.4,coat=.3)
    legs(su,mat('bt','#8e9aaa',.5),puff=.045); torso(su,.05,bands=4); arms(su,mat('gl','#5e6b7c',.55),.09,cuff=orr)
    box((0,-.27,1.02),(.4,.12,.27),mat('pan','#c9d2dd',.4,coat=.3),bev=.03)
    for x,c in((-.11,'#ff4d4d'),(0,'#3fd07a'),(.11,'#3fa9ff')): ball((x,-.335,1.07),(.03,.02,.03),mat('l'+c,c,.3,emit=1.2))
    box((0,-.335,.96),(.27,.02,.05),mat('scr','#16324a',.2,coat=.5),bev=.008)
    box((0,.6,1.02),(.62,.3,.72),mat('pack','#d6dde6',.45,coat=.2),bev=.07)
    for s in(-1,1): tube([(s*.17,.78,.75),(s*.17,.78,1.28)],.09,orr,seg=12); 
    ball((0,.78,1.3),(.05,.03,.05),mat('l#ff4d4d','#ff4d4d',.3,emit=1.2))
    a=np.linspace(0,2*np.pi,30); tube([(.36*math.sin(q),.06-.34*math.cos(q),1.4) for q in a],.07,gr,seg=80)
    human(); hairlocks(2600,-1.5,1.5,.95,.55,sweep=.3); cap(); 
    c=(0,.02,1.9); shell(c,(.66,.64,.63),(.5,-.36,.34),su,orr,.04); gl=mat('glass','#eaf6ff',.03,kind='glass',alpha=.05,coat=1); l=bpy.data.lights.new('v','POINT'); l.energy=9; l.shadow_soft_size=.3; l.color=(1,.95,.88); q=bpy.data.objects.new('v',l); bpy.context.scene.collection.objects.link(q); q.location=(0,-1.05,2.15); o=shell(c,(.645,.625,.615),(.001,-.001,.001),gl)
    for s in(-1,1): lathe([(.14,-.05),(.15,0),(.13,.05),(.01,.055)],gr,(s*.64,.05,1.88),rot=(0,s*90,0))
    tube([(-.4,.1,2.35),(-.46,.12,2.66)],.018,m['steel'],seg=6); ball((-.46,.12,2.68),.045,mat('l#ff4d4d','#ff4d4d'))
# ---------- dieren ----------
def furbody(fm,pm=None,n=26000,L=.085,belly=None,pads=None):
    u=mat(fm.name+'u','#ffffff') if False else fm
    b=merge([ball((0,.12,.88),(.47,.42,.52),u),ball((0,.1,1.28),(.34,.31,.24),u)]+[tube([(s*.18,.1,.55),(s*.27,-.42,.68),(s*.26,-.85,.5)],[.23,.2,.17],u) for s in(-1,1)]+[tube([(s*.3,.06,1.2),(s*.54,-.05,.98),(s*.43,-.42,.86)],[.17,.16,.14],u) for s in(-1,1)],.03,u,10)
    f=lambda P:(P[:,1]>-.66)&~((np.abs(P[:,0])>.3)&(P[:,1]<-.33)&(P[:,2]>.7))
    bl=lambda P:((P[:,0]/.3)**2+((P[:,2]-.95)/.45)**2<1)&(P[:,1]<-.12)
    fur(b,n,L,.0045,fm,keep=lambda P:f(P)&(~bl(P) if belly else True)); 
    if belly: fur(b,n,L,.0045,belly,keep=lambda P:f(P)&bl(P))
    q=pm or fm; fur(b,n,L*.8,.0045,q,keep=lambda P:~f(P))
    for s in(-1,1):
        o=ball((s*.27,-1.05,.55),(.17,.14,.2),q); fur(o,3500,.06,.0045,q,keep=lambda P:~((P[:,1]<-1.12)))
        if pads:
            ball((s*.27,-1.165,.51),(.085,.035,.075),pads)
            for k in(-1,0,1): ball((s*.27+k*.075,-1.15,.655-abs(k)*.02),(.033,.03,.035),pads)
        o=ball((s*.41,-.52,.86),(.13,.14,.12),q); fur(o,2600,.05,.0045,q)
    return b
def snout(noseM,y=-.6,z=None,sz=(.085,.055,.06)):
    ball((0,y,z),sz,noseM)
def animalsmile(h,z,w=.12,m_=None):
    k=mat('line','#2a1a1a',.5)
    for s in(-1,1): tube([(0,surf(h,0,z+.03)-.05,z+.03),(s*w*.3,surf(h,s*w*.3,z-.035)-.05,z-.035),(s*w*.75,surf(h,s*w*.75,z-.025)-.05,z-.025),(s*w*1.12,surf(h,s*w*1.12,z+.05)-.045,z+.05)],[.012,.013,.013,.007],k,n=8,seg=30)
def animalhead(fm,muz,ears,noseM,eyec,n=30000,L=.06,muzzle=(.21,.2,.15),mz=-.17,facekeep=None,my=-.36):
    x,y,z=HC; h=merge([ball(HC,(.47,.43,.43),fm),ball((0,y+my,z+mz),muzzle,fm)]+[ball((s*.24,y-.2,z-.17),(.21,.2,.18),fm) for s in(-1,1)],.02,fm,8)
    eye=lambda P:sum(((np.abs(P[:,0])-.17)/.1)**2+((P[:,2]-(z-.0))/.105)**2<1 for _ in(0,)).astype(bool)&(P[:,1]<-.2)
    isM=facekeep or (lambda P:((P[:,0]/(muzzle[0]*1.15))**2+((P[:,2]-(z+mz))/(muzzle[2]*1.2))**2<1)&(P[:,1]<-.2))
    nose=lambda P:(P[:,0]/.09)**2+((P[:,2]-(z+mz+.09))/.06)**2<1
    LL=lambda P:np.where(isM(P)&(P[:,1]<-.2),L*.4,L); cb=lambda P:np.c_[P[:,0]*1.5,np.full(len(P),.5),(P[:,2]-z)*.6-.25]
    fur(h,n,LL,.0045,fm,keep=lambda P:~eye(P)&~isM(P),comb=cb); fur(h,n,LL,.004,muz,keep=lambda P:isM(P)&~eye(P)&~(nose(P)&(P[:,1]<-.4)),comb=cb)
    eyes(h,eyec,x=.17,dz=0,r=.092,brow=None); yn=surf(h,0,z+mz+.09); snout(noseM,yn-.02,z+mz+.09); animalsmile(h,z+mz-.045); return h
def bear(g):
    m=M(); sled('#4aa3df','#2b78b4'); f=mat('pf','#ffffff',.9,sheen=.2,emit=.03); w=mat('pw','#ffffff',.9,sheen=.2,emit=.03); k=mat('nose','#1f1d22',.25,coat=.7)
    furbody(f,L=.09,pads=mat('pad','#4a4248',.6)); x,y,z=HC
    for s in(-1,1): o=ball((s*.35,y+.06,z+.35),(.14,.08,.14),f); fur(o,4500,.05,.0045,f); ball((s*.35,y-.015,z+.345),(.08,.03,.08),mat('inn','#e6a9a2',.7,sheen=.6))
    animalhead(f,w,None,k,'#3a2616',muzzle=(.2,.22,.15)); scarf(mat('kn','#3fa9d8',.9,sheen=.6,bump=('wave',46,.5)),back=False)
def fox(g):
    m=M(); sled('#2f9e5b','#1f7340'); f=mat('ff','#ff8a2c',.7,sheen=.4); w=mat('fw','#fffaf2',.9,sheen=.2,emit=.03); d=mat('fd','#4a2c1e',.7,sheen=.3); k=mat('nose','#1f1d22',.25,coat=.7)
    furbody(f,pm=d,belly=w,pads=None); x,y,z=HC
    for s in(-1,1):
        o=lathe(smooth_prof([(.19,-.05),(.17,.12),(.1,.32),(.01,.47)],30),f,(s*.29,y+.05,z+.3),rot=(-6,s*17,0),sc=(1,.5,1)); fur(o,5000,.045,.004,f,comb=(0,.3,.7),keep=lambda P:P[:,2]<z+.62); fur(o,2200,.045,.004,d,comb=(0,.3,.7),keep=lambda P:P[:,2]>=z+.58)
        q=lathe(smooth_prof([(.12,0),(.1,.12),(.05,.26),(.005,.34)],20),w,(s*.29,y-.025,z+.32),rot=(-6,s*17,0),sc=(1,.4,1)); fur(q,1500,.05,.004,w,comb=(0,-.2,.6))
    fk=lambda P:(P[:,1]<-.05)&(P[:,2]<z-.1+.25*np.abs(P[:,0]))
    animalhead(f,w,None,k,'#7a4a12',muzzle=(.15,.27,.12),mz=-.16,facekeep=fk,my=-.4)
    T=[(.25,.5,.5),(.62,.75,.55),(.88,.62,.95),(.86,.42,1.35)]; o=tube(T,[.1,.2,.22,.06],f,seg=60); fur(o,15000,.14,.0045,f,comb=(0,0,.5),keep=lambda P:P[:,2]<1.1); fur(o,14000,.14,.0045,w,comb=(0,0,.5),keep=lambda P:P[:,2]>=1.06)
    scarf(mat('kn','#2f9e8b',.9,sheen=.6,bump=('wave',46,.5)),back=False)
def yeti(g):
    m=M(); sled('#c9962a','#96690f'); f=mat('yf','#ffc93c',.6,sheen=.3,emit=.06); w=mat('yw','#ffffff',.9,sheen=.2,emit=.03); sk=mat('ys','#86b4d6',.55,sss=.2,bump=('noise',40,.15))
    b=merge([ball((0,.12,.92),(.54,.48,.58),f),ball((0,.1,1.4),(.42,.38,.26),f)]+[tube([(s*.18,.1,.55),(s*.3,-.42,.68),(s*.28,-.85,.5)],[.25,.22,.19],f) for s in(-1,1)]+[tube([(s*.36,.06,1.3),(s*.64,-.05,1.0),(s*.47,-.42,.86)],[.2,.19,.16],f) for s in(-1,1)],.03,f,10)
    fur(b,42000,.15,.0055,f,comb=(0,0,-.9))
    for s in(-1,1): 
        o=ball((s*.28,-1.05,.55),(.2,.15,.21),sk); fur(o,2500,.11,.005,f,keep=lambda P:P[:,1]>-1.05)
        for k in(-1,0,1): ball((s*.28+k*.1,-1.18,.7-abs(k)*.03),(.055,.06,.06),sk)
        ball((s*.44,-.54,.86),(.14,.14,.12),sk)
        for k in(-1,0,1): ball((s*.44+k*.07,-.66,.84),(.04,.06,.05),sk)
    x,y,z=HC; h=merge([ball(HC,(.45,.42,.44),sk),ball((0,y-.3,z-.16),(.27,.2,.18),sk)]+[ball((s*.17,y-.34,z+.13),(.15,.1,.06),sk) for s in(-1,1)],.02,sk,8)
    face=lambda P:((P[:,0]/.34)**2+((P[:,2]-(z-.06))/.31)**2<1)&(P[:,1]<-.1)
    fur(h,30000,.15,.0055,w,keep=lambda P:~face(P),comb=lambda P:np.c_[P[:,0]*1.2,np.full(len(P),.3),(P[:,2]-z)*.5-.3])
    eyes(h,'#8a5a10',x=.155,dz=-.0,r=.088,lid=sk,brow=w,browdz=.17,lash=False); ball((0,surf(h,0,z-.11)-.015,z-.11),(.075,.045,.05),mat('yn','#4d7ea3',.35,coat=.5)); smile(h,.14,-.215,.07)
    for s in(-1,1): lathe([(.001,-.07),(.02,-.02),(.024,.01)],mat('teeth','#ffffff'),(s*.075,surf(h,s*.075,z-.23)-.016,z-.225)); tube([(s*.36,y+.02,z+.22),(s*.62,y,z+.3),(s*.7,y-.04,z+.55),(s*.6,y-.06,z+.74)],[.11,.095,.06,.012],m['gold'],rf=lambda t:1+.05*math.sin(t*70),seg=90)
def unicorn(g):
    m=M(); sled('#8f6bd1','#6a47ad'); rope(); p=mat('jk','#ec6fb6',.38,coat=.2,bump=('noise',45,.12)); hs=mat('horse','#fdeef6',.6,sheen=.8,sss=.15,bump=('noise',80,.12)); hf=mat('hoof','#8f5fc9',.3,coat=.6)
    legs(mat('pt','#9a63cf',.55,bump=('noise',50,.15)),hf,trim=m['white']); torso(p,.075); arms(p,hf,.09,thumb=False); zipper(); x,y,z=HC
    h=merge([ball(HC,(.45,.42,.45),hs),ball((0,y-.36,z-.19),(.24,.26,.19),hs)]+[ball((s*.22,y-.2,z-.12),(.19,.2,.2),hs) for s in(-1,1)],.02,hs,10)
    pk=mat('muz','#f7b3d3',.55,sheen=.6,sss=.2)
    for s in(-1,1):
        ball((s*.085,surf(h,s*.085,z-.14)-.001,z-.14),(.026,.012,.034),mat('nos','#b9608f',.6)); lathe(smooth_prof([(.12,-.03),(.13,.1),(.07,.25),(.005,.36)],24),hs,(s*.27,y+.03,z+.33),rot=(-4,s*18,0),sc=(1,.5,1)); lathe(smooth_prof([(.075,0),(.075,.08),(.035,.19),(.004,.25)],20),pk,(s*.272,y-.035,z+.35),rot=(-4,s*18,0),sc=(1,.35,1))
        ball((s*.27,surf(h,s*.27,z-.12)+.02,z-.12),(.075,.03,.05),mat('bl','#ff8fbc',.6,alpha=.45))
    eyes(h,'#7a4fc4',x=.185,dz=.03,r=.1,lid=hs,brow=None); animalsmile(h,z-.27,.11)
    def tw(v): return v
    lathe([(max(.004,.085*(1-t)),t*.62) for t in np.linspace(0,1,90)],m['gold'],(0,y-.17,z+.38),rot=(14,0,0),n=60,rf=lambda a,i,t:1+.16*math.sin(a+t*34))
    cols=['#ff7ab8','#ffb35c','#fff07a','#7fe3a4','#6cc8ff','#b58cff']
    for i,c in enumerate(cols):
        mm=mat('mane%d'%i,c,.4,sheen=.4)
        for r in range(5):
            u=(i+.5)/6; sx=NR.uniform(-.09,.09); s=1 if (i+r)%2 else -1
            P=np.array([(sx,y-.3+u*.62,z+.44-(u-.35)**2*.7),(s*.24,y-.3+u*.8,z+.42),(s*(.44+.04*r%.1),y-.12+u*.62,z+.05),(s*(.45+NR.uniform(-.05,.08)),y+.02+u*.5,z-.35-NR.uniform(0,.25))]) if u>.28 else np.array([(sx,y-.2,z+.44),(sx+.09*s,y-.4,z+.4),(sx+.19*s,y-.44,z+.22)])
            tube(P,[.045]+[.06]*(len(P)-2)+[.008],mm,n=14,seg=50,flat=(1,.7),rf=lambda t:1+.1*math.sin(t*26))
    for i,c in enumerate(cols*2):
        q=(i-5.5)*.075; tube([(q*.5,y+.02,z+.45),(q*1.2+.03*(-1)**i,y+.34,z+.3),(q*1.5,y+.47,z-.02),(q*1.4+.04*(-1)**i,y+.5,z-.4-.1*(i%3))],[.04,.06,.06,.008],mat('mane%d'%(i%6),c),n=14,seg=50,flat=(1,.7),rf=lambda t:1+.1*math.sin(t*26))
    scarf(mat('kn','#46cdbd',.9,sheen=.6,bump=('wave',46,.5)))
def dragon(g):
    m=M(); sled('#c2542b','#8f3515'); sc_=mat('scale','#2fa561',.35,coat=.35,bump=('vor',17,.9),col2='#1f8a4e',mix=('noise',5)); be=mat('bel','#ffd98a',.5,coat=.2); ho=mat('horn','#f7b03c',.35,coat=.4); wi=mat('wing','#f08a3a',.5,sss=.2)
    b=merge([ball((0,.12,.88),(.47,.43,.52),sc_),ball((0,.1,1.32),(.32,.3,.26),sc_)]+[tube([(s*.18,.1,.55),(s*.28,-.42,.68),(s*.26,-.88,.5)],[.22,.2,.17],sc_) for s in(-1,1)]+[ball((s*.27,-1.05,.55),(.17,.16,.19),sc_) for s in(-1,1)]+[tube([(s*.28,.06,1.22),(s*.52,-.05,.98),(s*.42,-.48,.86)],[.15,.14,.125],sc_) for s in(-1,1)]+[tube([(0,.45,.5),(.4,.85,.42),(.78,.8,.48),(.92,.5,.62)],[.26,.18,.11,.04],sc_)],.026,sc_,8)
    for i,zz in enumerate(np.linspace(.62,1.24,6)): w=.3-.45*abs(zz-.85)**1.5; ball((0,.02,zz),(w,.4 if zz<1 else .37-(zz-1)*.22,.075),be)
    for s in(-1,1):
        for k in(-1,0,1): lathe([(.045,0),(.03,.06),(.002,.12)],ho,(s*.27+k*.09,-1.17,.66-abs(k)*.03),rot=(75,0,0)); lathe([(.032,0),(.02,.045),(.002,.09)],ho,(s*.42+k*.065,-.57,.84),rot=(80,0,0))
    prism([(-.09,-.1),(.09,-.1),(0,.16)],.05,ho,(.97,.42,.72),rot=(0,20,0)); x,y,z=HC
    h=merge([ball(HC,(.46,.42,.42),sc_),ball((0,y-.36,z-.16),(.28,.27,.17),sc_)]+[ball((s*.13,y-.55,z-.07),(.09,.08,.06),sc_) for s in(-1,1)]+[ball((s*.2,y-.27,z+.18),(.14,.14,.09),sc_) for s in(-1,1)],.02,sc_,6)
    for s in(-1,1):
        ball((s*.12,surf(h,s*.12,z-.075)-.002,z-.075),(.03,.014,.022),m['black']); tube([(s*.25,y+.08,z+.34),(s*.36,y+.2,z+.55),(s*.34,y+.36,z+.78)],[.09,.065,.01],ho,rf=lambda t:1+.06*math.sin(t*45),seg=60)
        prism([(0,-.1),(0,.12),(.26,.2),(.2,.05),(.27,-.03),(.14,-.1)] if s>0 else [(0,-.1),(-.14,-.1),(-.27,-.03),(-.2,.05),(-.26,.2),(0,.12)],.04,wi,(s*.42,y+.08,z-.02),rot=(0,0,s*-25),bev=.015)
        W=[(0,0),(.25,.42),(.75,.55),(.62,.25),(.7,-.02),(.45,.03),(.36,-.18),(.16,-.08)]; prism([(s*a,c) for a,c in(W if s>0 else W[::-1])],.045,wi,(s*.24,.5,1.05),rot=(0,0,s*22),bev=.018); tube([(s*.24,.48,1.05),(s*.47,.56,1.48),(s*.93,.75,1.61)],[.05,.04,.015],sc_,seg=20)
    eyes(h,'#e08a12',x=.18,dz=.045,r=.1,lid=sc_,brow=None,lash=False); smile(h,.17,-.2,.07,.045)
    for i,(yy,zz,a) in enumerate([(-.3,.4,20),(-.08,.45,0),(.14,.42,-20),(.33,.28,-45)]): prism([(-.13,-.06),(.13,-.06),(0,.2)],.07,ho,(0,y+yy,z+zz),rot=(a*-1,0,90),bev=.025)
    for yy,zz,a in((.44,1.32,-60),(.53,1.08,-75),(.57,.82,-88)): prism([(-.12,-.06),(.12,-.06),(0,.19)],.07,ho,(0,yy,zz),rot=(-a,0,90),bev=.025)
# ---------- geheime en gekochte helden ----------
def viking(g):
    m=M(); sled('#6b4a2f','#452c1a'); rope(); le=mat('leath','#7a4a2a',.5,bump=('noise',28,.4),col2='#643a1e',mix=('noise',8)); ir=mat('iron','#8f9aa8',.38,1,bump=('noise',16,.25)); fu=mat('cloak','#5f4430' if g=='boy' else '#d9d2c6',.8,sheen=.3); fu2=mat('cloak2','#a08463' if g=='boy' else '#f3eee4',.8,sheen=.3); cz=1.3 if g=='boy' else 1.17
    legs(mat('pt','#4d3d31',.8,bump=('wave',40,.4)),mat('bt','#5a3a22',.6,bump=('noise',30,.3)),trim=fu2); torso(le); arms(mat('wool','#c9b489',.9,sheen=.5,bump=('wave',44,.5)),mat('gl','#5a3a22',.6),0,cuff=ir); belt(mat('belt','#2c1c12',.45),m['gold'])
    for s in(-1,1): tube([(s*.3,-.2,1.22),(s*.1,-.27,.98),(s*-.05,-.285,.78)],.035,mat('belt','#2c1c12',.45),flat=(1,.35),seg=30)
    a=np.linspace(0,2*np.pi,30); o=tube([((.38 if g=='boy' else .41)*math.sin(q),.12-(.31 if g=='boy' else .34)*math.cos(q),cz-.03*math.cos(q)) for q in a],.13 if g=='boy' else .11,fu,seg=90); fur(o,14000,.15,.005,fu,comb=(0,0,-.6)); fur(o,5000,.17,.005,fu2,comb=(0,0,-.6)); ball((0,-.33 if g=='boy' else -.4,cz-.06),(.07,.05,.07),m['gold'])
    human(iris='#3f7fa8'); childhair(g,tie=m['gold']); x,y,z=HC
    if g=='boy':
        hm=m['hair']; h=NR; n=5200; K=9; az=h.uniform(-1.15,1.15,n); L=(.36*np.cos(az*.95)+.1)*h.uniform(.8,1.1,n); e0=-.52-.1*np.cos(az*2)+h.uniform(-.16,.05,n)-.16*(np.abs(az)<.33); C=np.empty((n,K,3))
        for i in range(n):
            p=np.array(headpt(az[i],e0[i],.99))
            for j in range(K): t=j/(K-1); C[i,j]=p+np.array([-.25*p[0]*t*t+.02*math.sin(t*7+az[i]*8),-.12*math.sin(t*1.6),-L[i]*t])
        strands(C,.0055,hm)
        for s in(-1,1): tube([(s*.02,-.505,z-.17),(s*.12,-.49,z-.185),(s*.22,-.44,z-.22),(s*.27,-.4,z-.3)],[.03,.04,.03,.006],hm,seg=24,flat=(1,.8))
    lathe(smooth_prof([(.49,.04),(.5,.18),(.44,.4),(.28,.56),(.1,.62),(.01,.63)],60),ir,(x,y+.04,z+.12),rot=(-11,0,0)); lathe(smooth_prof([(.49,.0),(.525,.01),(.53,.1),(.515,.15),(.48,.16)],20),m['gold'],(x,y+.04,z+.11),rot=(-11,0,0)); tube([(x,y-.45,z+.3),(x,y-.33,z+.56),(x,y+.12,z+.76),(x,y+.5,z+.45)],.045,m['gold'],flat=(1,.5),seg=50)
    for q in np.linspace(0,2*np.pi,14,endpoint=False): p=np.array([.532*math.sin(q),-.532*math.cos(q),.055])@rotm((-11,0,0)).T; ball((x+p[0],y+.04+p[1],z+.11+p[2]),.022,ir)
    for s in(-1,1): tube([(s*.42,y+.06,z+.36),(s*.68,y+.04,z+.42),(s*.8,y,z+.66),(s*.72,y-.03,z+.9)],[.105,.095,.06,.01],mat('ivory','#f3ead2',.35,coat=.4,col2='#d8c49a',mix=('wave',3)),seg=80); lathe([(.12,-.03),(.13,0),(.115,.04)],m['gold'],(s*.45,y+.06,z+.37),rot=(0,s*76,0))
def ninja(g):
    m=M(); sled('#3b4455','#252b38'); rope(); c=mat('clo','#262c3d',.8,sheen=.5,bump=('noise',60,.35)); rd=mat('red','#d92c3a',.75,sheen=.6,bump=('noise',60,.3)); 
    legs(c,mat('bt','#171a24',.6),puff=.03); torso(c); arms(c,mat('gl','#171a24',.6),0,cuff=rd); belt(rd,None,.72); wr=mat('wrap','#3a4258',.8,sheen=.4)
    tube([(-.27,-.13,1.36),(-.08,-.25,1.1),(.12,-.29,.8)],.055,wr,flat=(1,.3),seg=30); tube([(.27,-.13,1.36),(.08,-.255,1.1),(-.12,-.295,.8)],.06,wr,flat=(1,.3),seg=30)
    for s,(px,pz) in((1,(.3,1.75)),(-1,(-.3,1.75))):
        d=np.array([s*.55,0,1.]); d/=np.linalg.norm(d); a=np.array([-s*.2,.52,.85]); e=a+d*1.05; tube([a,e],.05,mat('saya','#11131a',.25,coat=.7),seg=8); g0=e+d*.03; lathe([(.02,-.02),(.11,-.015),(.11,.015),(.02,.02)],m['gold'],g0,rot=(0,s*29,0)); tube([g0,g0+d*.36],.042,rd,rf=lambda t:1+.1*math.sin(t*60),seg=40)
    h=head(m['skin'],None,False); eyes(h,'#4a3220',lid=m['skin'],brow=m['black'] if False else mat('nbrow','#2a1c14',.7),angry=1,browdz=.16); x,y,z=HC
    shell((x,y,z-.02),(.5,.5,.51),(.4,-.1,.18),c,c,.028); ball((0,y-.4,z-.3),(.25,.12,.17),c)
    a=np.linspace(0,2*np.pi,40); tube([(.5*math.sin(q),y-.5*math.cos(q),z+.27-.0*math.cos(q)) for q in a],.075,rd,flat=(.35,1),seg=120) if False else lathe([(.455,.19),(.48,.2),(.462,.33),(.43,.34)],rd,(x,y,z),n=128)
    box((0,y-.475,z+.265),(.3,.03,.12),m['steel'],rot=(-8,0,0),bev=.02); ball((0,y+.5,z+.26),(.08,.06,.07),rd)
    for s,l in((-1,.75),(1,.6)): tube([(s*.03,y+.5,z+.25),(s*.16,y+.72,z+.15),(s*.27,y+.9,z-.05),(s*(.3+.1*l),y+1.0,z-.1-l*.3)],[.03,.07,.08,.06],rd,flat=(1,.18),seg=50)
def starpatch(c,r,m,rot): prism(star(5,.42),.03,m,c,rot,bev=.008,sc=r)
def wizard(g):
    m=M(); sled('#b8863a','#845a1d'); rope(); v=mat('vel','#5a35b0',.75,sheen=.9,bump=('noise',60,.2)); dk=mat('vel2','#3c2380',.75,sheen=.8)
    legs(dk,mat('bt','#4a2d1a',.5),puff=.03); torso(v,0,[(.02,.38),(.42,.4),(.5,.5),(.47,.75),(.42,.98),(.38,1.14),(.3,1.3),(.17,1.4),(.05,1.44)]); belt(mat('belt','#6b4323',.5),m['gold'],r=.475)
    arms(v,mat('gl','#ffcdaa',.48,sss=.35,kind='skin'),0,r=(.17,.165,.14),cuff=m['gold']); a=np.linspace(0,2*np.pi,30)
    tube([(.33*math.sin(q),.1-.29*math.cos(q),1.36) for q in a],.12,mat('wc','#7a55d8',.75,sheen=.8),flat=(1,.8),seg=90); ball((0,-.31,1.3),(.075,.045,.075),mat('gem','#37d3e6',.1,coat=1,emit=.35)); lathe([(.09,-.01),(.105,.01),(.09,.03)],m['gold'],(0,-.32,1.3),rot=(90,0,0))
    human(iris='#4a5fc4'); childhair(g,tie=m['gold']); x,y,z=HC
    def bend(p): t=np.clip((p[:,2]-.3)/.72,0,1)[:,None]; return p+np.hstack([.26*t**2,.12*t,-.1*t**2.5])
    rf=lambda a,i,t:1+.02*math.sin(a*3+t*12)*t; H=lathe(smooth_prof([(.4,.03),(.46,.1),(.4,.3),(.28,.54),(.15,.78),(.05,.98),(.01,1.01)],80),v,(x,y+.04,z+.14),rot=(-11,0,0),post=bend,rf=rf,n=128)
    def br(p): r=np.hypot(p[:,0],p[:,1]); a=np.arctan2(p[:,1],p[:,0]); q=p.copy(); q[:,2]+=np.clip(r-.45,0,1)*(.28*np.cos(2*a)*1+.05*np.sin(3*a)); return q
    lathe(smooth_prof([(.4,.0),(.62,-.01),(.8,-.0),(.815,.02),(.8,.04),(.6,.045),(.4,.07)],40),v,(x,y+.04,z+.2),rot=(-11,0,0),post=br,n=160)
    lathe([(.44,.0),(.475,.01),(.465,.1),(.42,.11)],m['gold'],(x,y+.04,z+.24),rot=(-11,0,0),n=128)
    for s,zz,r in((-.17,.5,.085),(.12,.64,.07),(.06,.88,.055)):
        for f in(-1,1):
            dg=bpy.context.evaluated_depsgraph_get(); ok,p,n_,_=H.evaluated_get(dg).ray_cast(Vector((s,f*3,z+zz)),Vector((0,-f,0)))
            if ok: starpatch((p.x,p.y+f*.004,p.z),r,m['gold'],(-28,0,0) if f<0 else (28,0,0))
    tube([(.62,-.5,.3),(.62,-.52,1.2),(.62,-.5,2.0),(.7,-.5,2.15)],[.035,.035,.04,.02],mat('staff','#7a5230',.6,bump=('noise',20,.6)),seg=40); 
    tube([(.62,-.5,1.98),(.52,-.5,2.1),(.55,-.5,2.24)],[.035,.03,.012],mat('staff','#7a5230'),seg=20); ball((.63,-.5,2.2),(.09,.09,.11),mat('orb','#58e6ff',.08,coat=1,emit=.8))
def robot(g):
    m=M(); sled('#4a5a6e','#333f4e'); st=mat('rb','#b9c6d4',.32,.85,bump=('noise',70,.05)); dk=mat('rd','#3a4552',.45,.6); o=mat('or','#ff7a1a',.35,coat=.6); cy=mat('cy','#5fe9ff',.3,emit=2.2); sc=mat('scr','#0c1822',.12,coat=1)
    for s in(-1,1):
        tube([(s*.2,.05,.52),(s*.26,-.42,.74),(s*.25,-.8,.6)],.105,dk,rf=lambda t:1+.13*math.sin(t*95),seg=150); ball((s*.26,-.45,.76),.14,o); box((s*.25,-.98,.52),(.3,.34,.32),st,rot=(14,0,0),bev=.07); box((s*.25,-1.18,.5),(.31,.09,.34),o,rot=(14,0,0),bev=.035)
        tube([(s*.4,.08,1.18),(s*.62,0,1.02),(s*.62,-.2,.9)],.085,dk,rf=lambda t:1+.13*math.sin(t*80),seg=120); ball((s*.43,.08,1.2),.16,o); tube([(s*.6,-.16,.9),(s*.47,-.42,.87)],[.12,.15],st,seg=12)
        for k in(-1,1): tube([(s*.46,-.45,.87),(s*.46+k*.12,-.58,.87),(s*.46+k*.05,-.7,.87)],[.05,.05,.035],dk,seg=16)
    box((0,.12,.92),(.86,.66,.8),st,bev=.13); box((0,-.21,.98),(.52,.05,.4),dk,bev=.05); ball((0,-.24,1.03),(.09,.05,.09),cy); lathe([(.1,-.02),(.125,0),(.1,.03)],o,(0,-.24,1.03),rot=(90,0,0))
    for x,c in((-.14,'#ff4d4d'),(0,'#ffd23f'),(.14,'#3fd07a')): ball((x,-.24,.85),(.03,.02,.03),mat('l'+c,c,.3,emit=1.2))
    for x in(-.36,.36):
        for zz in(.62,1.22): ball((x,-.21,zz),(.03,.02,.03),dk)
    box((0,.5,.98),(.5,.12,.5),dk,bev=.05); 
    for zz in(.84,.95,1.06): box((0,.57,zz),(.36,.03,.045),o,bev=.012)
    tube([(0,.1,1.3),(0,.08,1.5)],.15,dk,rf=lambda t:1+.1*math.sin(t*30),seg=60); box((0,.0,1.88),(1.0,.82,.78),st,bev=.17,seg=6); box((0,-.4,1.87),(.8,.07,.53),sc,bev=.12,seg=6)
    for s in(-1,1):
        ball((s*.18,-.436,1.92),(.085,.012,.11),cy); lathe([(.17,-.05),(.18,0),(.12,.06),(.01,.065)],o,(s*.5,.02,1.88),rot=(0,s*90,0))
    tube([(-.13,-.44,1.74),(0,-.442,1.69),(.13,-.44,1.74)],.018,cy,seg=20); tube([(0,.02,2.24),(0,.02,2.5)],.025,dk,seg=8); ball((0,.02,2.55),.075,mat('l#ff4d4d','#ff4d4d',.3,emit=1.2)); lathe([(.13,0),(.1,.05),(.03,.07)],o,(0,.02,2.26))
    for x in(-.2,0,.2): box((x,.41,1.88),(.09,.03,.34),dk,bev=.02)
def pirate(g):
    m=M(); sled('#7a4a2a','#4f2d17'); rope(); c=mat('coat','#a3222c',.7,sheen=.6,bump=('noise',60,.25)); k=mat('pblack','#1c1b22',.6,sheen=.5); w=mat('ruf','#f6f1e4',.8,sheen=.4)
    legs(mat('pt','#e6dcc4',.8,bump=('noise',50,.2)),mat('bt','#231c1a',.35,coat=.4),trim=None); torso(c); arms(c,mat('gl','#ffcdaa',.48,sss=.35,kind='skin'),0,cuff=m['gold']); belt(mat('belt','#231c1a',.4,coat=.3),m['gold'])
    lathe(smooth_prof([(.02,.45),(.2,.5),(.22,.8),(.2,1.1),(.1,1.35)],40),w,(0,-.13,0),sc=(1,.72,1))
    for s in(-1,1): tube([(s*.2,-.17,1.36),(s*.22,-.25,1.1),(s*.24,-.27,.84),(s*.26,-.25,.55)],.032,m['gold'],flat=(1,.6),seg=40); [ball((s*.31,-.215+abs(zz-.95)*.05,zz),(.034,.025,.034),m['gold']) for zz in(1.12,.95,.6)]
    for i in range(3): ball((0,-.27-.012*i,1.3-i*.09),(.13-.015*i,.07,.065),w)
    h=human(only=1,iris='#3f7a5a'); childhair(g,tie=k); x,y,z=HC; q=surf(h,-.168,z-.03); ball((-.168,q+.03,z-.03),(.125,.075,.125),k)
    for s,a in((-1,[(-.168,q-.02,z+.03),(-.36,y-.3,z+.13),(-.47,y,z+.2)]),(1,[(-.168,q-.02,z+.04),(.0,surf(h,0,z+.14)-.01,z+.14),(.2,surf(h,.2,z+.24)-.01,z+.24)])): tube(a,.017,k,seg=30)
    lathe(smooth_prof([(.4,.03),(.47,.1),(.46,.28),(.34,.44),(.12,.5),(.01,.51)],50),k,(x,y+.04,z+.14),rot=(-9,0,0))
    def fold(p):
        r=np.hypot(p[:,0],p[:,1]); a=np.arctan2(p[:,0],-p[:,1]); t=np.clip((r-.44)/.4,0,1); up=(.5+.5*np.cos(3*a))**.7; o=p.copy(); k_=1-t*up*.42; o[:,0]*=k_; o[:,1]*=k_; o[:,2]+=t*up*.5-.02*t; return o
    def hatp(prof,mm): return lathe(prof,mm,(x,y+.04,z+.22),rot=(-9,0,0),post=fold,n=200)
    hatp(smooth_prof([(.4,-.01),(.6,-.012),(.84,-.01),(.85,.01),(.84,.03),(.6,.035),(.4,.05)],50),k); a=np.linspace(0,2*np.pi,160); P=fold(np.stack([.85*np.sin(a),-.85*np.cos(a),np.full(160,.01)],1)); tube(place(P,(x,y+.04,z+.22),(-9,0,0)),.028,m['gold'],n=12,seg=300)
    sk=mat('skull','#fbf6e6',.5); c0=np.array((0,y-.565,z+.5)); ball(c0,(.09,.035,.08),sk); ball(c0+[0,-.005,-.075],(.055,.03,.04),sk)
    for s in(-1,1): ball(c0+[s*.035,-.03,.0],(.022,.012,.026),k); tube([c0+[-s*.14,.01,-.13],c0+[s*.14,.01,.02]],.017,sk,seg=8)
def knight(g):
    m=M(); sled('#5d7a99','#3f5872'); rope(); st=mat('kst','#c4d6e8',.2,1,bump=('noise',30,.04)); bl=mat('kbl','#3f8fd6',.3,.6,coat=.5); dk=mat('kdk','#1b2430',.5,.5); gl=mat('kgl','#7fe6ff',.3,emit=2); ice=mat('ice','#a8e2ff',.08,coat=1,emit=.12)
    legs(st,None,puff=.06); 
    for s in(-1,1): ball((s*.24,-.44,.82),(.15,.16,.15),bl); ball((s*.24,-1.08,.52),(.17,.2,.19),st); ball((s*.24,-1.16,.6),(.13,.15,.13),bl)
    torso(st,0,[(.02,.4),(.4,.42),(.45,.55),(.4,.72),(.45,.95),(.43,1.12),(.32,1.28),(.17,1.4),(.05,1.44)]); belt(bl,m['gold'],.7,.42); arms(st,None,.12)
    for s in(-1,1):
        for i,(r,zz) in enumerate(((.24,1.25),(.22,1.15),(.2,1.05))): ball((s*(.44+i*.03),.06,zz),(r,r,r*.62),bl if i==0 else st,rot=(0,s*28,0))
        for a,b,L in((.0,.0,.34),(.1,.1,.24),(-.09,-.08,.22)): lathe([(.055,0),(.05,L*.55),(.003,L)],ice,(s*(.46+a*.6),.06+b,1.36),rot=(b*120,s*(18+a*150),0),n=6)
        ball((s*.42,-.52,.86),(.15,.16,.14),st); ball((s*.43,-.42,.87),(.165,.1,.16),bl)
    x,y,z=HC; prism(star(6,.45),.05,ice,(0,-.31,1.08),bev=.012,sc=.13)
    lathe(smooth_prof([(.3,-.42),(.44,-.36),(.49,-.1),(.49,.15),(.42,.36),(.24,.5),(.02,.55)],80),st,(x,y,z)); a=np.linspace(-1.05,1.05,30)
    def front(q,r,zz): return (r*math.sin(q),y-r*math.cos(q),z+zz)
    tube([front(q,.468,.04) for q in a],.075,dk,flat=(.5,1),seg=60)
    for s in(-1,1): ball(front(s*.36,.497,.04),(.075,.02,.034),gl,rot=(0,0,s*20))
    tube([front(q,.5,.14+.03*math.cos(q)) for q in a],.036,bl,seg=60); tube([front(q,.5,-.06-.02*math.cos(q)) for q in a],.03,bl,seg=60); tube([(0,y-.5,z-.05),(0,y-.47,z-.24),(0,y-.4,z-.38)],.035,bl,seg=20); tube([(0,y-.5,z+.16),(0,y-.36,z+.4),(0,y,z+.56),(0,y+.36,z+.42),(0,y+.49,z+.1)],.045,m['gold'],flat=(1,.7),seg=50)
    for s in(-1,1):
        for i in range(3):
            for j in range(2): ball(front(s*(.25+.17*i),.487,-.15-.09*j),(.02,.012,.02),dk)
    pl=mat('plume','#3aa0f0',.5,sheen=.6); n=6000; u=NR.uniform(0,1,n); b=np.stack([NR.normal(0,.025,n),y-.18+u*.6,z+.56-(u-.25)**2*.55],1); d=np.stack([NR.normal(0,.1,n),.25+.55*u,.85-.5*u],1)+NR.normal(0,.07,(n,3)); K=9; t=np.linspace(0,1,K)[None,:,None]; L=NR.uniform(.32,.46,n)[:,None,None]; strands(b[:,None]+d[:,None]*L*t+np.array([0,.35,-.32])*L*t**2,.006,pl)
def cape(m,fold=.05):
    n=60;k=60;V=[];F=[]
    P=[(.3,1.38),(.5,1.2),(.62,.85),(.85,.52),(1.2,.42),(1.5,.5)]; Y=np.interp(np.linspace(0,1,k),np.linspace(0,1,6),[p[0] for p in P]); Z=np.interp(np.linspace(0,1,k),np.linspace(0,1,6),[p[1] for p in P]); ker=np.ones(9)/9; Y=np.convolve(np.pad(Y,4,'edge'),ker,'valid'); Z=np.convolve(np.pad(Z,4,'edge'),ker,'valid')
    for i in range(k):
        t=i/(k-1); w=.34+.36*t**.8
        for j in range(n): u=j/(n-1)*2-1; V.append((u*w+.05*math.sin(t*4),Y[i]-.18*u*u*(1-t)+fold*t*math.sin(u*9+t*3),Z[i]+fold*t*math.cos(u*9+t*3)))
    for i in range(k-1):
        for j in range(n-1): a=i*n+j; F.append((a,a+1,a+n+1,a+n))
    o=mesh('cape',V,F,m); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.02
def hero(g):
    m=M(); sled('#8c6bd9','#6446ae'); rope(); t=mat('suit','#149b8d',.38,coat=.35,bump=('noise',90,.12)); w=mat('hw','#f7f8fa',.4,coat=.4); o=mat('cap','#ff7a2a',.6,sheen=.7,bump=('noise',60,.12))
    legs(t,w,puff=0); torso(t,0,[(.02,.4),(.34,.42),(.4,.55),(.38,.75),(.42,1.0),(.4,1.14),(.31,1.28),(.17,1.4),(.05,1.44)]); arms(t,w,0,cuff=w); belt(w,m['gold'],.68,.405); cape(o); a=np.linspace(0,2*np.pi,30); tube([(.3*math.sin(q),.09-.28*math.cos(q),1.39) for q in a],.075,o,seg=80)
    ball((0,-.225,1.06),(.18,.055,.17),w); s6=mat('flk','#2aa3e8',.3,coat=.5)
    for i in range(3):
        q=i*math.pi/3; dx,dz=math.cos(q)*.115,math.sin(q)*.115; tube([(-dx,-.288,1.06-dz),(dx,-.288,1.06+dz)],.014,s6,n=10,seg=8)
        for s in(-1,1):
            for e in(-.6,.6): tube([(s*dx*.6,-.29,1.06+s*dz*.6),(s*dx*.6+s*math.cos(q+e)*.045,-.29,1.06+s*dz*.6+s*math.sin(q+e)*.045)],.01,s6,n=8,seg=5)
    human(iris='#2f7f9a'); x,y,z=HC; cap(); locks()
    hairlocks(2600,-1.3,1.3,1.0,.55,sweep=.45,k=1.05); hairlocks(6500,0,6.283,1.35,1.05,k=1.06) if g=='boy' else hairlocks(6500,0,6.283,1.35,1.2,k=1.05)
    if g=='boy': 
        n=1500; az=NR.uniform(0,6.283,n); e=NR.uniform(.7,1.5,n); B=np.array([headpt(a_,b_,1.04) for a_,b_ in zip(az,e)]); d=np.stack([NR.normal(.15,.35,n),NR.normal(-.25,.3,n),np.full(n,1.)],1); T=np.linspace(0,1,7)[None,:,None]; strands(B[:,None]+d[:,None]*.13*T+np.array([0,-.06,-.05])*T**2,.006,m['hair'])
    else:
        for s in(-1,1):
            tube([(s*.44,y+.12,z+.2),(s*.52,y+.14,z+.22)],.07,o,seg=8); n=1700; th=NR.uniform(0,6.283,n); r=.055*np.sqrt(NR.random(n)); B=np.stack([np.full(n,s*.5),y+.14+r*np.cos(th),z+.22+r*np.sin(th)],1); K=12; T=np.linspace(0,1,K)[None,:,None]; D=np.stack([np.full(n,s*.3)+r*np.sin(th)*s,r*np.cos(th)*2+.04,np.full(n,.08)],1); strands(B[:,None]+D[:,None]*T*1.1+np.array([s*-.1,.02,-.72])*T**2,.006,m['hair'])
    a=np.linspace(-1.25,1.25,30); R_=.525; tube([(R_*math.sin(q),y-R_*math.cos(q),z+.3+.02*math.cos(q)) for q in a],.05,w,flat=(.6,1),seg=60)
    for s in(-1,1): q=s*.33; p=(R_*math.sin(q),y-R_*math.cos(q)-.01,z+.31); ball(p,(.165,.075,.115),w,rot=(0,0,math.degrees(q))); ball((p[0]*1.05,p[1]-.045,p[2]),(.135,.055,.088),mat('gog','#ff9a3c',.06,.35,coat=1),rot=(0,0,math.degrees(q)))
ALL=dict(beanie=classic,santa=santa,elf=elf,penguin=penguin,snowman=snowman,astro=astro,bear=bear,unicorn=unicorn,viking=viking,ninja=ninja,wizard=wizard,robot=robot,dragon=dragon,pirate=pirate,fox=fox,knight=knight,hero=hero,yeti=yeti)
GEN=['beanie','santa','elf','viking','wizard','pirate','hero']
