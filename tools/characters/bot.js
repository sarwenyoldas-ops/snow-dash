window.__sim=function(o){
  // o:{seed,k,outfit,maxT,err,hor,W}
  let h=(o.seed*2654435761)>>>0||1;Math.random=()=>{h^=h<<13;h>>>=0;h^=h>>>17;h^=h<<5;h>>>=0;return h/4294967296};
  let r2=(o.seed*7919+13)>>>0||1;const R=()=>{r2^=r2<<13;r2>>>=0;r2^=r2>>>17;r2^=r2<<5;r2>>>=0;return r2/4294967296};
  muted=true;daily.last=dayKey();
  cfg.outfit=o.outfit||0;startGame(o.k);cd=0;
  
  const st={hits:0,T:0,minLead:999,gifts:0,close:0,perks:0,leads:[],stuck:0};
  let prevSlow=1,plan=0,minL=999;const dt=1/60;
  const isOb=k=>k!=='gift'&&k!=='orb'&&k!=='ice';
  function decide(){
    const A=abOf(curCi()),base=(D.v0+(D.v1-D.v0)*(1-Math.exp(-dist/7000)))*A.spd;
    let m=slow;if(has('turbo'))m*=1.55;if(has('slime'))m*=.6;if(has('duck'))m*=1.12;
    const sp=base*m,lat=.7*base*A.steer*(has('turbo')?1.25:1)*(has('slime')?.85:1);
    const hor=o.hor||1.3,sdt=.05,N=Math.round(hor/sdt);
    const obs=objs.filter(q=>!q.done&&!q.hit&&q.d>dist-40&&q.d<dist+sp*hor+60);
    let beam=[{x:px,vx,dir,c:0,first:null}];
    for(let i=0;i<N;i++){
      const nb=new Map(),d=dist+sp*sdt*(i+1);
      for(const s of beam)for(const tn of(i%2?[0]:[0,1])){
        const nd=tn?-s.dir:s.dir;let v=s.vx,x=s.x,c=s.c+(tn?.06:0);
        const ic=obs.some(q=>q.k==='ice'&&((q.x-x)/q.rx)**2+((q.d-d)/q.ry)**2<1);for(let j=0;j<3;j++){v+=(nd*lat-v)*(1-Math.exp(-sdt/3*(ic?3.2:11)));x+=v*sdt/3}
        if(x<M){x=M;v=0}if(x>W-M){x=W-M;v=0}
        for(const q of obs){
          const sy=PY-(q.d-d);if(sy<PY-60||sy>PY+40)continue;
          const qx=q.x+(q.mv?q.mv*(sdt*(i+1)):0);
          const dm=Math.min(Math.hypot(qx-x,sy-PY),Math.hypot(qx-x,sy-PY+24),Math.hypot(qx-x,sy-PY+12));
          if(q.k==='gift'||q.k==='orb'){if(dm<q.r+14)c-=q.k==='orb'?.8:.5*sdt*6}
          else if(isOb(q.k)){const RR=q.r+11+A.hitR;if(dm<RR+2)c+=4;else if(dm<RR+7)c+=.12}
        }
        const key=Math.round(x/5)*2+(nd>0?1:0),old=nb.get(key),f=s.first==null?tn:s.first;
        if(!old||old.c>c)nb.set(key,{x,vx:v,dir:nd,c,first:f});
      }
      beam=[...nb.values()];
    }
    let b=beam[0];for(const s of beam)if(s.c<b.c)b=s;
    return b.first;
  }
  let fr=0;
  const stop=o.stop?new Function('g','return '+o.stop):null;while(mode==='play'&&st.T<o.maxT){if(stop&&st.T>2&&stop({objs,dist,ap,lead,gifts,px,sy:q=>PY-(q.d-dist),W,score,banner,dis,inv,air})){st.stopped=true;break}
    if(fr++%5===0&&!(o.err&&R()<o.err)&&decide())turn();
    if(o.err&&R()<o.err*.02)turn();
    const s0=slow;update(dt);st.T+=dt;if(slow<s0-.05){st.hits++;const q=objs.filter(q=>q.hit).pop();st.by=(st.by||'')+(q?q.k[0]:'?')}
    minL=Math.min(minL,lead);if(fr%600===0){st.leads.push(Math.round(minL));minL=999}
    parts.length=0;
  }
  return {T:+st.T.toFixed(1),hits:st.hits,score,gifts,close:runClose,perks:runPerks,stopped:!!st.stopped,by:st.by,over:mode,nobj:objs.length,leads:st.leads.slice(0,12).join(',')};
};
