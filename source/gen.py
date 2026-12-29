import json,re,sys
import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import build as b
def extra():
    D=[];bad=0;n=0
    for k,blk in enumerate(re.split(r'^@@ ',open(b.R+'/drills.txt').read(),flags=re.M)[1:],1):
        head,body=blk.split('\n',1);topic,lv,title,sig=[x.strip() for x in head.split('|')]
        top,sol=body.split('\n--\n');lines=top.split('\n');text=lines[0];tests=[x.split(' => ') for x in lines[1:] if x.strip()]
        chk='\n'.join(f'check({a} == {e} and type({a}) == type({e}), {json.dumps("`"+a+"` gives `"+e+"`",ensure_ascii=False)})' for a,e in tests)
        d=dict(id=re.sub(r'[^a-z0-9]+','',title.lower())[:18],topic=topic,level=int(lv),title=title,task=text,starter=f'def {sig}:\n    pass\n\nprint({tests[0][0]})',check=chk,solution=f'def {sig}:\n{sol.rstrip()}\n\nprint({tests[0][0]})')
        o,r,e=b.run(None,d['solution'],chk);n+=len(r)
        if e or not all(x[0] for x in r):print('DRILL',title,e,[x for x in r if not x[0]]);bad+=1
        o,r,e=b.run(None,d['starter'],chk)
        if not e and all(x[0] for x in r):print('DRILL starter passes',title);bad+=1
        D.append(d)
    assert len({d['id'] for d in D})==len(D)
    B=[]
    for x in open(b.R+'/bank.txt').read().splitlines():
        t,q,o,w=[y.strip() for y in x[2:].split(' | ')];o=[y.strip() for y in o.split(' ; ')];assert len(o)==4,q
        B.append(dict(t=t,q=q,o=o,why=w))
    K=[]
    for x in open(b.R+'/concepts.txt').read().splitlines():
        a=x.split('|');assert len(a)==4,x;K.append(a)
    assert len({a[1] for a in K})==len(K)
    print('drills',len(D),'checks',n,'bank',len(B),'concepts',len(K),'problems',bad);assert not bad
    return dict(drills=D,bank=B,concepts=K)
def data():
    L=b.lessons();assert b.verify(L)==0
    for l in L:
        if isinstance(l.get('term'),dict):pass
    S=[]
    for x in open(b.R+'/curriculum.txt').read().splitlines():
        p=x.split('|')
        if p[0]=='S':S.append(dict(n=int(p[1]),line=p[2],title=p[3],hpl=float(p[4]),pre=[] if p[5]=='-' else [int(i) for i in p[5].split(',')],out=p[6],lessons=[]))
        elif p[0]=='L':
            m=re.match(r'(.*?)(?: \*(\w+))?$',p[2]);d=dict(t=p[1],can=m[1])
            if m[2]:d['id']=m[2]
            S[-1]['lessons'].append(d)
        elif p[0]=='B':S[-1]['boss']=p[1]
    P=[]
    for x in open(b.R+'/projects.txt').read().splitlines():
        n,g,s,t,d,a=x.split('|');P.append(dict(n=int(n),g=g,s=[int(i) for i in s.split(',')],t=t,d=d,a=a))
    order=dict(F=[1,2,3],D=[27,28,29,32,20],C=[4,5,6,31,7,22],E=[8,9,11,30,14,10,15,16,17],A=[12,13,18,21,19,33],R=[23,24,25,26])
    assert sorted(sum(order.values(),[]))==list(range(1,34))
    # no cycles
    done=set()
    while len(done)<33:
        r=[s['n'] for s in S if s['n'] not in done and all(i in done for i in s['pre'])];assert r,'cycle';done|=set(r)
    ids={l['id'] for l in L};used=[l['id'] for s in S for l in s['lessons'] if 'id' in l]
    assert set(used)=={i for i in ids if i[0]!='b'} and len(used)==len(set(used))
    T={l['id']:l['title'] for l in L}
    for s in S:
        for l in s['lessons']:
            if 'id' in l and l['t']!=T[l['id']]:print('title',l['t'],'|',T[l['id']])
    return dict(schools=S,projects=P,order=order,lessons=L,**extra())
if __name__=='__main__':
    D=data();json.dump(D,open(os.path.join(b.R,'..','course.json'),'w'),ensure_ascii=False,indent=0)
    print(sum(len(s['lessons'])*s['hpl']+6 for s in D['schools']))
