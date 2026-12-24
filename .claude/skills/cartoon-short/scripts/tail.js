// ---- poses, helpers, render loop
const PHONE=[[0,-.12,-.12,0],[-.15,1.5,0,1.75]],SHRUG=[[-1.1,-.5,-.9,0],[-1.1,.5,-.9,0]];
const mixP=(A,B,k)=>[mx(A[0],B[0],k),mx(A[1],B[1],k)];
const sunOf=s=>s.children.find(x=>x.isDirectionalLight);const SUN0=new Map();
const sun=(s,c,i,env=.42)=>{const l=sunOf(s);if(!SUN0.has(s))SUN0.set(s,[l.color.getHex(),l.intensity]);if(c==null){l.color.setHex(SUN0.get(s)[0]);l.intensity=SUN0.get(s)[1]}else{l.color.set(c);l.intensity=i}s.environmentIntensity=env};
const shirt=[];b.r.traverse(m=>{if(m.isMesh&&(m.material===mat('#ef6f3c')||m.material===mat('#ffe9a8')||m.material===mat('#d63f5e')))shirt.push([m,m.material])});
const shirtless=on=>shirt.forEach(([m,o])=>{if(o===mat('#ef6f3c'))m.material=on?mat('#c98a5c'):o;else m.visible=!on});
const sit=(p,y=.95)=>{p.hip.position.y=y;p.ll.rotation.x=p.lr.rotation.x=-1.45};
const legs=new Map();const bend=(p,on)=>[p.ll,p.lr].forEach(l=>l.children.forEach((m,i)=>{if(!legs.has(m))legs.set(m,[m.position.clone(),m.rotation.x]);const[q,r]=legs.get(m);m.position.copy(q);m.rotation.x=r;if(on&&i){m.position.set(q.x,-.44-q.z,q.y+.45);m.rotation.x=1.57}}));
const lie=(p,z=.72)=>{p.r.position.set(-1.35,.92,-1.35);p.hip.position.set(0,0,0);p.hip.rotation.set(0,.25,z);p.hd.rotation.set(0,.05,-.42*z/.72);p.ll.visible=p.lr.visible=false};
//STORY//
window.render=t=>{let i=0;while(i<Q.length-1&&t>=Q[i+1].t)i++;const q=Q[i],u=t-q.t,v=u-q.a,sp=v>0&&v<q.d,op=sp?Math.round(Math.abs(Math.sin(v*13)*Math.sin(v*5+1))*6)/6:0;
 const c={t,u,v,k:u/q.L,d:q.d,after:v-q.d,sp:+sp,op,bk:t%2.9<.11?1:0,q};
 [n,b].forEach((p,j)=>{p.r.visible=true;p.r.position.set(0,0,0);p.r.rotation.set(0,0,0);p.hip.position.set(0,1.02,0);p.hip.rotation.set(0,0,0);p.hip.scale.set(1,1+Math.sin(t*2.4+j)*.012,1);p.hd.rotation.set(0,0,Math.sin(t*1.7+j*2)*.025);p.hd.scale.set(1,1,1);p.ll.rotation.set(0,0,0);p.lr.rotation.set(0,0,0);p.ll.visible=p.lr.visible=true;pose(p,REST)});
 b.hair.forEach(h=>h.visible=true);wind(t,.03,0);shirtless(false);um.visible=hat.visible=ph.visible=pb.visible=false;ph.rotation.set(0,1.3,0);pb.rotation.set(0,1.3,0);pm.uniforms.k.value=1;ti.textContent=i==0?TITLE:'';const sg0=i==Q.length-1?Math.min(1,Math.max(0,(SHARE_AT==null?c.after-.5:c.u-SHARE_AT)*5)):0;sh.textContent=sg0>0?SHARE:'';nt.textContent=sg0>0?NOTE:'';sh.style.transform=`scale(${sg0*(1+.25*Math.sin(sg0*Math.PI))})`;
 STORY.reset&&STORY.reset(c);const s=STORY[q.n](c);s.add(n.r,b.r);
 pm.uniforms.f.value=foc;R.setRenderTarget(rt);R.render(s,cam);R.setRenderTarget(null);R.render(ps,pc);
 su.textContent=(q.s&&v>-.05&&v<q.d+.45?(q.w=='n'?q.s:`"${q.s}"`):'').replace(/ ๆ/g,'\u00a0ๆ');su.style.color={b:'#ffe277',m:'#9be7ff',d:'#9be7ff',g:'#ffb3d1'}[q.w]||'#fff';su.style.width='900px';su.style.left='90px';su.style.textWrap='balance'};
window.T=TL.T;window.Q=Q;window.ok=1;
</script></body></html>
