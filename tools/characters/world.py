import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from chars import M,fluff
import time
def snowm(): return mat('snowm','#f3f8ff',.62,sss=.3,bump=('noise',24,.35))
def noisy(amp,f,seed):
    r=np.random.default_rng(seed); K=r.normal(0,1,(14,3)); K/=np.linalg.norm(K,axis=1)[:,None]; K*=r.uniform(.6,1.6,(14,1))*f; ph=r.uniform(0,6.28,14)
    def g(v): c=v.mean(0); d=v-c; n=np.sin(v@K.T+ph).sum(1)/14**.5; return c+d*(1+amp*n)[:,None]
    return g
def fir(seed,H=2.5,R0=.84,snow=1.,wh=8):
    r=np.random.default_rng(seed); nd=mat('needle','#2f7a4c',.55,sheen=.15); nd2=mat('needle2','#1f5c3c',.6); bark=mat('bark','#4e3523',.85,bump=('noise',22,.8)); tube([(0,0,-.05),(0,0,H*.9)],[.1,.02],bark,seg=12)
    S=[];St=[];St2=[]; 
    for k in range(wh):
        u=k/(wh-1); z=.3+(H-.55)*u; R=R0*(1-u*.9)**.85; n=int(round(12-7*u)); a0=r.uniform(0,6.28)
        for i in range(n):
            a=a0+i*6.283/n+r.normal(0,.09); L=R*r.uniform(.88,1.1); dr=.2*(1-u*.6); d=np.array([math.cos(a),math.sin(a),0]); sd=np.array([-d[1],d[0],0])
            f=lambda t:d*L*t+np.array([0,0,z+.14*(1-u)+(-dr*2.1*t+dr*1.25*t*t)*1.0])
            tube([f(0.02),f(.5),f(1)],[.022,.014,.005],bark,n=6,seg=8)
            m=int(230*(.35+.65*(1-u))); t=r.uniform(.12,1.03,m)**.8; P=np.stack([f(x) for x in t]); s=r.choice([-1,1],m); 
            D=sd*(s*r.uniform(.55,1.1,m))[:,None]+d*r.uniform(.35,.8,m)[:,None]+np.array([0,0,1])*r.normal(-.05,.3,m)[:,None]; D/=np.linalg.norm(D,axis=1)[:,None]
            ln=(.2*(1.12-t*.6)*(1-.35*u))*r.uniform(.8,1.2,m); T=np.linspace(0,1,4)[None,:,None]; C=P[:,None]+D[:,None]*ln[:,None,None]*T+np.array([0,0,-.04])*T**2; (St if i%2 else St2).append(C)
            if r.random()<.93*snow:
                for t0 in np.linspace(.3,.93,4): p=f(t0)+[0,0,.035]; w=.115*(1-.3*u)*(1.25-.6*t0)*snow; S.append(ball(p+r.normal(0,.012,3),(w*1.25,w*1.25,w*.52),snowm(),n=16))
    S.append(ball((0,0,H-.12),(.1,.1,.17),snowm(),n=16)); strands(np.concatenate(St),.0125,nd); strands(np.concatenate(St2),.0125,nd2); merge(S,.022,snowm(),5)
def snowball(seed):
    ball((0,0,.62),(.72,.7,.66),mat('ballm','#dfecf9',.6,sss=.25,bump=('noise',16,.7)),disp=lambda v:noisy(.02,14,seed+3)(noisy(.035,5,seed)(v)),n=110)
    r=np.random.default_rng(seed)
    for i in range(16): a=r.uniform(0,6.28); q=r.uniform(.72,.98); s=r.uniform(.04,.11); ball((q*math.cos(a),q*math.sin(a),s*.5),(s*1.2,s,s*.8),snowm(),disp=noisy(.08,9,i),n=20)
