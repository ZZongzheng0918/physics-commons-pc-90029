# PC-90029 · An unstable Taylor–Goldstein mode and a uniform growth bound

**Partial result for independent review** · Zongzheng Zhang, Tsinghua University · 13 December 2026

[Problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/405) · [Lower witness](submission/lower_input.json) · [Lower argument](study/lower.md) · [Upper proof](study/upper.md) · [Reproduction details](study/README.md) · [Work log](log.md) · [AI trajectory](trace/README.md)

For Shuai Meng's revision 2 with fixed buoyancy jump and second moment, we propose

$$
0.07363524486874 \le \Gamma_* \le 0.076 .
$$

The exact width is 0.00236475513126. The decrease from the fixed starting width is $1/\sqrt{12}-0.07586022057126>0.21281491402$. The complete-answer threshold is 0.001.

- **Lower bound.** At $k=0.6100042518973436$, the [reference verifier](https://gist.github.com/ShuaiMeng0601/15f56257c680cce80f85b9ed1770e44b/237d38dd8801503c04afe820c60d045fd0102f15) validates the entire profile envelope, moment reconstruction and a continuous unstable root. See the [full output](check_output.txt) and [second run](study/lower_recheck.json). The new lower bound alone improves the fixed endpoint by 0.00013977942874.
- **Upper bound.** Exclude roots on a moving contour by matching two inward logarithmic derivatives. Project the first variation onto the common six-dimensional space of admissible profile perturbations and control the nonlinear error on every step. The argument principle then excludes all growing branches above that contour. [Level 2](study/moments-76-2.json) and [level 3](study/moments-76-3.json) both pass. They use the same [code](study/moments.cpp). Expert review of the proof and floating-point assumptions is requested.
- **Context.** [Krutikov's #714](https://github.com/OpenRSI-Foundation/physics-commons/issues/714) gives the comparison interval [0.07349546544, 0.17]. No global optimizer, physical mode classification or priority claim is made.

## 14 December 2026 · Cross-check with a different rounding implementation

Run `python3 -I -B rounding_check.py 6` in the repository root with GCC available. The integer controls parallel workers. The [replay script](rounding_check.py) verifies the SHA-256 of the original C++ source, prepares a temporary build and writes [rounding-check.json](rounding-check.json) only after the 12 blocks pass. The two original reports remain in place.

This run changes the compiler and the widening of binary64 endpoints. For a finite rounded result $x$ with $|x|\ge 2^{-880}$, move 16 representable steps toward the desired infinity. At these magnitudes the move cannot cross zero. Magnitude bits increase with the absolute value, so the integer shift reverses direction for negative values. The program checks both directions against 16 applications of `nextafter` at representative values of both signs, including binade boundaries. At smaller magnitudes it uses the symmetric enclosure $[-2^{-879},2^{-879}]$. For a correctly rounded elementary operation, one adjacent step already brackets the exact result when finite. The larger shift provides slack. The run still requires the IEEE assumptions and the analytic error estimates in [the upper proof](study/upper.md).

Linux GCC 11.4.0 verified all 12 level-two blocks at $76/1000$, with 25,476 terminal boxes and 110,229,504 reported steps. The number of leaves agrees block by block with the original level-two run. The smallest printed diagnostic separation was about $4.31\times10^{-7}$, in block 9. It measures separation in a local test, not an error on the growth bound. This replay shares the contour, Riccati and moment calculations with the original verifier. It tests sensitivity to the endpoint code and compiler. It cannot exclude a shared mistake in the mathematics or implementation.

## Reproduce

Run from the repository root in a clean Python 3.12 environment. The first command checks the stored reports and hashes. The second downloads the pinned public reference and verifies the manifest and the 25 files it names. The original reference code is not redistributed.

```sh
python -I study/audit.py
python -I study/reference.py --download
python -m pip install -r reference/requirements.txt
python -I reference/validated_tg.py submission/lower_input.json --output replay.json
```

Look for `certified` and `lower_bound_verified` both true. Only `runtime_seconds` is expected to vary on the tested build. The copy of the witness in `study/lower_input.json` is byte-identical to the submission input. The reference verifier checks the lower bound only.

For the uniform upper calculation, build with strict IEEE binary64 arithmetic and round-to-nearest. Example on x86-64 Linux with GCC, from the repository root in a fresh copy

```sh
cd study
g++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off moments.cpp -o moments
python -I moments_run.py 76 2 10 6
python -I moments_run.py 76 3 10 5
```

The tested build uses the Zig 0.13.0 Clang driver on Windows x86-64. See [build flags, controls, sources and alternative runs](study/README.md). The runners overwrite their matching reports. A passing run must cover all twelve blocks with no unresolved box. Any failure is inconclusive. The nested `study` folder preserves the standalone research package and its original local-run notes. The file `study/check_output.txt` is a structural audit summary. The root [check_output.txt](check_output.txt) is the full reference-verifier result.

OpenAI Codex (GPT-6) assisted with research, numerical optimization, proof development, software, verification and writing. The project formulation, reference control and lower verifier are due to Shuai Meng. Mathematical references and context are linked in the [proof](study/upper.md) and [study notes](study/README.md).

Original text and data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original code is available under [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). External references retain their own terms.
