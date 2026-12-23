import bpy,math,random
import numpy as np
from mathutils import Vector,Matrix,Euler
R=random.Random(7); NR=np.random.default_rng(7)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); MATS.clear(); KIND.clear()
MATS={}; KIND={}
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
def mat(name,col='#ffffff',rough=.6,metal=0,sheen=0,sss=0,bump=None,coat=0,emit=0,trans=0,kind='',col2=None,mix=None,ior=1.45,alpha=1):
    """bump=(type,scale,strength)"""
    if name in MATS: return MATS[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); I=b.inputs
    I['Base Color'].default_value=lin(col); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['IOR'].default_value=ior
    I['Sheen Weight'].default_value=sheen; I['Sheen Roughness'].default_value=.4; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.08
    I['Transmission Weight'].default_value=trans; I['Alpha'].default_value=alpha
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(1,.35,.2); I['Subsurface Scale'].default_value=.07
    if emit: I['Emission Color'].default_value=lin(col); I['Emission Strength'].default_value=emit
    tc=nt.nodes.new('ShaderNodeTexCoord')
    def tex(kind_,scale):
        if kind_=='wave':
            n=nt.nodes.new('ShaderNodeTexWave'); n.inputs['Scale'].default_value=scale; n.inputs['Distortion'].default_value=1.5
        elif kind_=='vor':
            n=nt.nodes.new('ShaderNodeTexVoronoi'); n.inputs['Scale'].default_value=scale
        else:
            n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=6
        nt.links.new(tc.outputs['Object'],n.inputs['Vector']); return n
    if bump:
        n=tex(bump[0],bump[1]); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump[2]; bp.inputs['Distance'].default_value=.02
        nt.links.new(n.outputs['Distance' if bump[0]=='vor' else 0],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],I['Normal'])
    if col2:
        n=tex(*(mix or ('noise',6))); r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.65
        r.color_ramp.elements[0].color=lin(col); r.color_ramp.elements[1].color=lin(col2)
        nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],I['Base Color'])
    if name=='skin': # rode wangen van de kou
        N=nt.nodes.new; L=nt.links.new; g=N('ShaderNodeNewGeometry'); ab=N('ShaderNodeVectorMath'); ab.operation='ABSOLUTE'; d=N('ShaderNodeVectorMath'); d.operation='DISTANCE'; d.inputs[1].default_value=(.27,.36,1.7)
        mr=N('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; [mr.inputs[i].__setattr__('default_value',v) for i,v in((1,.02),(2,.19),(3,.62),(4,0))]
        mx=N('ShaderNodeMix'); mx.data_type='RGBA'; ca=[i for i in mx.inputs if i.type=='RGBA']; ca[0].default_value=lin(col); ca[1].default_value=lin('#f47f6c')
        L(g.outputs['Position'],ab.inputs[0]); L(ab.outputs[0],d.inputs[0]); L(d.outputs['Value'],mr.inputs[0]); L(mr.outputs[0],mx.inputs[0]); L(next(o for o in mx.outputs if o.type=='RGBA'),I['Base Color'])
    MATS[name]=m; KIND[name]=kind; return m
def add(ob,m=None):
    bpy.context.scene.collection.objects.link(ob)
    if m: ob.data.materials.append(m)
    return ob
def mesh(name,v,f,m,smooth=True,sub=0):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,p)) for p in v],[],f); me.update()
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=add(bpy.data.objects.new(name,me),m)
    if sub: s=o.modifiers.new('s','SUBSURF'); s.levels=sub; s.render_levels=sub
    return o
def rotm(r): return np.array(Euler([math.radians(a) for a in r]).to_matrix())
def place(v,loc=(0,0,0),rot=(0,0,0),sc=(1,1,1)): return (np.asarray(v,float)*np.asarray(sc))@rotm(rot).T+np.asarray(loc)
def lathe(prof,m,loc=(0,0,0),rot=(0,0,0),sc=(1,1,1),n=96,rf=None,post=None,name='l'):
    """prof: [(r,z)...] ; rf(theta,i,t)->multiplier"""
    P=np.array(prof,float); k=len(P); th=np.linspace(0,2*np.pi,n,endpoint=False); v=[]
    for i,(r,z) in enumerate(P):
        q=r*(np.array([rf(a,i,i/(k-1)) for a in th]) if rf else 1)
        v.append(np.stack([q*np.cos(th),q*np.sin(th),np.full(n,z)],1))
    v=np.concatenate(v)
    if post: v=post(v)
    f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]
    f+=[tuple(range(n))[::-1],tuple((k-1)*n+j for j in range(n))]
    return mesh(name,place(v,loc,rot,sc),f,m)
def smooth_prof(pts,n=60):
    P=np.array(pts,float); t=np.linspace(0,1,len(P)); T=np.linspace(0,1,n); out=[]
    for d in range(2):
        y=P[:,d]; mm=np.gradient(y,t); i=np.clip(np.searchsorted(t,T,side='right')-1,0,len(t)-2); h=t[i+1]-t[i]; u=(T-t[i])/h
        out.append((2*u**3-3*u**2+1)*y[i]+(u**3-2*u**2+u)*h*mm[i]+(-2*u**3+3*u**2)*y[i+1]+(u**3-u**2)*h*mm[i+1])
    out[0]=np.maximum(out[0],0.0005); return list(zip(*out))