def boulder(seed):
    st=mat('stone','#78828f',.8,bump=('noise',9,.9),col2='#5b6470',mix=('noise',4)); o=ball((0,0,.42),(.95,.8,.7),st,disp=lambda v:noisy(.02,13,seed+1)(noisy(.09,3.2,seed)(v)),n=120); ball((.75,-.2,.18),(.42,.36,.34),st,disp=noisy(.09,5,seed+2),n=60)
    bpy.context.view_layer.update(); P,Q=sample(o,2600); k=(Q[:,2]>.62)&(P[:,2]>.4); S=[ball(p,(.13,.13,.05),snowm(),n=10) for p in P[k][:520]]; merge(S,.03,snowm(),8)
def lantern():
    w=mat('post','#5d4029',.75,bump=('noise',20,.7)); k=mat('irn','#23262d',.4,.8); tube([(0,0,-.05),(0,0,1.7)],.07,w,seg=10); tube([(0,0,1.62),(.3,0,1.72),(.42,0,1.66)],.035,w,seg=14); tube([(.42,0,1.66),(.42,0,1.5)],.012,k,seg=4)
    ball((.42,0,1.28),(.13,.13,.17),mat('glow','#ffb84a',.3,emit=3.5)); lathe([(.02,.12),(.2,.0),(.21,-.02),(.02,-.02)],k,(.42,0,1.47)); lathe([(.02,.02),(.17,.02),(.17,-.03),(.02,-.03)],k,(.42,0,1.1))
    for i in range(4): a=i*math.pi/2+.4; tube([(.42+.15*math.cos(a),.15*math.sin(a),1.1),(.42+.15*math.cos(a),.15*math.sin(a),1.46)],.013,k,seg=4)
    ball((0,0,1.72),(.11,.11,.07),snowm()); ball((.42,0,1.56),(.17,.17,.06),snowm()); ball((0,0,.02),(.3,.28,.12),snowm(),disp=noisy(.06,6,2))
def giftbox(c1,c2):
    p=mat('pap'+c1,c1,.32,coat=.6,bump=('noise',30,.05)); rb=mat('rib'+c2,c2,.28,.35,coat=.6); box((0,0,.42),(1.0,1.0,.8),p,bev=.04); box((0,0,.88),(1.1,1.1,.2),p,bev=.035)
    for a in(0,90): box((0,0,.42),(.2,1.02,.82) if a==0 else (1.02,.2,.82),rb,bev=.01); box((0,0,.885),(.21,1.125,.215) if a==0 else (1.125,.21,.215),rb,bev=.01)
    for s in(-1,1): tube([(0,0,1.0),(s*.2,-.02,1.27),(s*.47,0,1.3),(s*.44,.02,1.1),(s*.05,0,1.0)],[.05,.1,.12,.1,.04],rb,flat=(1,.22),seg=50); tube([(0,0,1.02),(s*.2,.22,1.05),(s*.3,.44,1.0)],[.05,.075,.085],rb,flat=(1,.2),seg=20)
    ball((0,0,1.05),(.1,.1,.09),rb); r=np.random.default_rng(3); S=[ball((x,y,.985),(.13,.12,.04),snowm(),n=14) for x,y in((-.4,-.35),(-.3,-.42),(.42,-.38),(.38,.3))]; merge(S,.02,snowm(),4)
