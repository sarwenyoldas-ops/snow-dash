import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from chars import *
import time
def cam(o,view):
    if view=='front': o.location=(0,-11.2,4.4); look(o,(0,-.3,1.3)); o.data.lens=100
    else: o.location=(0,7.6,8.6); look(o,(0,-.28,.98)); o.data.lens=104
def go(t,view,g,W,H,s,out):
    t0=time.time(); reset(); NR.__setstate__(np.random.default_rng(5).__getstate__()); ALL[t](g); o=setup(view,W,H,s); cam(o,view); render(out,True); print('DONE',out,round(time.time()-t0,1),flush=True)
if __name__=='__main__':
    q=sys.argv[1]; out=sys.argv[2]; os.makedirs(out,exist_ok=True)   # q: scale%:samples ; rest t/view/g
    sc,s=map(int,q.split(':'))
    for a in sys.argv[3:]:
        t,v,g=a.split('/'); W,H=(480,640) if v=='front' else (300,400); go(t,v,g,W*sc//100,H*sc//100,s,f'{out}/{t}_{v}_{g}.png')
