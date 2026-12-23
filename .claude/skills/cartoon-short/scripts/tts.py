"""Voices + timeline. usage: tts.py story.json outdir
story.json: {"title":..,"shots":[[name, pre_s, speaker, text, post_s, {opts}?], ...],"voices":{speaker:[voice,rate,pitch]}}"""
import asyncio,json,os,subprocess,sys,hashlib
ca=os.environ.get('SSL_CERT_FILE') or '/root/.ccr/ca-bundle.crt'
if os.path.exists(ca):
    import certifi;certifi.where=lambda:ca   # trust the sandbox proxy CA; verification stays on
import edge_tts
st=json.load(open(sys.argv[1]));out=sys.argv[2];os.makedirs(out+'/a',exist_ok=True)
V={'n':['th-TH-NiwatNeural','+0%','-4Hz'],'m':['th-TH-NiwatNeural','+6%','+4Hz'],'b':['th-TH-NiwatNeural','+2%','+32Hz'],'d':['th-TH-PremwadeeNeural','+0%','+45Hz'],**st.get('voices',{})}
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
asyncio.run(main())
t=0;o=[]
for q in st['shots']:
    n,a,w,s,b=q[:5];d=0
    if s:
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'{out}/a/{n}.mp3','-af','silenceremove=1:0:-45dB,areverse,silenceremove=1:0:-45dB,areverse','-ar','44100','-ac','1',f'{out}/a/{n}.wav'],check=True);d=(os.path.getsize(f'{out}/a/{n}.wav')-78)/88200
    o.append(dict(n=n,t=round(t,3),a=a,d=round(d,3),w=w,s=s,L=round(a+d+b,3)));t+=a+d+b
json.dump(dict(S=o,T=round(t,3)),open(out+'/tl.json','w'),ensure_ascii=False)
print(round(t,1),'s',[(x['n'],round(x['t'],1),x['d']) for x in o])
