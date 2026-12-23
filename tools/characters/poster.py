import sys,time
from world import *
import chars as C
def grab(fn):
    a=set(bpy.data.objects); fn(); return [o for o in bpy.data.objects if o not in a]
def place_(obs,loc,rot=(0,0,0),sc=1):
    e=bpy.data.objects.new('e',None); bpy.context.scene.collection.objects.link(e); bpy.context.view_layer.update()
    for o in obs: o.parent=e
    e.location=loc; e.rotation_euler=[math.radians(a) for a in rot]; e.scale=(sc,)*3; return e
def dup(obs,loc,rot,sc):
    new=[]
    for o in obs: q=o.copy(); q.parent=None; bpy.context.scene.collection.objects.link(q); new.append(q)
    return place_(new,loc,rot,sc)
def scene(kind):
    r=np.random.default_rng(8); wide=kind=='feature'
    # sneeuwveld
    n=170; xs=np.linspace(-16,16,n); ys=np.linspace(-8,16,n); V=[]; ph=r.uniform(0,6.28,8); K=r.normal(0,1,(8,2))
    for y in ys:
        for x in xs: V.append((x,y,.09*sum(math.sin(K[i,0]*x*1.1+K[i,1]*y*1.1+ph[i]) for i in range(8))/2.4+max(0,y-3)*.1-.03-.1*math.exp(-(x*x+y*y)/3)))
    mesh('snow',V,[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(n-1) for j in range(n-1)],mat('field','#f4f8ff',.6,sss=.2,bump=('noise',9,.35)))
    # lawine
    P=[grab(lambda i=i:puff(50+i)) for i in range(3)]; W_=11 if wide else 6
    for i in range(70 if wide else 44):
        lay=i%4; x=r.uniform(-W_,W_); y=(5.2 if wide else 7.5)+lay*.95+r.normal(0,.2); dup(P[i%3],(x,y,-.1+lay*(.62 if wide else .5)+r.uniform(-.2,.3)),(r.uniform(0,360),r.uniform(0,360),r.uniform(0,360)),r.uniform(.75,1.35))
    for q in P: place_(q,(0,60,0))
    T=[grab(lambda i=i:fir(11+i,H=2.5,R0=.84)) for i in range(2)]
    pos=[(-2.7,2.3,1.5),(2.8,2.0,1.6),(-4.2,3.3,1.7),(4.3,3.2,1.6)] if not wide else [(-6.6,1.9,1.6),(-4.9,3.3,1.4),(6.1,2.4,1.7),(7.9,3.2,1.7),(-8.4,3.1,1.7),(-2.6,4.2,1.1)]
    for i,(x,y,s_) in enumerate(pos): dup(T[i%2],(x,y,-.05),(0,0,i*70),s_)
    for q in T: place_(q,(0,60,0))
    def ch(t,g,loc,rot,s_=1): MATS.clear(); place_(grab(lambda:C.ALL[t](g)),loc,rot,s_)
    if not wide: ch('beanie','girl',(0,0,.05),(-7,9,-17))
    else: ch('fox','girl',(.95,.75,.05),(-5,6,-8),.95); ch('beanie','girl',(2.5,-.35,.05),(-6,-7,-12)); ch('penguin','girl',(4.05,.8,.05),(-5,-6,-24),.98)
    # opstuivende sneeuw
    m=mat('fl','#ffffff',.6,emit=.35)
    for i in range(150 if wide else 90): ball((r.uniform(-W_*.8,W_*.8),r.uniform(-3,4),r.uniform(.2,4.6)),r.uniform(.012,.035),m,n=8)
    c0=[(0,0)] if not wide else [(.95,.75),(2.5,-.35),(4.05,.8)]
    for x,y in c0:
        for i in range(46): s=r.choice([-1,1]); a=r.uniform(0,1); ball((x+s*(.45+a*.8+r.normal(0,.07)),y-1.1+r.uniform(-.4,1.6),.06+a*.55*r.uniform(.2,1)),r.uniform(.02,.075)*(1.15-a*.6),m,n=10)
def go(kind,W,H,S,out):
    reset(); scene(kind); o=setup('front',W,H,S); sc=bpy.context.scene; sc.render.film_transparent=False; sc.view_settings.exposure=-.28; w=sc.world.node_tree; bg=next(n for n in w.nodes if n.type=='BACKGROUND')
    # zachte hemel: licht aan de horizon, blauw erboven (alleen voor de camera)
    N=w.nodes.new; L=w.links.new; tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); rp=N('ShaderNodeValToRGB'); L(tc.outputs['Generated'],sp.inputs[0]); L(sp.outputs['Z'],rp.inputs[0]); e=rp.color_ramp.elements; e[0].position=0; e[0].color=lin('#a9d8ff'); e[1].position=.3; e[1].color=lin('#1f7fe0'); b2=N('ShaderNodeBackground'); L(rp.outputs[0],b2.inputs[0]); lp=N('ShaderNodeLightPath'); mx=N('ShaderNodeMixShader'); L(lp.outputs['Is Camera Ray'],mx.inputs[0]); L(bg.outputs[0],mx.inputs[1]); L(b2.outputs[0],mx.inputs[2]); L(mx.outputs[0],next(n for n in w.nodes if n.type=='OUTPUT_WORLD').inputs[0])
    l=bpy.data.lights.new('sun','SUN'); l.energy=.7; l.angle=.08; l.color=(1,.95,.86); q=bpy.data.objects.new('sun',l); sc.collection.objects.link(q); q.rotation_euler=(math.radians(48),0,math.radians(-38))
    if kind=='icon': o.location=(1.25,-8.6,1.35); look(o,(-.06,0,1.3)); o.data.lens=94; f=8.2
    else: o.location=(.5,-13.2,2.3); look(o,(.1,0,1.75)); o.data.lens=50; f=13.6; 
    o.data.dof.use_dof=True; o.data.dof.focus_distance=f; o.data.dof.aperture_fstop=.9 if kind=='icon' else 1.4
    render(out,False)
if __name__=='__main__':
    k,W,H,S,out=sys.argv[1:]; t0=time.time(); go(k,int(W),int(H),int(S),out); print('DONE',k,round(time.time()-t0))
