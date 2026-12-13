# PC-90029 • How fast can a stratified shear layer grow?

**Research package for expert review · partial improvement · 13 December 2026.** Local working material prepared with OpenAI Codex. No claim of project acceptance or priority.

[Problem and fixed baselines](https://github.com/OpenRSI-Foundation/physics-commons/issues/405) · [Lower certificate](lower.md) · [Uniform upper argument](upper.md) · [Experiment record](log.md)

## Result under review

For the continuous Taylor–Goldstein operator on $[-12,12]$ with the two fixed moments, the degree-14 even profile envelope and the prescribed wavenumber range, the proposed enclosure is

$$
0.07363524486874\le\Gamma_*\le0.076 .
$$

| Comparison | Lower | Upper | Width |
|---|---:|---:|---:|
| [Revision 2](https://github.com/OpenRSI-Foundation/physics-commons/issues/405) | 0.07349546544 | $1/\sqrt{12}$ | 0.21517966915481… |
| [Krutikov, #714](https://github.com/OpenRSI-Foundation/physics-commons/issues/714) | 0.07349546544 | 0.17 | 0.09650453456 |
| This calculation | 0.07363524486874 | 0.076 | **0.00236475513126** |

The exact improvement over the frozen problem is
$$
\Delta W=1/\sqrt{12}-0.07349546544-0.00236475513126
=1/\sqrt{12}-0.07586022057126>0.21281491402 .
$$
The strict comparison follows by squaring positive rationals. This reduces the starting width by about 98.90%, and the width in #714 by about 97.55%. The prescribed complete-answer width is 0.001. The remaining excess is **0.00136475513126**. This comparison concerns the numbers claimed, without assuming that either submission has received expert approval.

The two parts stand separately. The lower witness passes Shuai Meng's original continuous verifier. The upper proof uses a new computational test for **all** admissible profiles and growing branches. It needs analytic and implementation review, including its IEEE 754 assumptions. If the new upper proof is set aside entirely, the verified witness still improves $L_0$ by 0.00013977942874 and can be paired with the original $U_0$.

Physically, the new profile redistributes stratification while keeping the same total buoyancy jump and second moment. The proposed uniform bound would put any admissible growth rate at most about 3.212% above this particular witness. The maximizer and the identity of the most unstable branch remain open.

## Replay from the package

The archive has a `study` directory. Run all commands there. The scripts require Python 3.12 for the tested environment. The upper verifier also needs a C++17 compiler with strict binary64 arithmetic. A quick check of the original reports with the Python standard library is

```sh
python -I audit.py
```

This checks source hashes, the integer coverage summaries, verdicts and exact rational comparisons. It does not regenerate the enclosures. Run it **before** replaying, since the parallel runners regenerate their corresponding reports. Use an unpacked copy for new runs.

### 1. Lower bound

[Shuai Meng's pinned gist](https://gist.github.com/ShuaiMeng0601/15f56257c680cce80f85b9ed1770e44b/237d38dd8801503c04afe820c60d045fd0102f15) supplies the reference code. The extraction script reads the public gist API with `--download`, or accepts a local copy of the API JSON as its argument. It checks the pinned manifest SHA-256 and all 25 listed files before creating a minimal subset in `../reference`. The verifier SHA-256 is `e66b72112e03346d80d9b9a052fb8fea1d5228e97663159347326d6f595cb15a`. Third-party code and binaries are excluded from this archive.

In a clean environment with Python 3.12 and python-flint 0.8.0 run

```sh
python -I reference.py --download
python -m pip install -r ../reference/requirements.txt
python -I ../reference/validated_tg.py lower_input.json --output replay_lower.json
```

Compare with [lower_validated.json](lower_validated.json). In a second environment with python-flint 0.9.0 repeat using

```sh
python -I ../reference/validated_tg.py lower_alt.json --output replay_alt.json
```

Check `certified`, `lower_bound_verified`, `krawczyk_interior`, `contraction` and the envelope verdict. See [lower_recheck.json](lower_recheck.json). The optional numerical discovery scripts use NumPy 2.3.5 and SciPy 1.18.1. Run `python -I search.py` then `python -I make_input.py` only in a scratch copy. They write `estimate.json` and the preliminary `candidate.json`. Final validation takes the frozen JSON inputs directly.

### 2. Upper bound

The most direct reproduction builds [moments.cpp](moments.cpp) from this package. The two checked runs used Windows x86-64 and the Zig 0.13.0 Clang driver. With `zig` on PATH the tested build flags are

```sh
zig cc -x c++ -std=c++17 -ffp-contract=off -fno-fast-math -fno-exceptions -fno-rtti -O3 -c moments.cpp -o moments.o
zig cc moments.o -o moments.exe
python -I moments_run.py 76 2 10 6
python -I moments_run.py 76 3 10 5
```

On a Unix-like x86-64 system an alternative build command to try is

```sh
g++ -std=c++17 -O3 -ffp-contract=off -fno-fast-math moments.cpp -o moments
```

Run the same Python commands. The final argument is the worker count. A serial reproduction without Python uses `./moments 76 2 1 13 10` and `./moments 76 3 1 13 10`. The arguments specify growth in thousandths, spatial level, first block, exclusive last block and subdivision depth limit. A full replay must exit zero with `VERIFIED` and complete blocks 1 through 12. Fresh builds can have different leaf counts. A nonzero exit or an unresolved box is inconclusive. The two spatial levels use the same method and are not independent audits.

The simpler controls use identical compiler flags, replacing the source, object and executable basenames by `prefix` or `contour`. Their replay commands are

```sh
python -I prefix_run.py 77 2 10 4
python -I prefix_run.py 78 2 10 5
python -I contour_run.py 80 2 10 6
python -I contour_run.py 80 3 10 6
```

See [the proof and report table](upper.md) for which estimates apply in each run. The JSON files record the argument vectors, source hashes, block summaries and exit codes. Rebuild from source before running. The launcher records the current source digest and does not identify the binary's provenance.

## Credit and scope

The formulation, starting control, verifier and its proof are due to Shuai Meng. Maksim Krutikov's [#714](https://github.com/OpenRSI-Foundation/physics-commons/issues/714) is the external comparison. The present candidate was obtained by restarting from the proposer's control. The upper argument applies two inward Riccati equations, a contour homotopy, a common real profile and projected integral estimates. No physical branch classification is assumed. The result concerns this finite family of stratification profiles and the exact finite channel in #405. It does not bound arbitrary stratified shear layers.

Relevant context is provided by [Hirota and Morrison](https://arxiv.org/abs/1512.00963) and [Olsthoorn, Kaminski and Robb](https://arxiv.org/abs/2208.01821). Neither paper is used as an authority for the numerical enclosure above.
