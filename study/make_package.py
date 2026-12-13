"""Create a small source-only review package from an explicit file list."""
import hashlib, re, subprocess, sys
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path(__file__).resolve().parent
names = """
README.md upper.md lower.md log.md reference.py audit.py make_package.py
base08.json base09.json lower_input.json lower_validated.json lower_alt.json lower_recheck.json
candidate.json result08.json search.py search.log estimate.json make_input.py
moments.cpp moments_run.py moments-76-2.json moments-76-3.json
prefix.cpp prefix_run.py prefix-77-2.json prefix-78-2.json
contour.cpp contour_run.py contour-80-2.json contour-80-3.json
""".split()
files = {n:(root/n).read_bytes() for n in names}
for name, buf in files.items():
    text = buf.decode('utf-8')
    if re.search(r'(?i)(?<![A-Za-z])[A-Z]:[\\/]|/[U]sers/|/[h]ome/|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9]{10,}',text):
        raise ValueError('Inspect potentially private data in ' + name)
    if name.endswith('.md'):
        for path in re.findall(r'\]\(([^)]+)\)',text):
            if not path.startswith('https://') and path not in files:
                raise ValueError((name,path))
        if '__TABLE__' in text or '__MATCH__' in text or '__S__' in text:
            raise ValueError('Unresolved field in '+name)
output = subprocess.check_output([sys.executable, '-I', 'audit.py'],cwd=root)
files['check_output.txt'] = output
files['SHA256SUMS.txt'] = ''.join(hashlib.sha256(v).hexdigest()+'  '+k+'\n' for k,v in sorted(files.items())).encode()
for key in ['check_output.txt','SHA256SUMS.txt']:
    (root/key).write_bytes(files[key])
dest = root.parent/'PC-90029-research.zip'
with ZipFile(dest,'w') as zipout:
    for name, buf in sorted(files.items()):
        info = ZipInfo('study/'+name,(2026,12,13,0,0,0))
        info.compress_type = ZIP_DEFLATED
        zipout.writestr(info,buf)
with ZipFile(dest) as zin:
    if zin.testzip() is not None or any(zin.read('study/'+name)!=b for name,b in files.items()):
        raise ValueError('Archive validation failed')
print(output.decode().strip())
print(dest.name, len(files), 'files, bytes',dest.stat().st_size,'sha256',hashlib.sha256(dest.read_bytes()).hexdigest())
