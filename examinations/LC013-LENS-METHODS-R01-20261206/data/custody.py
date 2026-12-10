import sys, hashlib, io, json, stat, zipfile
from pathlib import Path, PurePosixPath

def digest(b): return hashlib.sha256(b).hexdigest()
def inspect(z):
    seen=set(); files={}
    for i in z.infolist():
        n=i.filename; p=PurePosixPath(n); mode=stat.S_IFMT(i.external_attr >> 16)
        assert n==i.orig_filename and '\\' not in n and ':' not in n and not p.is_absolute() and all(x not in ('','.','..') for x in n.rstrip('/').split('/')), n
        assert str(p).casefold() not in seen and mode in (0,stat.S_IFREG,stat.S_IFDIR), n
        assert mode!=stat.S_IFDIR or i.is_dir(), n
        seen.add(str(p).casefold())
        if not i.is_dir(): files[n]=i
    keys={k.casefold() for k in files}
    assert all(not any(str(p).casefold() in keys for p in PurePosixPath(i.filename).parents) for i in z.infolist())
    assert z.testzip() is None
    return files

outer, subject, extracted, runtime=map(Path,sys.argv[1:]); runtime.mkdir(exist_ok=False)
outer_bytes=outer.read_bytes(); subject_bytes=subject.read_bytes()
assert digest(outer_bytes)=='986896cda2501f6da0e3ea2cc438292b711eb0b82fcf331c2dc4230b629bfe96'
assert digest(subject_bytes)=='5a2d9bb58c15065525d6862b6686e6e5965f4dea2585c7fe7bc0e60ce2d53926'
with zipfile.ZipFile(io.BytesIO(outer_bytes)) as z:
    files=inspect(z)
    assert {str(p.relative_to(extracted)) for p in extracted.rglob('*') if p.is_file()}==set(files)
    assert not any(p.is_symlink() for p in extracted.rglob('*'))
    assert all((extracted/n).read_bytes()==z.read(n) for n in files)
    original=z.read('NGAST-LENS-METHODS-PLUS-R01-INTEGRATED-CANDIDATE-001/source-archive/Lens_Methods+(20261123-212137).zip')
    outer_count=len(files)
with zipfile.ZipFile(io.BytesIO(original)) as z:
    original_count=len(inspect(z))
    legacy=z.read('Lens_Methods+/Lens_Set_Successor_v0.2.3.zip')
with zipfile.ZipFile(io.BytesIO(legacy)) as z: legacy_count=len(inspect(z))
reg=json.loads(next(extracted.rglob('SOURCE_REGISTER.json')).read_text())
assert digest(original)==reg['as_received_sha256'] and digest(legacy)==reg['runtime_archive_sha256']
with zipfile.ZipFile(io.BytesIO(subject_bytes)) as z:
    files=inspect(z); root='LC-EXP-013-SCOPED-RELATIONSHIP-001/'
    manifest={n:sha for sha,n in (line.split('  ',1) for line in z.read(root+'MANIFEST.sha256').decode().splitlines())}
    excluded={root+'results/test_results_latest.json'}  # README: mutable output is not in per-member manifest
    assert set(files)==excluded|{root+'MANIFEST.sha256'}|{root+n for n in manifest}
    assert all(digest(z.read(root+n))==sha for n,sha in manifest.items())
    same={}
    for m in reg['members']:
        if m['id'] in ('LMR','LSH'):
            f='methods/'+Path(m['preserved_path']).name
            assert manifest[f]==m['sha256']
            same[m['id']]={'member':f,'sha256':manifest[f],'byte_identical':True}
    for name in files:
        path=runtime/name
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(z.read(name))
print(json.dumps(dict(outer_sha256=digest(outer_bytes),outer_files=outer_count,initial_extraction_byte_verified=True,inner_sha256=digest(original),inner_files=original_count,legacy_sha256=digest(legacy),legacy_files=legacy_count,subject_sha256=digest(subject_bytes),subject_manifest_members=len(manifest),manifest_exclusions=sorted(excluded),co_located_sources=same),indent=2))
