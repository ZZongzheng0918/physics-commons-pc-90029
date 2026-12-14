"""Alternative endpoint arithmetic for the PC-90029 level-two cover."""
from pathlib import Path
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
s = (ROOT / "study/moments.cpp").read_bytes()
if hashlib.sha256(s).hexdigest() != "5f9a11ed0c65b4b70831da30fcd15fd51318ee39042396710a6790ddf47dd37f":
    raise RuntimeError("Unexpected input source")
cpp = s.decode()
start, stop = cpp.index("static inline double lo("), cpp.index("struct I{")
alt = r"""
#include <string.h>
#include <limits>
#include <fenv.h>
static_assert(sizeof(double)==8 && std::numeric_limits<double>::is_iec559);
// Move in the binary64 ordering, without adding a relative error estimate.
template<bool upper> static inline double extend_endpoint(double x){
 if(!isfinite(x)) abort();
 if(fabs(x)<0x1p-880) return upper ? 0x1p-879 : -0x1p-879;
 uint64_t u;
 memcpy(&u,&x,sizeof u);
 if((x>0)==upper) u+=16; else u-=16;
 double y;
 memcpy(&y,&u,sizeof y);
 if(!isfinite(y)) abort();
 return y;
}
static inline double lo(double x){return extend_endpoint<false>(x);}
static inline double hi(double x){return extend_endpoint<true>(x);}
static void check_setup(){
 if(fegetround()!=FE_TONEAREST) abort();
 for(double v : {1.,-1.,0x1p-880,-0x1p-880,0.75,-0.75}){
   double l=v,h=v;
   for(int i=0;i<16;++i){l=nextafter(l,-INFINITY);h=nextafter(h,INFINITY);}
   if(lo(v)!=l || hi(v)!=h) abort();
 }
}
"""
alt = "#include <initializer_list>\n" + alt
cpp = cpp[:start] + alt + cpp[stop:]
idx = cpp.index("{",cpp.index("int main(")) + 1
cpp = cpp[:idx] + "\n check_setup();\n" + cpp[idx:]
jobs = int(sys.argv[1]) if len(sys.argv)>1 else 3
if not 1<=jobs<=12:
    raise ValueError("Expected one to twelve workers")
with tempfile.TemporaryDirectory(prefix="pc29-round-") as d:
    tmp=Path(d)
    (tmp/"moments.cpp").write_bytes(cpp.encode())
    shutil.copyfile(ROOT/"study/moments_run.py",tmp/"moments_run.py")
    exe="moments.exe" if os.name=="nt" else "moments"
    compiler=os.environ.get("CXX","g++")
    flags=["-O3","-std=c++17","-fno-fast-math","-ffp-contract=off"]
    subprocess.run([compiler,*flags,"moments.cpp","-o",exe],cwd=d,check=True)
    subprocess.run([sys.executable,"-I","-B","-u","moments_run.py","76","2","10",str(jobs)],
                   cwd=d,check=True)
    report=json.loads((tmp/"moments-76-2.json").read_text())
    if not report["all_verified"] or len(report["blocks"])!=12:
        raise ArithmeticError("Incomplete cover")
    report["compiler"]=subprocess.check_output([compiler,"--version"],text=True).splitlines()[0]
    report["flags"]=flags
    report["widening"]="16 representable steps outward, or +/-2^-879 if |x| < 2^-880"
    (ROOT/"rounding-check.json").write_bytes((json.dumps(report,indent=2)+"\n").encode())
