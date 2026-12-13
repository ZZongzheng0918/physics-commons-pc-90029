# A continuous unstable mode for PC-90029

The submitted mathematical data would be exactly [lower_input.json](lower_input.json). The original verifier for [revision 2 of #405](https://github.com/OpenRSI-Foundation/physics-commons/issues/405) accepts them. The same witness also passes a separate run with different arithmetic settings in [lower_alt.json](lower_alt.json). Both use Shuai Meng's continuous ODE and root inclusion algorithm. These are not independent software implementations.

## Witness and meaning

For $q(s)=\sum_{j=0}^7a_js^{2j}$, the six strings for $a_2$ through $a_7$ represent exact rationals.

| Coordinate | Exact decimal |
|---|---:|
| $a_2$ | 250.8405436964098079518473 |
| $a_3$ | −1391.125425048233910405117 |
| $a_4$ | 3639.085077416906261922426 |
| $a_5$ | −4981.81904149611408685695 |
| $a_6$ | 3450.331032764788927319004 |
| $a_7$ | −952.257547074800834026236 |

Write $M_j=\int_{-12}^{12}z^2N_{\mathrm{ref}}^2s^{2j}\,dz$ in this section only. The remaining two coefficients are the **exact** solution of
$$
a_0+a_1/3=1-\sum_{j=2}^7 a_j/(2j+1),\qquad
M_0a_0+M_1a_1=M_0-\sum_{j=2}^7a_jM_j .
$$
The first equation follows from the change of variables to $s$. The verifier encloses the determinant $M_1-M_0/3$ near 0.00520833, strictly positive. It gives $a_0\approx1.06648093078481636$ and $a_1\approx-14.63632592155632255$. Rounding either coefficient by hand would change the problem.

Take $k=0.6100042518973436$. The phase speed box has center $0.33098932543456321+0.12071267477188221i$ and coordinate radius $10^{-15}$. The maximum of the admissible growth rates is at least the growth of a single continuous eigenmode. In this case
$$
\Gamma_*\ge k\operatorname{Im}c\ \ge k(0.12071267477188221-10^{-15}) > 0.07363524486874 .
$$
The last inequality uses the exact rational inputs. The outward-rounded lower endpoint in both reports also exceeds the requested value by more than $8.73\times10^{-15}$. The root is certified locally inside the specified rectangle. Nothing here implies global maximality or uniqueness outside it.

| Check | [Primary](lower_validated.json) | [Repeat](lower_recheck.json) |
|---|---:|---:|
| python-flint | 0.8.0 | 0.9.0 |
| Precision in bits | 224 | 256 |
| Taylor order | 30 | 26 |
| Steps | 6144 | 8192 |
| Bernstein intervals | 65,536 | 65,536 |
| Minimum verified envelope slack | $>4.48\cdot10^{-9}$ | $>4.48\cdot10^{-9}$ |
| Krawczyk interior and contraction | pass | pass |
| Continuous growth lower bound | pass | pass |

The [pinned reference](https://gist.github.com/ShuaiMeng0601/15f56257c680cce80f85b9ed1770e44b/237d38dd8801503c04afe820c60d045fd0102f15) contains the proof of the finite-domain moment quadrature, Bernstein check, Taylor/Picard remainder control and complex Krawczyk test in its `PROOF.md`. The inputs, verifier hash and replay commands are in [README.md](README.md).

## How the profile was found

1. Reconstruct the proposer's optimized control from its verification output. Starting there, use $T_4,T_6,\ldots,T_{14}$ in $s$, each corrected by its constant and quadratic terms to satisfy the two moment constraints numerically. These six coordinates avoid large cancellations during the optimization.
2. Eliminate the Dirichlet endpoints in a Numerov discretization. Add a unit diagonal load at the center and solve the tridiagonal system with the corresponding unit source. If $y_0$ is its central value, the scalar equation $1/y_0-1=0$ removes the artificial load. Differentiate this equation using the complex symmetric tridiagonal matrix, with transpose rather than Hermitian transpose. Newton updates track one branch in $c$. The implicit derivative gives the gradient of $k\operatorname{Im}c$.
3. Run SLSQP over the six profile coordinates and $k$, checking the endpoint values and the real stationary points of the polynomial in $s^2$. Use 3000, 8000 and 18000 steps per half domain. [search.py](search.py) is discovery code only. It uses the infinite-domain approximation to $T=\tanh48$ in the numerical shooting step. The reference verifier restores the exact finite-domain definition.
4. The uncontracted candidate has approximate envelope contacts at $s^2\simeq0.22507236,\ 0.75089197,\ 0.98911894$, with $q$ near $1.5,0.5,1.5$ respectively. The estimated growth is 0.0736352450007. In physical terms the stratification increases in two bands on each side of the center and decreases in between. The moments constrain the overall jump and thickness while allowing this redistribution. This describes the witness, without assigning instability mechanisms to other branches.
5. Multiply the free monomial coordinates by the exact decimal 0.99999999 to restore strict slack against rounding. [make_input.py](make_input.py) produces the first wider root box, [candidate.json](candidate.json). Its [validation](result08.json) supplies a Newton correction. Recenter at the displayed rational coordinates and shrink the radius. The final two checks start from scratch, independent of the approximate optimizer.

The gain over the original optimized lower endpoint is exactly 0.00013977942874, about 0.19019%. In particular, the reference lower-bound verifier alone suffices for a strict partial improvement even if the upper proof is still under review.
