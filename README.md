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
