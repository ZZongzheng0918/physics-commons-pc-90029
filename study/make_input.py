"""Choose rational free parameters and a convenient box for the original verifier."""
import sys,json
from pathlib import Path
from decimal import Decimal
sys.path.insert(0,'.')
import search as opt
import numpy as np
t=json.loads(Path('estimate.json').read_text())
r=json.loads(Path('../reference/optimized_control_certificate.json').read_text())
q=t['q']
factor=Decimal("0.99999999")
r['free_coefficients']=[str(Decimal(str(a))*factor) for a in q[2:]]
r['k']=str(t['k'])
x=np.array(t['x'])*float(factor)
o=opt.Shooting(n=9000,c=complex(*t['c']))
v,d=o.evaluate(np.r_[x,t['k']])
r['c_center']=[str(o.c.real),str(o.c.imag)]
r['c_radius']='2e-11'
r['bernstein_subdivisions']=65536
r['claimed_lower_bound']='0.0736352448'
print(v,r)
Path('candidate.json').write_text(json.dumps(r,indent=2)+'\n')