def ice(seed):
    r=np.random.default_rng(seed); im=mat('icem','#7cc9ee',.3,col2='#b9e8fb',mix=('noise',1.6),bump=('noise',3,.05)); n=160; a=np.linspace(0,2*np.pi,n,endpoint=False); ph=r.uniform(0,6.28,4); q=1+.045*np.sin(3*a+ph[0])+.03*np.sin(5*a+ph[1])+.02*np.sin(8*a+ph[2])
    X=2.3*q*np.cos(a); Y=3.3/ZS*q*np.sin(a); V=[(0,0,.0)]+[(x,y,.0) for x,y in zip(X,Y)]; mesh('ice',V,[(0,i+1,(i+1)%n+1) for i in range(n)],im)
    S=[]; 
    for i in range(0,n): S.append(ball((X[i]*1.03,Y[i]*1.03,-.03),(.23+.07*math.sin(i*.9),.23,.1+.045*math.sin(i*.37+ph[3])),snowm(),n=12))
    merge(S,.04,snowm(),7); ck=mat('crack','#f4fcff',.3,emit=.25)
    for c in range(7):
        p=np.array([r.uniform(-1.4,1.4),r.uniform(-2.4,2.4),.006]); th=r.uniform(0,6.28); P=[p.copy()]
        for j in range(5): th+=r.normal(0,.5); p=p+np.array([math.cos(th),math.sin(th),0])*r.uniform(.18,.4); P.append(p.copy())
        P=[x for x in P if (x[0]/2.05)**2+(x[1]/(2.95/ZS))**2<1]
        if len(P)>2: tube(P,[.004]+[.016]*(len(P)-2)+[.003],ck,n=5,seg=30,flat=(1,.2))
def hare(pose):
    f=mat('hf','#b98452',.7,sheen=.3); f2=mat('hf2','#fff4e4',.8,sheen=.3); w=mat('hw','#ffffff',.9,sheen=.2); d=mat('hd','#8a5b38',.7); sk=mat('hs','#f0b4a4',.6,sss=.2); m=M(); L=pose
    B=(0,0,.78); S=[ball((-.28,0,.72+.08*L),(.52,.4,.45),f,rot=(0,-8*L,0)),ball((.25,0,.74+.14*L),(.42,.34,.38),f),ball((.6,0,1.08+.12*L),(.2,.2,.26),f),ball((-.42,.2,.52+.1*L),(.34,.17,.33),f),ball((-.42,-.2,.52+.1*L),(.34,.17,.33),f)]
    for s in(-1,1): S+= [tube([(.42,s*.17,.62+.1*L),(.52+.32*L,s*.17,.32+.22*L),(.62+.6*L,s*.17,.1+.3*L)],[.13,.095,.085],f,seg=20),tube([(-.45,s*.24,.36+.12*L),(-.3-.62*L,s*.25,.12+.24*L),(.02-1.25*L,s*.25,.09+.2*L)],[.14,.11,.1],f,seg=20)]
    b=merge(S,.03,f,8); bl=lambda P:(P[:,2]<.52+.12*L)&(np.abs(P[:,0])<.5); fur(b,15000,.075,.005,f,comb=(-.9,0,-.2),keep=lambda P:~bl(P)); fur(b,15000,.075,.005,f2,comb=(-.9,0,-.2),keep=bl)
    h=np.array((.78,0,1.36+.12*L)); H=merge([ball(h,(.33,.29,.29),f),ball(h+[.2,0,-.09],(.19,.17,.15),f),ball(h+[.08,-.16,-.1],(.16,.12,.13),f),ball(h+[.08,.16,-.1],(.16,.12,.13),f)],.02,f,6); ey=lambda P:(((P[:,0]-h[0]-.13)/.1)**2+((P[:,2]-h[2]-.05)/.1)**2<1); mu=lambda P:P[:,0]>h[0]+.22
    fur(H,11000,.045,.004,f,comb=(-.9,0,-.1),keep=lambda P:~ey(P)&~mu(P)); fur(H,11000,.04,.004,f2,comb=(-.7,0,-.1),keep=mu)
    for s in(-1,1):
        ball(h+[.13,s*.215,.05],(.075,.055,.085),m['black']); ball(h+[.15,s*.265,.085],(.02,.012,.022),m['glint']); e=lambda a,b_,c:tuple(h+[a,s*b_,c]); bk=.25+.45*L
        o=tube([e(-.05,.1,.2),e(-.1-bk*.3,.15,.48),e(-.12-bk*.8,.17,.8-.12*L)],[.08,.12,.035],f,flat=(1,.45),seg=30); fur(o,3000,.035,.004,f,comb=(-.3,0,.8)); tube([e(-.03,.125,.24),e(-.07-bk*.3,.19,.48),e(-.1-bk*.78,.195,.72-.1*L)],[.04,.075,.015],sk,flat=(1,.25),seg=24)
    ball(h+[.4,0,-.05],(.045,.05,.035),sk); fluff((-.8,0,.92+.1*L),.13,w,2600,.08)
