// ---- helpers most stories need. hide(...objs); fresh(p,t) neutral person; put(p,scene,x,z,ry); say(p,c,face) mouth moves while the shot's line is spoken; cell(p,'ear'|'look'|0) phone; sweat(p,t); mouth(p) world position of the mouth; noodle(mesh...) ; board(parent,w,h,px,py,draw) picture plane; night(scene,k)
const hide=(...a)=>a.flat().forEach(m=>{(m.r||m).visible=false});
const fresh=(p,t,i=0)=>{p.r.visible=false;p.r.scale.setScalar(1);p.r.position.set(0,0,0);p.r.rotation.set(0,0,0);p.hip.position.set(0,1.02,0);p.hip.rotation.set(0,0,0);p.hip.scale.set(1,1+Math.sin(t*2.2+i*2)*.012,1);p.hd.rotation.set(0,0,Math.sin(t*1.5+i)*.02);p.hd.scale.setScalar(1);p.ll.rotation.set(0,0,0);p.lr.rotation.set(0,0,0);p.ll.visible=p.lr.visible=true;pose(p,REST);bend(p,false)};
const put=(p,s,x,z,ry=0,y=0)=>{s.add(p.r);p.r.visible=true;p.r.position.set(x,y,z);p.r.rotation.y=ry};
const say=(p,c,e={})=>p.f.set({m:c.sp?'open':'flat',o:c.op,lid:c.bk||.2,...e,...(c.sp?{m:'open',o:Math.max(c.op,e.o||0)}:{})});
const EARP=[-.15,1.5,0,1.75],LOOKP=[-.95,-.12,-.95,-.35];
const cells=new Map();const cell=(p,m)=>{if(!cells.has(p))cells.set(p,phone(p.R.h));const g=cells.get(p);g.visible=!!m;if(!m)return g;const[x,,y,z]=m=='ear'?EARP:LOOKP;p.R.a.rotation.set(x,0,m=='ear'?1.5:-.12);p.R.e.rotation.set(y,0,z);g.rotation.set(m=='ear'?0:-.5,m=='ear'?1.3:Math.PI,0);return g};
const sws=new Map();const sweat=(p,t)=>{if(!sws.has(p)){const g=[];for(let i=0;i<5;i++)g.push(S(p.hd,.045,'#8fd6f7',(i-2)*.21,0,.47));sws.set(p,g)}sws.get(p).forEach((d,i)=>{d.visible=true;d.position.y=.95-((t*.55+H(i))%1)*.75;d.scale.set(.8,1.3,.6)})};
const kitReset=()=>{spot(0);['b','n'].forEach(k=>{if(micOn[k])micOn[k].visible=false;if(shades[k])shades[k].visible=false});cells.forEach(g=>g.visible=false);sws.forEach(g=>g.forEach(d=>d.visible=false))};
const mouth=(p,dy=.33,dz=.5)=>{p.r.updateWorldMatrix(true,true);return p.hd.localToWorld(new T.Vector3(0,dy,dz))};
const tube=(m,P,r=.022)=>{m.geometry.dispose();m.geometry=new T.TubeGeometry(new T.CatmullRomCurve3(P),24,r,6)};
const board=(p,w,h,px,py,draw,x=0,y=0,z=0,back='#fffdf4')=>{const g=G(p,x,y,z);if(back)B(g,w+.04,h+.04,.03,back,0,0,0,.01);const m=add(g,new T.PlaneGeometry(w,h),txt(px,py,draw),0,0,.02);m.castShadow=false;return g};
const WAI=[[-.95,.42,-1.55,.42],[-.95,-.42,-1.55,-.42]];
const spotEl=document.createElement('div');spotEl.style.cssText='position:absolute;inset:0;background:radial-gradient(ellipse 42% 38% at 50% 50%,transparent 58%,rgba(6,5,24,.94));opacity:0';document.body.insertBefore(spotEl,ti);const spot=k=>{spotEl.style.opacity=k};
const micOn=p=>micOn[p===b?'b':'n']??=(()=>{const g=G(p.R.h,0,-.12,.12);const c=C(g,.05,.035,.42,'#2a2d38',0,.05,.06,12);c.rotation.x=.9;S(g,.1,'#c9ced6',0,.2,.24);g.visible=false;return g})();
const shades=p=>shades[p===b?'b':'n']??=(()=>{const g=G(p.hd,0,.56,.47);[-1,1].forEach(s=>B(g,.4,.26,.05,new T.MeshStandardMaterial({color:'#14101c',roughness:.12}),s*.22,0,0,.06));B(g,.1,.05,.05,'#14101c',0,.05,0,.01);g.visible=false;return g})();
const pages=(p,x,z,n=34,h=.09)=>{const g=G(p,x,0,z),a=[];for(let i=0;i<n;i++){const m=B(g,.86,h*.9,.66,i%9==4?'#e2616b':i%9==8?'#5a7fc0':i%2?'#fffdf6':'#d3dcea',(H(i)-.5)*.08,h*(i+.5),(H(i+40)-.5)*.08,.012);m.rotation.y=(H(i+80)-.5)*.16;a.push(m)}g.show=k=>a.forEach((m,i)=>m.visible=i<k);return g};
