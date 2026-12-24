"""usage: mix.py story.json outdir -> outdir/mix.wav. Music + effects are synthesized; "quiet" shots have no beat; "sfx": [type, shot, offset|"v+x", dur?]"""
import json,sys,wave,numpy as np
st=json.load(open(sys.argv[1]));O=sys.argv[2];J=json.load(open(O+'/tl.json'));rg=np.random.default_rng(3);R=44100;N=int(J['T']*R);b=np.zeros(N);Q={q['n']:q for q in J['S']}
X=lambda d:np.arange(int(d*R))/R
sn=lambda p:np.sin(2*np.pi*p)
def put(t,x):
    s=int(max(0,t)*R);x=x[:max(0,N-s)];b[s:s+len(x)]+=x
def pl(t,m,a,D=.5,k=8):
    x=X(D);f=440*2**((m-69)/12);put(t,a*np.minimum(1,x*400)*np.exp(-k*x)*(sn(f*x)+.35*sn(2*f*x)+.12*sn(3*f*x)))
def noise(t,d,a,c):
    n=np.convolve(rg.uniform(-1,1,int(d*R)),np.ones(c)/c,'same')*np.sqrt(c);x=X(d)[:len(n)];put(t,a*n*np.minimum(1,np.minimum(x,d-x)*8))
def bonk(t,d=0,a=.4):
    x=X(.5);put(t,a*np.exp(-10*x)*(sn(170*x-90*x*x)+.4*rg.uniform(-1,1,len(x))*np.exp(-40*x)))
def slide(t,d=.35,f0=900,f1=180,a=.14):
    x=X(d);put(t,a*np.sin(np.pi*x/d)**.5*sn(f0*x+(f1-f0)*x*x/2/d))
def moo(t,d=1.3,a=.3):
    x=X(d);p=np.cumsum(115+25*np.sin(np.pi*x/d))/R;put(t,a*np.sin(np.pi*x/d)**.6*sum(sn(h*p)*g for h,g in((1,.6),(2,1),(3,.8),(4,.5),(5,.35))))
def ring(t,d=0):
    for i in range(2):x=X(.13);put(t+i*.17,.09*np.sin(np.pi*x/.13)*(sn(880*x)+sn(1320*x)))
def squawk(t,d=0,f=900,a=.12):
    for i in range(2):x=X(.16);p=np.cumsum(f-300*x/.16+60*sn(38*x))/R;put(t+i*.22,a*np.sin(np.pi*x/.16)*np.sign(sn(p))*.5)
def tick(t,d=2):
    for i in range(int(d/.5)):x=X(.04);put(t+i*.5,.22*np.exp(-120*x)*sn((1900 if i%2 else 1500)*x))
def run(t,d=1.3):
    for i in range(int(d/.15)):x=X(.09);put(t+i*.15,.22*np.exp(-45*x)*(sn(110*x)+.5*rg.uniform(-1,1,len(x))))
def game(t,d=4):
    for i in range(int(d/.13)):x=X(.1);f=440*2**([0,3,7,12,7,3,10,5][i%8]/12);put(t+i*.13,.035*np.exp(-14*x)*np.sign(sn(f*x)))
def splash(t,d=2):
    noise(t,d,.03,6)
    for i in range(int(d/.24)):x=X(.09);put(t+i*.24+rg.uniform(0,.1),.09*np.exp(-28*x)*sn(500*x+4500*x*x))
def sad(t,d=6):
    for i,m in enumerate([57,64,69,72,71,69,64,60,53,60,65,69,67,65,60,57,55,62,67,71]*2):
        if i*.42<d:pl(t+i*.42,m,.16,2,2.2);i%4==0 and pl(t+i*.42,m-12,.2,2.4,1.6)
def outro(t,d=0):
    for i,m in enumerate((67,64,60,48)):pl(t+i*.16,m,.18,.9,5)