def ball(loc,sc,m,rot=(0,0,0),n=64,disp=None,name='b'):
    if not hasattr(sc,'__len__'): sc=(sc,)*3
    ph=np.linspace(.001,np.pi-.001,n//2); prof=[(math.sin(a),-math.cos(a)) for a in ph]
    return lathe(prof,m,loc,rot,sc,n=n,post=disp,name=name)
def tube(pts,rad,m,n=28,seg=60,rf=None,flat=None,name='t'):
    """afgeronde buis door punten; rad getal of lijst; rf(t)->maal; flat=(sx,sy) doorsnede"""
    P=np.array(pts,float); k=len(P); rr=np.array(rad if hasattr(rad,'__len__') else [rad]*k,float)
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; d/=d[-1]; T=np.linspace(0,1,seg)
    def cr(y):
        mm=np.gradient(y,d); i=np.clip(np.searchsorted(d,T,side='right')-1,0,k-2); h=d[i+1]-d[i]; u=(T-d[i])/h
        return (2*u**3-3*u**2+1)*y[i]+(u**3-2*u**2+u)*h*mm[i]+(-2*u**3+3*u**2)*y[i+1]+(u**3-u**2)*h*mm[i+1]
    C=np.stack([cr(P[:,a]) for a in range(3)],1); r=np.maximum(np.interp(T,d,rr),1e-3)
    if rf: r=r*np.array([rf(t) for t in T])
    tg=np.gradient(C,axis=0); tg/=np.linalg.norm(tg,axis=1)[:,None]
    up=np.array([0,0,1.]) if abs(tg[0][2])<.9 else np.array([0,1.,0]); u=np.cross(tg[0],up); u/=np.linalg.norm(u)
    rings=[];th=np.linspace(0,2*np.pi,n,endpoint=False); fx,fy=flat or (1,1)
    def ring(c,u,w,r): return c+r*(fx*np.cos(th)[:,None]*u+fy*np.sin(th)[:,None]*w)
    fr=[]
    for i in range(seg):
        u=u-tg[i]*np.dot(u,tg[i]); u/=np.linalg.norm(u); fr.append((u,np.cross(tg[i],u)))
    for a in np.linspace(.08,np.pi/2,7)[:-1]: rings.append(ring(C[0]-tg[0]*r[0]*math.cos(a)*min(fx,fy),*fr[0],r[0]*math.sin(a)))
    for i in range(seg): rings.append(ring(C[i],*fr[i],r[i]))
    for a in np.linspace(np.pi/2,.08,7)[0:][1:] if False else np.linspace(.08,np.pi/2,7)[:-1][::-1]: rings.append(ring(C[-1]+tg[-1]*r[-1]*math.cos(a)*min(fx,fy),*fr[-1],r[-1]*math.sin(a)))
    v=np.concatenate(rings); K=len(rings)
    f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(K-1) for j in range(n)]+[tuple(range(n))[::-1],tuple((K-1)*n+j for j in range(n))]
    return mesh(name,v,f,m)
def box(loc,sc,m,rot=(0,0,0),bev=.05,seg=4):
    x,y,z=[a/2 for a in sc]; v=[(i*x,j*y,k*z) for i in(-1,1) for j in(-1,1) for k in(-1,1)]
    o=mesh('box',v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m); o.location=loc; o.rotation_euler=[math.radians(a) for a in rot]
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg
    return o
def prism(poly,depth,m,loc=(0,0,0),rot=(0,0,0),bev=.02,sc=1):
    """platte vorm in x-z vlak, dikte langs y"""
    n=len(poly); v=[(x*sc,-depth/2,z*sc) for x,z in poly]+[(x*sc,depth/2,z*sc) for x,z in poly]
    f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    o=mesh('pr',v,f,m,smooth=False); o.location=loc; o.rotation_euler=[math.radians(a) for a in rot]
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3
    return o
def star(n=5,r=.4): return [((1 if i%2==0 else r)*math.sin(i*math.pi/n),(1 if i%2==0 else r)*math.cos(i*math.pi/n)) for i in range(2*n)]
def strands(C,rad,m,name='h'):
    """C: (N,K,3)"""
    N,K,_=C.shape; h=bpy.data.hair_curves.new(name); h.add_curves([K]*N)
    h.position_data.foreach_set('vector',C.astype(np.float32).ravel())
    t=np.linspace(1,.25,K); r=np.tile(rad*t,N)*np.repeat(NR.uniform(.7,1.2,N),K)
    a=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT'); a.data.foreach_set('value',r.astype(np.float32))
    return add(bpy.data.objects.new(name,h),m)
