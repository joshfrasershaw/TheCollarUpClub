"""Pure local transitions. Persist the JSON via GitHub SHA compare-and-swap before external effects."""
import json,re,sys,hashlib
from pathlib import Path
from PIL import Image
from urllib.parse import urlsplit

def need(ok,reason):
    if not ok: raise ValueError(reason)

def discover(state,app):
    rows=re.findall(r"""\{\s*"?id"?\s*:\s*["']([^"']+)""",app.split('];',1)[0])
    need('var ARTICLES' in app and len(rows)>=len(state['baseline'])//2,'partial index')
    for key in rows:
        if key not in state['baseline']:
            state['stories'].setdefault(key,dict(status='pending',rounds=[]))
    return [k for k,v in state['stories'].items() if v['status']=='pending']

def digest(path,caption):
    with Image.open(path) as im:
        need(im.size==(1080,1350) and im.mode=='RGB' and im.format=='JPEG' and im.info.get('icc_profile'),'invalid export')
        im.load()
    need(0<len(caption.strip())<=2200,'caption')
    return hashlib.sha256(Path(path).read_bytes()+b'\0'+caption.encode()).hexdigest()

LIMITS=(25,20,20,15,10,10)
CHECKS='facts likeness typography single_scene story_specific rights crop'.split()
def grade(c):
    scores=c['scores']
    need(len(scores)==6 and all(type(x)==int and 0<=x<=cap for x,cap in zip(scores,LIMITS)),'invalid rubric')
    need(c.get('reason') and re.fullmatch('[a-f0-9]{64}',c['digest']),'missing review')
    return sum(scores) if all(c['checks'].get(k) is True for k in CHECKS) else 0

def transition(state,key,event,**e):
    row=state['stories'][key]
    status=row['status']
    if event=='review':
        need(status=='pending','review locked')
        choices=e['candidates']
        need(len(choices)==(1 if row['rounds'] else 2) and len({x['digest'] for x in choices})==len(choices),'distinct candidates required')
        best=max(choices,key=grade)
        row['rounds'].append(choices)
        if grade(best)>=90:
            row.update(status='ready',digest=best['digest'],layout=best['layout'])
        elif len(row['rounds'])>=3: row.update(status='held')
    elif event=='reserve':
        need(status=='ready' and state['mode']=='live','release locked')
        need(e['digest']==row['digest'] and all(e.get(x) is True for x in ['live_article','feed_clear','queues_clear','current']),'preflight')
        need(e.get('token'),'missing reservation')
        row.update(status='sending',token=e['token'])
    elif event=='receipt':
        need(status=='sending' and e['token']==row['token'] and e['provider_id'],'receipt')
        need(not row.get('provider_id'),'already submitted')
        row.update(provider_id=e['provider_id'])
    elif event=='verify':
        u=urlsplit(e['url'])
        need(status=='sending' and u.scheme=='https' and u.hostname in ('instagram.com','www.instagram.com') and re.fullmatch('/p/[A-Za-z0-9_-]+/?',u.path) and e.get('matches') is True,'verify actual media')
        need(all(v.get('permalink')!=u.path.rstrip('/') for v in state['stories'].values()),'duplicate')
        row.update(status='published',permalink=u.path.rstrip('/'))
    elif event=='metrics':
        need(status=='published' and e['day'] in (1,7),'metrics window')
        row.setdefault('metrics',{})[str(e['day'])]=e['values']
    else: raise ValueError('unknown event')
    return row['status']

if __name__=='__main__':
    path=Path(sys.argv[1])
    state=json.loads(path.read_text())
    if sys.argv[2]=='scan': print(discover(state,Path(sys.argv[3]).read_text()))
    else: print(transition(state,**json.load(sys.stdin)))
    path.write_text(json.dumps(state,indent=2,ensure_ascii=False)+'\n')