def sizzle(t,d=2,a=.16):
    x=X(d);n=np.diff(rg.uniform(-1,1,len(x)+1));put(t,a*n*np.minimum(1,x*60)*(.35+.65*np.exp(-2.2*x))*np.minimum(1,(d-x)*4)*(1+.5*(rg.uniform(0,1,len(x))>.9993)))
    for i in range(int(d*9)):y=X(.03);put(t+rg.uniform(0,d-.05),.1*np.exp(-150*y)*rg.uniform(-1,1,len(y)))
def oink(t,d=.4,a=.2):
    for i in range(2):x=X(.17);p=np.cumsum(240+260*x/.17+50*sn(30*x))/R;put(t+i*.24,a*np.sin(np.pi*x/.17)**.5*(np.sign(sn(p))*.35+.5*rg.uniform(-1,1,len(x))*(sn(32*x)>0)))
def siren(t,d=1.6,a=.11):
    x=X(d);p=np.cumsum(820+330*np.sin(2*np.pi*1.7*x))/R;put(t,a*np.minimum(1,np.minimum(x,d-x)*20)*(sn(p)+.4*sn(2*p)+.2*sn(3*p)))
def engine(t,d=2,a=.05):
    x=X(d);p=np.cumsum(62+6*np.sin(2*np.pi*.6*x))/R;put(t,a*np.minimum(1,np.minimum(x,d-x)*8)*(np.sign(sn(p))*.5+sn(2*p)+.5*rg.uniform(-1,1,len(x))*(sn(p)>.6)))
def thud(t,d=0,a=.55):
    x=X(.4);put(t,a*(np.exp(-13*x)*sn(98*x-55*x*x)+.6*rg.uniform(-1,1,len(x))*np.exp(-55*x)))
def tink(t,d=0,a=.16):
    for i in(0,.13,.21,.26):x=X(.12);put(t+i,a*(1-i*2.5)*np.exp(-45*x)*(sn(2300*x)+.5*sn(3700*x)))
def snore(t,d=1.6,a=.3):
    x=X(d);n=np.convolve(rg.uniform(-1,1,len(x)),np.ones(30)/30,'same')*5.5;m=.5+.5*np.sign(sn(27*x));h=x<d*.55;e=np.where(h,np.sin(np.pi*x/(d*.55)),.35*np.sin(np.pi*np.clip((x-d*.55)/(d*.45),0,1)));put(t,a*np.abs(e)*n*np.where(h,.35+.65*m,.6))
def scribble(t,d=1.5,a=.1):
    for i in range(int(d/.075)):x=X(.06);put(t+i*.075,a*(.7+.5*(i%2))*np.sin(np.pi*x/.06)*np.diff(rg.uniform(-1,1,len(x)+1)))
def tada(t,d=0,a=.15):
    for o,c,D in((0,(60,64,67),.3),(.14,(60,64,67),.3),(.28,(65,69,72,77),1.3)):
        for m in c:pl(t+o,m,a,D,2.4)
    noise(t+.28,.5,.05,2)
def sea(t,d=3,a=.05):
    n=int(d*R);x=X(d);w=np.convolve(rg.uniform(-1,1,n),np.ones(9)/9,'same')*3;put(t,a*w*(.45+.55*np.sin(2*np.pi*x/2.6+.6)**2)*np.minimum(1,np.minimum(x,d-x)*5))
def bark(t,d=0,a=.26):
    for o,f in((0,430),(.2,390)):
        x=X(.15);p=np.cumsum(f*(1.15-1.1*(x/.15)**1.5*.6))/R;put(t+o,a*np.sin(np.pi*np.minimum(1,x/.15)**.6)*(.55*np.sign(sn(p))+.5*sn(2*p)+.4*rg.uniform(-1,1,len(x))))
def pop(t,d=0,a=.32):
    x=X(.09);put(t,a*np.sin(np.pi*x/.09)*sn(300*x+7500*x*x))
def shutter(t,d=0):
    for o,g in((0,.3),(.09,.22)):x=X(.05);put(t+o,g*np.exp(-90*x)*rg.uniform(-1,1,len(x)))
