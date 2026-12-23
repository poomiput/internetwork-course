// ---- bathroom: scene ba, tub, foam[], duck rd, shower drops via foam only
const ba=scene('#cfe8ea','#fff2dc',4,7,6);B(ba,12,.2,10,'#e8e2d4',0,-.1,0);B(ba,12,6,.2,'#d9eef0',0,3,-2.5);for(let i=-6;i<7;i++)for(let j=0;j<7;j++)B(ba,.66,.66,.05,(i+j)%5==0?'#f3b7a6':(i+j)%2?'#ffffff':'#eaf6f6',i*.7,.35+j*.7,-2.38,.02);
B(ba,3.7,.95,1.7,'#ffffff',0,.5,-.6,.3);B(ba,3.9,.14,1.9,'#f4f1ea',0,1,-.6,.07);[-1.5,1.5].forEach(x=>S(ba,.17,'#d8a94a',x,.09,.1));
const foam=[];for(let i=0;i<70;i++){const m=S(ba,.17+H(i)*.15,'#ffffff',(H(i+9)-.5)*3.1,1.08+H(i+50)*.16,-.6+(H(i+90)-.5)*1.25);foam.push(m)}for(let i=0;i<22;i++)foam.push(S(ba,.17+H(i+7)*.1,'#ffffff',(H(i+3)-.5)*1.3,1.22+H(i+60)*.3,.02+H(i)*.15));
const rd=G(ba,1.05,1.32,.12);S(rd,.17,'#f6c93c',0,0,0).scale.set(1.25,.85,1);S(rd,.11,'#f6c93c',-.1,.19,0);B(rd,.1,.04,.09,'#ef7d2c',-.22,.18,0,.015);S(rd,.02,'#222',-.16,.23,.08);
C(ba,.04,.04,2.4,'#c9ced4',1.75,3,-2.2);const shd=C(ba,.3,.12,.16,'#c9ced4',1.55,4.15,-1.95);shd.rotation.x=.4;B(ba,1.5,.08,.35,'#b67b45',-1.7,2.9,-2.2);[['#ef8a5b',-2.1],['#5aa9a2',-1.7],['#f1c453',-1.3]].forEach(([c,x])=>{C(ba,.13,.13,.42,c,x,3.15,-2.15);C(ba,.06,.06,.12,'#fff',x,3.42,-2.15)});
const hfoam=G(b0());function b0(){return ba}for(let i=0;i<16;i++)S(hfoam,.17+.06*H(i),'#ffffff',(H(i+31)-.5)*.95,(H(i+41))*.35,(H(i+51)-.5)*.7);
