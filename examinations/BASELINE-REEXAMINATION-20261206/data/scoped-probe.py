#!/usr/bin/env python3
"""Source-aware synthetic probes; run from the exact tag checkout."""
import copy, hashlib, json, sys, tempfile, zipfile
from pathlib import Path
root = Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
archive = root/'archives/LC-EXP-013-SCOPED-RELATIONSHIP-001.zip'
expected='5a2d9bb58c15065525d6862b6686e6e5965f4dea2585c7fe7bc0e60ce2d53926'
assert hashlib.sha256(archive.read_bytes()).hexdigest()==expected
with tempfile.TemporaryDirectory() as tmp, zipfile.ZipFile(archive) as z:
    z.extractall(tmp)
    sys.path.insert(0,str(next(Path(tmp).iterdir())/'src'))
    from fixtures import blank,claim,relation,reviewer,addclaim,addrelation,admit,ATOM,condition,addcondition
    from engine import agreement,reassess
    from contract import validate
    L=blank();r=reviewer(contexts=['default']);r['until']=4;L['reviewers'].append(r)
    addclaim(L,claim('a','T'));addclaim(L,claim('b','T'))
    addcondition(L,condition('yes-left','left','T'))
    rel=relation('r','CORRECTS','b','a',guard=['AND',['FACT','left'],['FACT','right']]);rel['until']=6
    addrelation(L,rel,False);L['admissions'].append(admit('r','CORRECTS',when=3))
    full=copy.deepcopy(L);addcondition(full,condition('yes-right','right','T',3))
    later=copy.deepcopy(full);addcondition(later,condition('no-right','right','F',4))
    no=copy.deepcopy(L);addcondition(no,condition('no-right','right','F',3))
    early=copy.deepcopy(full);early['admissions'][0]['observed']=2;early['conditions'][-1]['observed']=2;early['evidence'][-1]['observed']=2
    LINK={'op':'LINK','id':'r'}
    records={}
    def check(name,l,q,k,expected,ctx='default'):
        a=agreement(ATOM,l,q,k,ctx);b=agreement(LINK,l,q,k,ctx)
        assert (a['value'],b['value'])==expected,(name,a,b)
        records[name]={'q':q,'k':k,'context':ctx,'atom':a,'link':b}
        return a
    check('earlier_before_review',full,3,2,('U','U'))
    direct=check('review_and_evidence_visible',full,3,3,('T','T'))
    # Single-factor cutoff: guard satisfied at k=2 but admission observed at 3.
    review_only=copy.deepcopy(early);review_only['admissions'][0]['observed']=3
    check('review_only_cutoff_2',review_only,3,2,('U','U'))
    assert check('review_only_cutoff_3',review_only,3,3,('T','T'))==direct
    assert check('after_reviewer_expiry',full,4,3,('T','T'))==direct
    assert check('before_link_expiry',full,5,3,('T','T'))==direct
    end=check('at_link_expiry',full,6,3,('T','U')); assert not end['admitted'] and 'e-r' not in end['support']
    lab=check('unpermitted_query_context',full,3,3,('T','F'),'lab');assert not lab['admitted']
    check('right_missing',L,3,3,('U','U'))
    assert check('conflict_not_visible',later,3,3,('T','T'))==direct
    check('conflict_visible',later,3,4,('U','U'))
    check('guard_false',no,3,3,('T','F'))
    records['reassessment']=reassess(full,later,ATOM,3,3,4)
    def rejection(f):
        try:f()
        except ValueError as e:return str(e)
        raise AssertionError('unexpected acceptance')
    events=copy.deepcopy(full); events['authority_events']=[{'reviewer':'r-general','type':'REVOKE','observed':4,'effective':4}]
    edit=copy.deepcopy(full);edit['reviewers'][0]['until']=3+1 # actual baseline is 4, use prospective extension before an attempted shortening
    unexpired=copy.deepcopy(full);unexpired['reviewers'][0]['until']=20
    second=copy.deepcopy(full);second['admissions'].append(dict(admit('r','CORRECTS',when=4,outcome='WITHHELD'),id='review-r-2'))
    records['rejections']={'new_top_level_authority_events':rejection(lambda:validate(events)),
                           'retroactive_permission_list_edit':rejection(lambda:reassess(unexpired,edit,ATOM,3,3,4)),
                           'second_admission':rejection(lambda:validate(second))}
    print(json.dumps({'archive':expected,'cases':records},indent=2,sort_keys=True))