def slurp(t,d=1.5,a=.3):
    x=X(d);n=np.diff(np.convolve(rg.uniform(-1,1,len(x)+1),np.ones(5)/5,'same'));n=n/np.abs(n).max();put(t,a*n*(.45+.55*np.sin(2*np.pi*(13+4*np.sin(5*x))*x)**2)*np.minimum(1,np.minimum(x,d-x)*14)+.05*np.sin(np.pi*x/d)*sn(480*x+190*x*x/d))
def ding(t,d=0,a=.22):
    x=X(1.1);put(t,a*np.exp(-4*x)*(sn(1318*x)+.5*sn(2637*x)+.2*sn(3951*x)))
def knock(t,d=3,a=.45):
    for i in range(int(d)):x=X(.14);put(t+i*.22,a*np.exp(-38*x)*(sn(210*x)+.5*sn(330*x)+.35*rg.uniform(-1,1,len(x))*np.exp(-90*x)))
def snip(t,d=2,a=.24):
    for i in range(int(d)*2):x=X(.06);put(t+i*.13,a*np.exp(-60*x)*(rg.uniform(-1,1,len(x))*.8+sn(4200*x)*.4))
def ghost(t,d=2,a=.09):
    x=X(d);p=np.cumsum(520+170*np.sin(2*np.pi*.45*x)+14*np.sin(2*np.pi*6*x))/R;put(t,a*np.minimum(1,np.minimum(x,d-x)*4)*(sn(p)+.3*sn(2*p)))
def fan(t,d=2,a=.06):
    x=X(d);n=np.convolve(rg.uniform(-1,1,len(x)),np.ones(14)/14,'same')*3.5;put(t,a*n*(.7+.3*sn(22*x))*np.minimum(1,np.minimum(x,d-x)*8))
def cash(t,d=0):
    ding(t,0,.13);ding(t+.09,0,.17)
def boing(t,d=.5,a=.22):
    x=X(d);p=np.cumsum(260+190*np.sin(2*np.pi*11*x)*np.exp(-5*x))/R;put(t,a*np.exp(-6*x)*sn(p))
F=dict(slurp=slurp,ding=ding,knock=knock,snip=snip,ghost=ghost,fan=fan,cash=cash,boing=boing,sea=sea,bark=bark,pop=pop,shutter=shutter,thud=thud,tink=tink,snore=snore,scribble=scribble,tada=tada,siren=siren,engine=engine,sizzle=sizzle,oink=oink,bonk=bonk,slide=slide,moo=moo,ring=ring,squawk=squawk,tick=tick,run=run,game=game,splash=splash,sad=sad,outro=outro,rain=lambda t,d=2:noise(t,d,.07,2),wind=lambda t,d=2:noise(t,d,.05,60),crow=lambda t,d=0:squawk(t,0,620,.14),zap=lambda t,d=0:slide(t,.3,900,160))
def quiet(t):return any(Q[n]['t']-.1<t<Q[n]['t']+Q[n]['L'] for n in st.get('quiet',[]))
seq=st.get('tune') or [60,67,64,67,57,64,60,64,53,60,57,60,55,62,59,62];t=0;k=0
while t<J['T']-.6:
    if not quiet(t):
        pl(t,seq[k%16]+(12 if k%2 else 0),.075)
        if k%4==0:pl(t,seq[k%16]-12,.13,.8,5)
        if k%8 in(0,3,6):pl(t,seq[(k//4*4)%16]+[24,19,16][k%3],.04,.4)
    t+=.21;k+=1
for e in st.get('sfx',[]):
    q=Q[e[1]];o=e[2];t=q['t']+(q['a']+q['d']+float(o[2:]) if isinstance(o,str) else o);F[e[0]](t,*e[3:4])
v=np.zeros(N)
for q in J['S']:
    if q['s']:
        w=wave.open(f"{O}/a/{q['n']}.wav");x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768;s=int((q['t']+q['a'])*R);x=x[:N-s];v[s:s+len(x)]+=x/np.abs(x).max()*.85
e=np.convolve((np.abs(v)>.02).astype(float),np.ones(8000)/8000,'same');o=np.tanh((b*(1-.45*np.minimum(1,e*1.5))+v)*1.05)*.92
w=wave.open(O+'/mix.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((o*32000).astype(np.int16).tobytes());print('mix ok')
