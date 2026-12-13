"""Extract a hash-pinned subset of Shuai Meng's #405 reference from GitHub gist JSON."""
import sys, json, hashlib
from pathlib import Path

GIST = '15f56257c680cce80f85b9ed1770e44b'
REV = '237d38dd8801503c04afe820c60d045fd0102f15'
PIN = '0c762913dc38e284b63c86bc88244753d4a55e0d411befb5a0501c8bc5d89cbf'
REF = Path(__file__).resolve().parent.parent / 'reference'

def main():
    if len(sys.argv) != 2:
        raise SystemExit("Supply a local gist API JSON file, or --download for the pinned revision.")
    if sys.argv[1] == '--download':
        from urllib.request import urlopen
        with urlopen('https://api.github.com/gists/'+GIST+'/'+REV, timeout=60) as r:
            data = json.load(r)
    else:
        data = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8-sig'))
    def extract(name, sha):
        raw = data['files'][name]['content'].encode('utf-8')
        if hashlib.sha256(raw).hexdigest() != sha:
            raise SystemExit('Digest mismatch in ' + name)
        return raw
    manifest = extract('manifest.json', PIN)
    files = json.loads(manifest)['files']
    selected = {'manifest.json': manifest}
    for name, meta in files.items():
        buf = extract(name, meta['sha256'])
        if name in ('validated_tg.py', 'requirements.txt', 'PROOF.md', 'SCHEMA.md',
                    'optimized_control_certificate.json', 'optimized_control_verification.json'):
            selected[name] = buf
    print('Pinned manifest verified, matching file count', len(files))
    REF.mkdir(exist_ok=True)
    for name, buf in selected.items():
        dest = REF / name
        if dest.exists():
            if dest.read_bytes() != buf:
                raise SystemExit('Refusing to replace different file ' + name)
        else:
            with dest.open('xb') as f:
                f.write(buf)
    print('Reference subset ready in ../reference')

if __name__ == '__main__':
    main()
