"""Fast structural and arithmetic audit only. See README for actual certificate replay."""
from decimal import Decimal, getcontext
from fractions import Fraction as F
from pathlib import Path
import hashlib, json, re

ROOT = Path(__file__).resolve().parent
getcontext().prec = 48

def check(good, label):
    if not good:
        raise SystemExit('FAIL ' + label)

def read(name):
    return json.loads((ROOT / name).read_bytes())

def upper(name, target, level):
    file = f'{name}-{target}-{level}.json'
    obj = read(file)
    check(obj['target'] == f'{target}/1000' and obj['level'] == level and
          obj['depth_limit'] == 10 and obj['all_verified'] is True, file)
    check(hashlib.sha256((ROOT / (name + '.cpp')).read_bytes()).hexdigest()
          == obj['source_sha256'], 'source hash of ' + file)
    check(len(obj['blocks']) == 12, 'block count')
    total, least, depth = 0, 1e99, 0
    for i, block in enumerate(obj['blocks'], start=1):
        check(block['argv'] == [name, str(target), str(level), str(i), str(i+1), '10']
              and block['ok'] is True and block['exit'] == 0 and not block['stderr'], 'block status')
        lines = block['stdout'].splitlines()
        check(len(lines) == 3 and lines[0] ==
              f'sigma={target}/1000 h_level={level} steps={336*(2**level)} blocks=[{i},{i+1}) limit=10',
              'coverage header')
        check(lines[2].startswith(f'VERIFIED blocks=[{i},{i+1}) '), 'block verification')
        details = dict(field.split('=') for field in lines[2].split()[2:])
        n = int(details['leaves'])
        d = int(re.search(r'depth (\d+)',lines[1]).group(1))
        check(lines[1].startswith(f'block {i} passed, cumulative leaves {n},') and d <= 10,
              'leaf count and maximum depth')
        check(n == sum(int(details[t]) for t in ('direct','dual','rotated','polynomial')) and
              n >= 32 and (n-32) % 3 == 0, 'complete quadtree counts')
        margin = float(details['minimum'])
        check(0 < margin < 1e20, 'positive finite separation')
        total += n
        least, depth = min(least,margin), max(depth,d)
    check(total == obj['verified_leaves'], 'consistent leaf count')
    print(file, '12 blocks, leaves', total, 'max depth', depth, 'min diagnostic', least)

def main():
    a = read('lower_input.json')
    b = read('lower_alt.json')
    keys = ['schema','free_coefficients','k','c_center','c_radius','claimed_lower_bound']
    check(all(a[k] == b[k] for k in keys) and len(a['free_coefficients']) == 6, 'common lower witness')
    l = F(a['claimed_lower_bound'])
    check(l == F('0.07363524486874') and F(a['k'])*(F(a['c_center'][1])-F(a['c_radius'])) > l,
          'exact lower rational comparison')
    for f in ['lower_validated.json','lower_recheck.json']:
        r = read(f)
        check(all(r[k] is True for k in ['certified','krawczyk_interior','contraction','lower_bound_verified'])
              and r['admissibility']['envelope_certified'] is True and r['admissibility']['bernstein_subdivisions']==65536
              and F(r['claimed_lower_bound']) == l, f)
        print(f, 'positive verdict with claimed lower', r['claimed_lower_bound'])
    for name, target, level in [('contour',80,2),('contour',80,3),('prefix',78,2),
                                ('prefix',77,2),('moments',76,2),('moments',76,3)]:
        upper(name,target,level)
    u, l0 = F(76,1000), F('0.07349546544')
    check((u-l+l0+F('0.21281491402'))**2 < F(1,12), 'strict width reduction')
    check(l>l0 and u-l>F(1,1000), 'partial result only')
    width = Decimal((u-l).numerator)/Decimal((u-l).denominator)
    initial = (Decimal(1)/12).sqrt() - Decimal('0.07349546544')
    print('Width', width, 'DeltaW (rounded)', initial-width)
    print('PASS stored reports and arithmetic. Replay the solvers for verification.')

if __name__ == '__main__':
    main()
