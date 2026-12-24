"""Voices + timeline. usage: tts.py story.json outdir
story.json: {"title":..,"shots":[[name, pre_s, speaker, text, post_s, {opts}?], ...],"voices":{speaker:[voice,rate,pitch]}}
ENGINE=eleven uses ElevenLabs (key injected by the environment, or ELEVENLABS_API_KEY); per-shot opts "el": acting tags, "elv": voice id, "also": [more voice ids saying the line at the same time], "fx": "phone", "say": spoken text when it must differ from the subtitle."""
import asyncio,json,os,subprocess,sys,hashlib,time,urllib.request,urllib.error
ca=os.environ.get('SSL_CERT_FILE') or '/root/.ccr/ca-bundle.crt'
if os.path.exists(ca):
    import certifi;certifi.where=lambda:ca   # trust the sandbox proxy CA; verification stays on
import edge_tts
st=json.load(open(sys.argv[1]));out=sys.argv[2];os.makedirs(out+'/a',exist_ok=True)
V={'n':['th-TH-NiwatNeural','+0%','-4Hz'],'m':['th-TH-NiwatNeural','+6%','+4Hz'],'b':['th-TH-NiwatNeural','+2%','+32Hz'],'d':['th-TH-PremwadeeNeural','+0%','+45Hz'],'g':['th-TH-PremwadeeNeural','+0%','+10Hz'],**st.get('voices',{})}
EL={'n':'TX3LPaxmHKxFdv7VOQHJ','m':'TX3LPaxmHKxFdv7VOQHJ','b':'N2lVS1w4EtoT3dr4eOWO','d':'FGY2WhTYpPnrIDTdsKH5','g':'cgSgspJ2msm6clMCkdW9',**st.get('eleven_voices',{})}
MODEL=os.environ.get('ELEVEN_MODEL','eleven_v4')
def eleven(q):
    n,_,w,s=q[:4];o=q[5] if len(q)>5 else {}
    if not s:return
    vs=[o.get('elv',EL[w])]+o.get('also',[]);text=(o.get('el','')+' '+o.get('say',s)).strip();f=f'{out}/a/{n}.mp3'
    if len(vs)==1:return fetch(vs[0],text,f,n)
    fs=[f'{out}/a/{n}+{i}.mp3' for i in range(len(vs))];[fetch(v,text,g,n) for v,g in zip(vs,fs)];cut='silenceremove=1:0:-45dB,loudnorm=I=-18'
    subprocess.run(['ffmpeg','-v','error','-y',*sum((['-i',g] for g in fs),[]),'-filter_complex',''.join(f'[{i}]{cut}[v{i}];' for i in range(len(fs)))+''.join(f'[v{i}]' for i in range(len(fs)))+f'amix=inputs={len(fs)}:normalize=0','-ar','44100',f],check=True)
def fetch(v,text,f,n):
    key=hashlib.md5(f'{MODEL}{v}{text}'.encode()).hexdigest()
    if os.path.exists(f) and os.path.exists(f+'.key') and open(f+'.key').read()==key:return
    h={'content-type':'application/json'}
    if os.environ.get('ELEVENLABS_API_KEY'):h['xi-api-key']=os.environ['ELEVENLABS_API_KEY']
    rq=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{v}?output_format=mp3_44100_128',json.dumps(dict(text=text,model_id=MODEL)).encode(),h)
    for z in range(3):
        try:
            open(f,'wb').write(urllib.request.urlopen(rq,timeout=60).read());open(f+'.key','w').write(key);return
        except urllib.error.HTTPError as e:
            m=e.read()[:300];print('retry',n,e.code,m,flush=True)
            if e.code not in(429,500,502,503):break
            time.sleep(3*(z+1))
    sys.exit(f'voice failed: {n}')
async def main():
    sem=asyncio.Semaphore(4)
    async def one(q):
        n,_,w,s=q[:4];o=q[5] if len(q)>5 else {}
        if not s:return
        v,r,p=V[w];r=o.get('rate',r);p=o.get('pitch',p);key=hashlib.md5(f'{v}{r}{p}{s}'.encode()).hexdigest();f=f'{out}/a/{n}.mp3'
        if os.path.exists(f) and os.path.exists(f+'.key') and open(f+'.key').read()==key:return
        async with sem:
            for z in range(4):
                try:
                    await asyncio.wait_for(edge_tts.Communicate(s,v,proxy=os.environ.get('HTTPS_PROXY'),rate=r,pitch=p).save(f),20);open(f+'.key','w').write(key);return
                except Exception as e:
                    print('retry',n,type(e).__name__,str(e)[:120],flush=True);await asyncio.sleep(1.5*(z+1))
            sys.exit(f'voice failed: {n}')
    await asyncio.gather(*[one(q) for q in st['shots']])
if os.environ.get('ENGINE')=='eleven':
    for q in st['shots']:eleven(q)
else:asyncio.run(main())
t=0;o=[]
for q in st['shots']:
    n,a,w,s,b=q[:5];d=0
    if s:
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'{out}/a/{n}.mp3','-af','silenceremove=1:0:-45dB,areverse,silenceremove=1:0:-45dB,areverse'+(',highpass=f=450,lowpass=f=3000' if len(q)>5 and q[5].get('fx')=='phone' else ''),'-ar','44100','-ac','1',f'{out}/a/{n}.wav'],check=True);d=(os.path.getsize(f'{out}/a/{n}.wav')-78)/88200
    o.append(dict(n=n,t=round(t,3),a=a,d=round(d,3),w=w,s=s,L=round(a+d+b,3)));t+=a+d+b
json.dump(dict(S=o,T=round(t,3)),open(out+'/tl.json','w'),ensure_ascii=False)
print(round(t,1),'s',[(x['n'],round(x['t'],1),x['d']) for x in o])