def sample(o,count,keep=None):
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); me=e.to_mesh(); me.calc_loop_triangles()
    nv=len(me.vertices); V=np.empty(nv*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3)
    N=np.empty(nv*3,np.float32); me.vertices.foreach_get('normal',N); N=N.reshape(-1,3)
    T=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',T); T=T.reshape(-1,3); e.to_mesh_clear()
    M=np.array(o.matrix_world); V=V@M[:3,:3].T+M[:3,3]; N=N@M[:3,:3].T
    A=np.linalg.norm(np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]),axis=1); i=NR.choice(len(T),count,p=A/A.sum())
    b=NR.random((count,2)); s=np.sqrt(b[:,:1]); w=np.c_[1-s,s*(1-b[:,1:]),s*b[:,1:]]
    P=(V[T[i]]*w[:,:,None]).sum(1); Q=(N[T[i]]*w[:,:,None]).sum(1); Q/=np.linalg.norm(Q,axis=1)[:,None]+1e-9
    if keep is not None: k=keep(P); P,Q=P[k],Q[k]
    return P,Q
def fur(o,count,length,rad,m,comb=(0,0,-.6),curl=.25,keep=None,K=6,clump=.35):
    bpy.context.view_layer.update()
    P,Q=sample(o,count,keep); n=len(P); L=(length(P) if callable(length) else np.full(n,length))*NR.uniform(.7,1.15,n)
    cb=comb(P) if callable(comb) else np.tile(np.array(comb,float),(n,1))
    d=Q+cb*.8+NR.normal(0,curl*.5,(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]
    # klitjes: haren trekken naar een paar leidharen
    g=NR.choice(n,max(8,n//40),replace=False); from_=P[g]
    idx=np.empty(n,int)
    for a in range(0,n,2000): idx[a:a+2000]=((P[a:a+2000,None]-from_[None])**2).sum(2).argmin(1)
    tip=from_[idx]+d[g][idx]*L[:,None]; t=np.linspace(0,1,K)[None,:,None]
    base=P[:,None]+d[:,None]*L[:,None,None]*t+cb[:,None]*(L[:,None,None]*.5)*t**2
    C=base*(1-clump*t**2)+(tip[:,None]+cb[:,None]*L[:,None,None]*.5)*(clump*t**2)
    return strands(C,rad,m)
def merge(obs,vox,m,smooth=6):
    """losse vormen laten samensmelten tot één vloeiend lichaam"""
    bpy.context.view_layer.update(); V=[];F=[];k=0
    for o in obs:
        M=o.matrix_world
        for v in o.data.vertices: V.append(tuple(M@v.co))
        for p in o.data.polygons: F.append([i+k for i in p.vertices])
        k=len(V); bpy.data.objects.remove(o)
    o=mesh('merged',V,F,m); r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; r.use_smooth_shade=True
    s=o.modifiers.new('sm','SMOOTH'); s.iterations=smooth; s.factor=.6; return o
def look(cam,to): cam.rotation_euler=(Vector(to)-cam.location).to_track_quat('-Z','Y').to_euler()
def setup(view,W,H,samples):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=samples; sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.03
    sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'; sc.cycles.max_bounces=6; sc.cycles.transparent_max_bounces=12
    sc.render.film_transparent=True; sc.cycles.film_transparent_glass=True; sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
    sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'; sc.view_settings.exposure=0
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND'); bg.inputs[0].default_value=(.72,.85,1,1); bg.inputs[1].default_value=.5
    f=1 if view=='front' else -1
    def area(loc,to,size,e,col):
        l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=e; l.color=col; o=bpy.data.objects.new('a',l); sc.collection.objects.link(o); o.location=loc; look(o,to)
    area((-3.2*f,-3.6*f,5.2),(0,0,1.2),1.6,215,(1,.93,.82)); area((3.8*f,-2*f,2.2),(0,0,1.2),3,45,(.75,.87,1)); area((1.8*f,4*f,3.6),(0,0,1.4),1.6,210,(.85,.93,1)); area((0,-2.5*f,-1.5),(0,0,1),4,22,(.9,.96,1))
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o; c.type='PERSP'; c.lens=85; c.sensor_width=36
    return o
def render(path,mask):
    sc=bpy.context.scene; sc.render.filepath=path; bpy.ops.render.render(write_still=True)
    if not mask: return
    mm={}
    for k,c in (('skin',(1,0,0,1)),('hair',(0,1,0,1)),('',(0,0,0,1))):
        m=bpy.data.materials.new('mask'+k); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=c; u=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],u.inputs[0]); mm[k]=m
    gl=bpy.data.materials.new('clear'); gl.use_nodes=True; nt=gl.node_tree; nt.nodes.clear(); e=nt.nodes.new('ShaderNodeBsdfTransparent'); u=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],u.inputs[0])
    for o in sc.objects:
        if o.type in('MESH','CURVES'):
            for i,m in enumerate(o.data.materials):
                if m: o.data.materials[i]=gl if KIND.get(m.name)=='glass' else mm.get(KIND.get(m.name,''),mm[''])
    sc.cycles.samples=24; sc.cycles.use_denoising=False; sc.render.filepath=path.replace('.png','_m.png'); sc.view_settings.view_transform='Standard'; bpy.ops.render.render(write_still=True)
