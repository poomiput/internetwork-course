// actors
const n=person('n'),b=person('b');const ph=phone(n.R.h);ph.visible=false;
const um=G(n.r,.62,2.35,.3);const uc=add(um,new T.ConeGeometry(1.45,.6,10,1,true),new T.MeshStandardMaterial({color:'#e0565b',roughness:.6,side:T.DoubleSide,flatShading:true}),0,.95,0);C(um,.025,.025,2.1,'#ddd',0,.1,0);
const hat=G(b.hd,0,1.12,0);C(hat,.42,.42,.4,'#fff',0,.15,0,28);for(let i=0;i<7;i++)S(hat,.24,'#fff',Math.cos(i*.9)*.27,.42,Math.sin(i*.9)*.27);
const cam=new T.PerspectiveCamera(36,1080/1920,.1,60);let foc=5;const A=(x,y,z,a,bb,c,f=36)=>{cam.fov=f;cam.updateProjectionMatrix();cam.position.set(x,y,z);cam.lookAt(a,bb,c);foc=Math.hypot(x-a,y-bb,z-c)};
const cl01=x=>Math.max(0,Math.min(1,x)),ez=x=>{x=cl01(x);return x*x*(3-2*x)},el=x=>x<=0?0:x>=1?1:1+Math.pow(2,-9*x)*Math.sin((x*9-.75)*2.094)*-1*-1;
const J=(p,L,R)=>{p.L.a.rotation.set(L[0],0,L[1]);p.L.e.rotation.set(L[2],0,L[3]);p.R.a.rotation.set(R[0],0,R[1]);p.R.e.rotation.set(R[2],0,R[3])};
const mx=(A,B,k)=>A.map((v,i)=>v+(B[i]-v)*k),REST=[[0,-.12,-.12,0],[0,.12,-.12,0]],CROSS=[[-.62,.05,-.45,1.5],[-.72,-.05,-.55,-1.5]],HIPS=[[.1,-.85,0,1.45],[.1,.85,0,-1.45]];
const pose=(p,P,Q=P,k=0)=>J(p,mx(P[0],Q[0],k),mx(P[1],Q[1],k));
const walk=(p,t,a=1)=>{const s=Math.sin(t*9);p.ll.rotation.x=s*.6*a;p.lr.rotation.x=-s*.6*a;p.L.a.rotation.x-=s*.55*a;p.R.a.rotation.x+=s*.55*a;p.L.e.rotation.x-=.35*a;p.R.e.rotation.x-=.35*a;p.hip.position.y=1.02+Math.abs(Math.cos(t*9))*.07*a;p.hip.rotation.z=s*.04*a;p.hd.rotation.z=-s*.05*a};
const wind=(t,a,w=.4)=>b.hair.forEach((h,j)=>h.rotation.set(h.b.x,h.b.y,h.b.z+w+Math.sin(t*9+j)*a));
// post: depth blur + bloom
const PR=.75,W=1080*PR,HH=1920*PR;const rt=new T.WebGLRenderTarget(W,HH,{type:T.HalfFloatType,samples:4});rt.depthTexture=new T.DepthTexture(W,HH);
const pm=new T.ShaderMaterial({uniforms:{c:{value:rt.texture},d:{value:rt.depthTexture},f:{value:5},k:{value:1},px:{value:new T.Vector2(1/W,1/HH)}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`varying vec2 u;uniform sampler2D c,d;uniform float f,k;uniform vec2 px;
float Z(vec2 p){float z=texture2D(d,p).x*2.-1.;return 2.*.1*60./(60.1-z*59.9);}float R(float z){return clamp((abs(z-f)/z-.13)*k*26.,0.,11.);}
void main(){float z=Z(u),r=R(z);vec3 a=texture2D(c,u).rgb;float w=1.;vec3 bl=vec3(0.);for(int i=0;i<22;i++){float fi=float(i)+.5,an=fi*2.39996,q=sqrt(fi/22.);vec2 o=vec2(cos(an),sin(an))*q;if(r>.6){vec2 p=u+o*r*px;float zz=Z(p),rr=R(zz);float g=(zz<z-.3&&rr<r*.6)?.03:1.;a+=texture2D(c,p).rgb*g;w+=g;}if(i<12){vec3 e=texture2D(c,u+o*46.*px).rgb;bl+=max(e-.82,0.);}}
a/=w;a+=bl/12.*.5;float l=dot(a,vec3(.3,.59,.11));a=mix(vec3(l),a,1.13);gl_FragColor=vec4(a,1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`,depthTest:false,depthWrite:false});const ps=new T.Scene();const pq=new T.Mesh(new T.PlaneGeometry(2,2),pm);pq.frustumCulled=false;ps.add(pq);const pc=new T.Camera();
