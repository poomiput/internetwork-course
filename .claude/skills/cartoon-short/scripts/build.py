"""usage: build.py story.json story.js outdir  -> outdir/m.html (needs outdir/node_modules/three)"""
import json,sys,os
D=os.path.dirname(os.path.abspath(__file__));st=json.load(open(sys.argv[1]));R=lambda p:open(os.path.join(D,p)).read()
if not st.get('share','').startswith(('แชร์ไปให้เพื่อน','ส่งคลิปนี้ไปให้เพื่อน')):sys.exit('story.json needs "share": "แชร์ไปให้เพื่อนที่..."')
h=R('head.html')+f"const TITLE={json.dumps(st['title'],ensure_ascii=False)},SHARE={json.dumps(st['share'],ensure_ascii=False)},SHARE_AT={json.dumps(st.get('share_at'))},NOTE={json.dumps(st.get('note',''),ensure_ascii=False)};\n"
for s in st.get('sets',['street']):h+=R(f'sets/{s}.js')+'\n'
h+=R('actors.js')+'\nconst pb=phone(b.R.h);pb.visible=false;\n'+R('tail.js').replace('//STORY//',open(sys.argv[2]).read())
open(sys.argv[3]+'/m.html','w').write(h)
