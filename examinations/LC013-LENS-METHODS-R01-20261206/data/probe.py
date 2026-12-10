from copy import deepcopy
from pathlib import Path
import sys, json
sys.path.insert(0,str(Path(sys.argv[1]).resolve()/'src'))
from contract import blank,sha,scope,is_prefix
from engine import agreement,reassess
from fixtures import addclaim,claim,ATOM

q,k,ctx=5,3,'default'
base=blank(); addclaim(base,claim('a','T'))
def extended(old,row):
    nxt=deepcopy(old);addclaim(nxt,row);return nxt

def capture(fn):
    try:return {'projection_or_receipt':fn()}
    except Exception as e:return {'error_type':type(e).__name__,'error_message':str(e)}

def temporal(new):
    initial=sha(base)
    return dict(ledger=new, input_sha256=sha(new), exact_prefix=is_prefix(base,new),
                eligible=[r['id'] for r in new['claims'] if scope(r,q,k,ctx)],
                reassess=capture(lambda:reassess(base,new,ATOM,q,k,k,ctx)),
                predecessor_sha256_before=initial, predecessor_sha256_after=sha(base))

s1={key:temporal(L) for key,L in [('S1.0',base),('S1.1',extended(base,claim('b','F',2))),('S1.2',extended(base,claim('b','F',4)))]}
cap=deepcopy(base)
for i in range(1,10):addclaim(cap,claim(f'noise-{i}','T',pred='unrelated'))
def availability(L):
    elig=[r['id'] for r in L['claims'] if scope(r,q,k,ctx)]
    return dict(ledger=L,input_sha256=sha(L),eligible=elig,eligible_count=len(elig),
                default=capture(lambda:agreement(ATOM,L,q,k,ctx)),
                no_oracle=capture(lambda:agreement(ATOM,L,q,k,ctx,oracle_enabled=False)),
                reassess=capture(lambda:reassess(L,L,ATOM,q,k,k,ctx)))

s2={key:availability(L) for key,L in [('S2.0',cap),('S2.1',extended(cap,claim('noise-10','T',pred='unrelated'))),('S2.2',extended(cap,claim('noise-10','T',4,pred='unrelated')))]}
base1=s1['S1.0']['reassess'].get('projection_or_receipt',{}).get('after')
base2=s2['S2.0']['default'].get('projection_or_receipt')
checks={}
for key,arm in s1.items():
    r=arm['reassess'].get('projection_or_receipt',{}); after=r.get('after',{})
    checks[key]=[arm['exact_prefix'],arm['predecessor_sha256_before']==arm['predecessor_sha256_after']==r.get('before_ledger_sha256'),r.get('after_ledger_sha256')==arm['input_sha256'],r.get('before_cutoff')==r.get('after_cutoff')==k,(arm['predecessor_sha256_before']==arm['input_sha256'])==(key=='S1.0'),r.get('before')==base1,after.get('value')==('U' if key=='S1.1' else 'T'),(after==base1)==(key!='S1.1')]
for key,arm in s2.items():
    fail={'error_type':'ValueError','error_message':'oracle max ten claims'}
    r=arm['reassess'].get('projection_or_receipt',{})
    checks[key]=[arm['eligible_count']==(11 if key=='S2.1' else 10),base2 is not None and base2['value']=='T',arm['no_oracle'].get('projection_or_receipt')==base2,arm['default']==fail if key=='S2.1' else arm['default'].get('projection_or_receipt')==base2,arm['reassess']==fail if key=='S2.1' else (r.get('before')==r.get('after')==base2 and r.get('changed_fields')==[])]
print(json.dumps(dict(query=q,knowledge_cutoff=k,context=ctx,expression=ATOM,snapshot_arms=s1,availability_arms=s2,checks=checks),indent=2,sort_keys=True))
sys.exit(0 if all(all(check) for check in checks.values()) else 1)
