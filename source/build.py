import re,json,io,contextlib,traceback,os
R=os.path.dirname(os.path.abspath(__file__))
CODE={'predict','starter','check','solution','bug','bugcheck','bugfix','setup','term'}
def parse(t):
    out=[]
    for blk in re.split(r'^@@ ',t,flags=re.M)[1:]:
        head,body=blk.split('\n',1)
        i,k,title,mins=[x.strip() for x in head.split('|')]
        d=dict(id=i,kind=k,title=title,mins=int(mins))
        for s in re.split(r'^%%',body,flags=re.M)[1:]:
            h,c=s.split('\n',1) if '\n' in s else (s,'')
            p=h.split(None,1);n=p[0];c=c.strip('\n')
            if len(p)>1:d[n]=p[1].strip();continue
            if n in CODE:d['termdata' if n=='term' else n]=json.loads(c) if n=='term' else c
            elif n=='flow':d[n]=[[y.strip() for y in x.split('|',1)] for x in c.splitlines() if x.strip()]
            elif n in('fill','bugfill'):
                d[n]=[]
                for x in c.splitlines():
                    if x.strip():
                        q,a,w=[y.strip() for y in x.split('|',2)];d[n].append(dict(q=q,a=[z.strip() for z in a.split(';')],why=w))
            elif n in('hints','mistakes','notes'):d[n]=[x for x in c.splitlines() if x.strip()]
            elif n=='read':d[n]=[[y.strip() for y in x.split('|')] for x in c.splitlines() if x.strip()]
            elif n=='quiz':
                q=[]
                for x in c.splitlines():
                    if x[:2]=='? ':q.append(dict(q=x[2:],o=[],c=None))
                    elif x[:2]in('- ','+ '):
                        if x[0]=='+':q[-1]['c']=len(q[-1]['o'])
                        q[-1]['o'].append(x[2:])
                    elif x[:2]=='! ':q[-1]['why']=x[2:]
                    elif x.strip():raise SystemExit(i+' quiz '+x)
                assert all(z['c'] is not None and z.get('why') for z in q),i
                d[n]=q
            else:d[n]=c.strip()
        out.append(d)
    return out
def run(setup,src,chk=None):
    ns={'__name__':'__main__','_src':src};res=[];buf=io.StringIO()
    ns['check']=lambda c,m:res.append((bool(c),m))
    err=None
    with contextlib.redirect_stdout(buf):
        try:
            if setup:exec(setup,ns)
            exec(src,ns)
        except Exception as e:err='run: '+repr(e)
        out=buf.getvalue()
        if chk and not err:
            try:exec(chk,ns)
            except Exception as e:err='check: '+repr(e)
    return out,res,err
def lessons():
    L=[]
    for n in '123456789':
        p=f'{R}/lessons/{n}.txt'
        if os.path.exists(p):
            for d in parse(open(p).read()):d['term']=int(n);L.append(d)
    return L
def verify(L):
    bad=0;tests=0;ex=0
    for d in L:
        if 'predict' in d:
            o,_,e=run(d.get('setup'),d['predict'])
            if e:print(d['id'],'PREDICT',e);bad+=1
            d['predict_out']=o.rstrip('\n')
        for a,b,c in(('solution','starter','check'),('bugfix','bug','bugcheck')):
            if c not in d:continue
            ex+=1
            o,r,e=run(d.get('setup'),d[a],d[c]);tests+=len(r)
            if e or not all(x[0] for x in r):print(d['id'],a,e,[x for x in r if not x[0]]);bad+=1
            o2,r2,e2=run(d.get('setup'),d[b],d[c])
            if not e2 and all(x[0] for x in r2):print(d['id'],b,'PASSES UNEXPECTEDLY');bad+=1
            d.setdefault('nchecks',{})[c]=len(r)
    print('exercises',ex,'checks',tests,'problems',bad);return bad
if __name__=='__main__':
    L=lessons();print(len(L),[d['id'] for d in L]);verify(L)
