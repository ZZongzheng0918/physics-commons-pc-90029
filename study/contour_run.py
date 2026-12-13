"""Parallel replay of the interval cover on 12 contiguous wavenumber blocks."""
import json,sys,hashlib,time,subprocess,os,re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
base=Path(__file__).resolve().parent
def run(s,level,depth,jobs):
    exe=base/('contour.exe' if os.name=='nt' else 'contour')
    def one(j):
        args=[str(exe),str(s),str(level),str(j),str(j+1),str(depth)]
        r=subprocess.run(args,cwd=base,capture_output=True,text=True)
        out=r.stdout.strip()
        parts=out.splitlines()
        ok=bool(r.returncode==0 and parts and parts[-1].startswith(f'VERIFIED blocks=[{j},{j+1}) '))
        print(j,ok,parts[-1] if parts else r.stderr,flush=True)
        return dict(argv=['contour',*args[1:]],exit=r.returncode,ok=ok,stdout=out,stderr=r.stderr)
    t0=time.monotonic()
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        rec=list(pool.map(one,range(1,13)))
    ok=all(v['ok'] for v in rec)
    nsum=sum(int(re.search('leaves=([0-9]+)',q['stdout']).group(1)) for q in rec if q['ok'])
    report=dict(target=f'{s}/1000',level=level,depth_limit=depth,all_verified=ok,
                source_sha256=hashlib.sha256((base/'contour.cpp').read_bytes()).hexdigest(),
                verified_leaves=nsum,elapsed_seconds=round(time.monotonic()-t0,3),blocks=rec)
    print('VERIFIED' if ok else 'INCONCLUSIVE',nsum,report['elapsed_seconds'])
    (base/f'contour-{s}-{level}.json').write_text(json.dumps(report,indent=2)+'\n')
    if not ok:raise SystemExit(1)
if __name__=='__main__':run(*map(int,sys.argv[1:]))