def puff(seed):
    r=np.random.default_rng(seed); S=[ball((0,0,0),(.78,.7,.7),snowm())]
    for i in range(26):
        v=r.normal(0,1,3); v/=np.linalg.norm(v); s=r.uniform(.2,.42); S.append(ball(v*np.array([.75,.65,.65]),s,snowm(),n=26))
    for i in range(16): v=r.normal(0,1,3); v/=np.linalg.norm(v); S.append(ball(v*np.array([1.0,.86,.86])*r.uniform(.9,1.06),r.uniform(.07,.17),snowm(),n=14))
    o=merge(S,.03,mat('av','#f4f9ff',.7,sss=.45,bump=('noise',7,1.0)),9)
EL=48; ZS=math.sin(math.radians(EL))
def shoot(path,w,h,ppm,cx=0,cz=0,el=EL,samples=64,shadow=True,az=0):
    """orthografisch; (cx,cz) = wereldpunt op de grond dat in het midden komt, in beeldmeters omhoog"""
    sc=bpy.context.scene; o=setup('back',w,h,samples); c=o.data; c.type='ORTHO'; c.ortho_scale=max(w,h)/ppm
    e=math.radians(el); up=np.array([0,-math.sin(e),math.cos(e)]); fw=np.array([0,-math.cos(e),-math.sin(e)]); tgt=np.array([-cx,0,0])+up*cz; o.location=tuple(tgt-fw*14); look(o,tuple(tgt))
    render(path,False)
    if shadow:
        for x in sc.objects:
            if x.type in('MESH','CURVES'): x.visible_camera=False
        p=mesh('floor',[(-30,-30,0),(30,-30,0),(30,30,0),(-30,30,0)],[(0,1,2,3)],mat('fl','#ffffff',.9)); p.is_shadow_catcher=True; render(path.replace('.png','_s.png'),False)
JOBS={}
for i in range(4): JOBS['fir%d'%i]=(lambda i=i:fir(11+i,H=(2.35,2.6,2.2,2.5)[i],R0=(.84,.8,.88,.82)[i],snow=(1,.8,1.15,.95)[i]),dict(w=360,h=400,ppm=130,cx=0,cz=.62))
for i in range(2): JOBS['ball%d'%i]=(lambda i=i:snowball(5+i),dict(w=260,h=220,ppm=110,cz=.3))
for i in range(2): JOBS['stone%d'%i]=(lambda i=i:boulder(20+i*3),dict(w=360,h=300,ppm=120,cz=.25))
JOBS['lamp']=(lantern,dict(w=240,h=400,ppm=150,cx=.12,cz=.55))
for i,(a,b) in enumerate((('#e0262f','#ffcf3f'),('#2467d6','#f3f6fb'),('#1f9a55','#ff4d4d'))): JOBS['gift%d'%i]=(lambda a=a,b=b:giftbox(a,b),dict(w=220,h=230,ppm=112,cz=.48))
for i in range(3): JOBS['ice%d'%i]=(lambda i=i:ice(31+i),dict(w=330,h=460,ppm=62,cz=0,shadow=False))
for i in range(2): JOBS['hare%d'%i]=(lambda i=i:hare(i),dict(w=330,h=310,ppm=105,cx=0,cz=.82,el=32,shadow=False))
for i in range(4): JOBS['puff%d'%i]=(lambda i=i:puff(50+i),dict(w=260,h=250,ppm=95,cz=0,shadow=False))
if __name__=='__main__':
    out=sys.argv[1]; os.makedirs(out,exist_ok=True)
    for n in sys.argv[2:]:
        t0=time.time(); reset(); fn,kw=JOBS[n]; fn(); shoot(f'{out}/{n}.png',**kw); print('DONE',n,round(time.time()-t0,1),flush=True)
