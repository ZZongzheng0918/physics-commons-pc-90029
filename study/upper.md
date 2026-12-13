# A profile-uniform contour exclusion for PC-90029

Computational proof for independent review · 13 December 2026

The setting, sign convention and starting bounds are from [Shuai Meng's revision 2](https://github.com/OpenRSI-Foundation/physics-commons/issues/405). We construct a certificate on a line in the complex phase-speed plane. This avoids any assumption on the number, symmetry type or physical label of growing modes. We use continuous differential equations throughout. The only finite-dimensional linear programs in this proof select test functionals, and every functional is checked by interval arithmetic.

## 1. Claim and contour

Put $U(z)=\tanh z$, $N(z)=\tfrac12\operatorname{sech}^2(4z)$, $T=\tanh 48$ and $s(z)=\tanh(4z)/T$. Here $N$ denotes the **reference squared** buoyancy frequency. Write $q=1+f$, with $f$ even of degree at most 14, $|f|\le1/2$ on $[-1,1]$ and
$$
\int_0^{12} N(z) f(s(z))\,dz = \int_0^{12} z^2 N(z) f(s(z))\,dz = 0 .
$$
These are the two constraints on the full interval, halved by symmetry. For $k\in[3/20,4/5]$ consider the Dirichlet problem
$$
w''=Vw,\quad V=k^2+\frac{U''}{U-c}-\frac{N(1+f)}{(U-c)^2},\qquad w(-12)=w(12)=0 ,
$$
with $c=a+ib$, $b>0$, and $f$ evaluated at $s(z)$. Under the stated time dependence the growth rate is $kb$.

**Claim subject to the reproducible arithmetic checks below.** Every growing eigenvalue satisfies $kb<\sigma_0$, hence $\Gamma_*\le\sigma_0$, where $\sigma_0=19/250=0.076$. The proof covers continuously varying $q,k,c$.

Let $g=w/(U-c)$. Integration of $((U-c)^2g')'-k^2(U-c)^2g+N(1+f)g=0$ against $\bar g$ gives
$$
\int (U-c)^2 D\,dz=\int N(1+f)|g|^2\,dz,\qquad D=|g'|^2+k^2|g|^2 .
$$
First take imaginary parts, so $\int U D=a\int D$. The real part then gives $(a^2+b^2)\int D\le\int U^2D<\int D$. In particular all growing roots have $|c|<1$.

For each reported threshold (all at least 0.076), the proof excludes roots on **just the line** $c=a+i\sigma_0/k$, for every $a\in[0,1]$ and every $k\in[1/16,13/16]$. The other sign of $a$ follows by reflection and complex conjugation. Fix any admissible profile. The shooting function at $12$ from $w(-12)=0,w'(-12)=1$ is holomorphic for $\operatorname{Im}c>0$ and continuous in $k$, by uniform Picard iteration on compact subsets of that region. Its zeros are exactly the eigenvalues. Apply the argument principle in the rectangle with real sides at $\pm 1$, bottom at $\sigma_0/k$ and top at 3. No boundary zero is possible by the line exclusion and the disk estimate. The number of zeros, with multiplicity, is constant by continuity of the winding number. At $k=1/16$ the rectangle is above the disk. This proves the claim for all requested $k$. The contour never reaches the real critical layer, and no enumeration of eigenvalue branches is needed.

## 2. The two logarithmic derivatives

Use a local coordinate $z$ on each side starting at 12 and decreasing inward. On the right this is the original coordinate. On the left reflect the physical coordinate and conjugate the solution, so the same differential equation applies with $a$ replaced by $-a$. Use time $t=12-z$ and denote the inward logarithmic derivative by $r=w_t/w$. Until a zero of the inward solution,
$$
\dot r=V-r^2 .
$$
At the physical matching plane $z=m$ integrate to $m$ on the right and to $-m$ on the reflected left. A necessary matching condition is
$$
r_+(m)+\overline{r_-(-m)}=0 .
$$
Our enclosures prove there is no zero of either solution up to its match, and exclude this equality. A bounded logarithmic derivative precludes a zero by integration, or by uniqueness of the ODE at a simultaneous zero of $w,w_t$.

In the elementary variant `contour.cpp` the verifier takes $m=9/64$ if the box center passes the two binary64 comparisons $0.17<a_0<0.65$, and $m=0$ otherwise. In this positive-center region `prefix.cpp` can additionally try $m=15/64$, and `moments.cpp` can use $m=1/4$. These alternatives are available on selected small boxes and the final decision for each box uses a **single** common plane for both solutions. The plane can differ between parameter boxes because matching is a necessary condition at every interior plane where the two solutions do not vanish.

For $8\le z<12$ compare with the free logarithmic derivative $r_F=k\coth(kt)$. Their difference tends to zero as $t\downarrow0$ by the Dirichlet expansion $w(t)=t+O(t^3)$. Here $|U-c|\ge 0.075/(13/16)>0.092$, $|U''|\le8e^{-2z}$ and $N\le2e^{-8z}$. Thus $\int_8^{12}|V-k^2|\,dz<5\cdot10^{-6}$ using $e^{-16}<1.126\cdot10^{-7}$. These numerical exponential bounds follow for example from summing the first 41 terms of the series for $e^{16}$. In the difference equation the linear integrating factor has magnitude at most one. A first exit at $10^{-5}$ is impossible because $5\cdot10^{-6}+4\cdot 10^{-10}<10^{-5}$. Finally $k\coth(4k)$ has derivative in $[0,1]$, using $\sinh x\cosh x\ge x$ and $(1-e^{-2x})/2\le x$. The initial radius at $z=8$ therefore includes the wavenumber half-width, $10^{-5}$, and the enclosure error for the nominal free value.

## 3. Parameter and spatial enclosures

The following details specify the inequalities checked in **shoot**. A parameter rectangle is centered at $(a_0,k_0)$ with half-widths $(d_a,d_k)$. Let $c_0=a_0+i\sigma_0/k_0$. On the reflected side negate $a_0$. On one inward step of length $h$, put $D_0=U-c_0$, $C=U''$, and let $d$ be a positive lower bound on $|D_0|$ on the entire step. Define
$$
\delta=\sqrt{d_a^2+(\sigma_0d_k/(k_0(k_0-d_k)))^2},\qquad
T_0=1/d,\quad J=1/(d-\delta).
$$
The step requires $d>\delta$. Let $S,C_*,N_*$ bound $1-U^2,|C|,N$ above on the step. With $V_0=k_0^2+C/D_0-N/D_0^2$, we retain a separate first-order term in the **same profile function** for both sides:
$$
V=V_0-N f/D_0^2+P_e,\quad
|P_e|\le d_k(2k_0+d_k)+\delta T_0 J(C_*+\tfrac32N_*(T_0+J))=P_* .
$$
This follows by subtracting reciprocals and using $|1+f|\le3/2$. In particular all profile-parameter cross terms are included.

Use the normalized coordinate $x=(z_{\rm start}-z)/h\in[0,1]$. Write $v_j$ for the first three Taylor coefficients of $V_0$ in unscaled inward distance, starting with $v_0$. The code obtains these by the product rule and the reciprocal recurrence. For clarity, with $u=U$, $v=\tanh(4z)$ and $s_0=1-u^2$, the order-one and order-two coefficients of $u,C,N$ are
$$
(-s_0,-u s_0),\quad (2s_0(1-3u^2),4u s_0(2-3u^2)),\quad (8vN,16(3v^2-1)N).
$$
Here a normalized derivative of order $j$ means the derivative divided by $j!$. Their third normalized derivatives are bounded in magnitude by $S,3S,128N_*$ respectively. For $C$ use $-(4/3)s_0(2-15u^2+15u^4)$ and for $N$ use $(256v^3-512v/3)N$. For $D_0^{-1}$ define $T_j=T_0 S\sum_{i=0}^{j-1}T_i$ through order three, bounding the normalized derivatives by the reciprocal rule. A bound on the third normalized derivative of $V_0$ is
$$
V_3=3ST_0+8ST_1+4ST_2+C_*T_3+
 N_*[128T_0^2+64T_0T_1+8(2T_0T_2+T_1^2)+2(T_0T_3+T_1T_2)] .
$$
These bounds apply at each real point, so Taylor's integral remainder suffices.

Use a cubic $p(x)=p_0+p_1x+p_2x^2+p_3x^3$. The representative coefficients are exact doubles chosen near the following interval values, using previously chosen representatives on the right:
$$
a_1=h(v_0-p_0^2),\quad
a_2=h(hv_1-2p_0p_1)/2,\quad
a_3=h(h^2v_2-2p_0p_2-p_1^2)/3 .
$$
The defect $|h(V_0-p^2)-p_x|$ is bounded by
$$
\epsilon=\sum_{j=1}^3j|a_j-p_j|+h^4V_3+
 h\sum_{0\le i,j\le3,\ i+j\ge3}|p_i p_j| .
$$
The double sum is ordered. When choosing the next representative $p_0$ the code charges the full end discrepancy to both radii below.

## 4. First variation and a rigorous remainder

Set $e=r-p$. Let $\ell$ start at zero at $z=8$ and solve $\dot\ell=-2p\ell-N f/D_0^2$ in inward distance with no jumps. Then $e$ has linear coefficient $-2p$, forcing bounded in step units by $\epsilon+hP_*+hN_*T_0^2/2$, and an additional term $-he^2$. The difference $e-\ell$ has the same linear coefficient, forcing bounded by $\epsilon+hP_*$ and the same quadratic term $-he^2$. No asymptotic truncation is made.

Let $Y,E$ bound $|e|, |e-\ell|$ at the start of a step. Put
$$
G=\max(0,2h(-\operatorname{Re}p_0+\sum_{i=1}^3|\operatorname{Re}p_i|)),\quad
A=Y+\epsilon+hP_*+hN_*T_0^2/2.
$$
If $1-G-2hA>1/2$, then $|e|\le B=A/(1-G-2hA)$ throughout the step. Indeed, while $|e|\le2A$ the upper derivative of $|e|$ in step units is bounded by the forcing plus $(G+2hA)|e|$. Taking the supremum in this integral inequality yields $B<2A$, closing the first-exit argument.

Put $D_j=\exp(-2h\int_0^1p(x)dx)$ on step $j$. All partial propagator magnitudes are bounded by $L=1/(1-G)$, since $e^G\le L$. With $\eta$ the representative change at the end, valid next radii are
$$
\begin{aligned}
Y'&=|D_j|Y+L(\epsilon+hP_*+hN_*T_0^2/2+hB^2)+\eta,\\
E'&=|D_j|E+L(\epsilon+hP_*+hB^2)+\eta.
\end{aligned}
$$
This calculation also proves existence up to the next knot. For some boxes the magnitude of the computed sum of terminal representatives already exceeds $Y_++Y_-$. They need no additional test.

## 5. Transported complex weights

On either side let $D(t)$ be the exact linear propagator from time $t$ to its final matching point, computed at knots by multiplying step factors in reverse order. Put $K=-D/D_0^2$. Then $\ell$ at the matching plane is the integral of $K N f$ along the inward path from 8. The two paths meet at a common physical point. The kernel of their sum is obtained by conjugating the reflected contribution. At the join both propagators are one and the physical coefficients agree, so the coefficient is continuous there.

After folding by evenness, write $H(z)$ for the sum of the physical kernels at $z$ and $-z$ on $[0,8]$. For $z>m$ this adds the right kernel and the conjugated reflected one. For $0<z<m$ both terms come from the reflected path. At zero use the two identical limits. In **backward**, the index of a negative knot $j$ after reflection is $2n-j$, and that of a negative cell is $2n-1-j$, with $n$ the index of zero. The knot at the matching point is taken only once before folding. These rules also specify the $m=0$ case, where both one-sided limits are added at zero.

Let $v$ be the sum of the final representatives, with the reflected one conjugated. The actual matching sum is contained in
$$
v+\int_0^8 H(z)N(z)f(s(z))\,dz +\{u\in\mathbb C:|u|\le E_++E_-\}.
$$
Bounds at each knot are interval enclosures. Here is the interpolation error used between knots. With $P=\sum |p_i|$, $P_1=\sum i|p_i|/h$, and $D_{\rm end}$ the propagator from the inward end of the cell to the match, we use
$$
|K''|\le |D_{\rm end}| L T_0^2
  (2P_1+4P^2+8PST_0+4ST_0+6S^2T_0^2).
$$
Indeed $\dot D=2pD$, $|\dot U|\le S$ and $|\ddot U|\le2S$. Differentiating the product twice gives the displayed bound. The error of a straight chord in the physical coordinate is at most $h^2\sup|K''|/8$, by integrating the scalar Dirichlet Green kernel, which also works for complex values. Add the two reflected errors to obtain $\epsilon_j^H$ for $H$.

### Optional radius refinement in the polynomial region

For the final certificate, **tighten** may reduce $E$ by using the fact that $f$ is real. It operates on each side before folding. The magnitude of any complex number is bounded by $1/0.98$ times the maximum absolute projection on the eight vectors in the program. They approximate $(\cos(i\pi/8),\sin(i\pi/8))$, $0\le i<8$, within $10^{-5}$ by the half-angle formulas. The nearest line therefore gives at least $\cos(\pi/16)-10^{-5}>0.98$, and each vector has length below $1.001$.

At knot $j$, $D(t_j)\ell(t_j)$ is the integral of $KNf$ over the path **up to** that knot. For each of these eight directions accumulate a bound on its absolute projection. A cell contributes at most
$$
\frac{hN_*}{2}\left(\frac{|d\cdot K_{\rm left}|+|d\cdot K_{\rm right}|}{2}
 +1.001\,\epsilon_j^K\right).
$$
Here the dot is the real planar scalar product, and $\epsilon_j^K$ is the single-path interpolation error above. This follows from convexity of absolute value on a chord. Divide the maximum accumulated bound by $0.98$ and a positive lower bound on $|D(t_j)|$ to bound $|\ell(t_j)|$. Rerun the radius recurrence with $Y$ at each knot replaced by the smaller of the old bound and this new bound plus the current $E$. This is valid inductively from the initial values. If division or the improved recurrence is unavailable the previous valid bound is retained. The enclosure for the linear term remains unchanged.

## 6. Two ways to separate the terminal sum from zero

All directions $d=(d_1,d_2)$ and all auxiliary coefficients below are chosen heuristically as binary floating-point numbers. They are subsequently treated as exact test data. After the direct test, these routines accept a box only by establishing a strictly positive lower bound for the projection of the matching sum. Denote $E=E_++E_-$.

### 6.1. Two moment multipliers without using polynomial degree

For arbitrary real $A,B$, subtract $A+Bz^2$ from $d\cdot H$ inside the integral. The two known moments cancel these terms on $[0,12]$. Since $\int_8^{12}N\,dz\le e^{-64}/4$, the omitted contribution is bounded by $10^{-26}(|A|+144|B|)$. Write $h_j(z)=d\cdot H(z)-A-Bz^2$. A sufficient inequality, checked in **proof**, is
$$
d\cdot v > |d|E +10^{-26}(|A|+144|B|)
+\sum_j \frac{hN_*}{2}\left(
\frac{|h_j(z_j)|+|h_j(z_{j+1})|}{2}+|d|\epsilon_j^H+\frac{h^2}{4}|B|\right).
$$
The final term accounts for interpolating the quadratic. The function **choose** proposes directions and two multipliers. Failure to find good multipliers leads to a different test or subdivision.

### 6.2. Using the degree constraint

With Legendre polynomials normalized by $P_n(1)=1$ put
$$
M_n=\int_0^{12}z^2N(z)P_n(s(z))\,dz,\qquad
\phi_j=P_{2j}-(M_{2j}/M_2)P_2,\quad j=2,\ldots,7 .
$$
Since $N\,dz=T\,ds/8$, the first moment condition removes the constant Legendre coefficient. The second eliminates the coefficient of $P_2$. Thus $f=\sum_{j=2}^7 b_j\phi_j$ with $|b_j|\le\sqrt{4j+1}/2<3$ by orthogonality and Cauchy–Schwarz on $[0,1]$.

For even $2\le n\le14$ the enclosure used in **polynomials** is
$$
\left|M_n-\frac{H_n}{64n(n+1)}\right|\le 10^{-28},\qquad H_n=\sum_{j=1}^n1/j .
$$
To verify this first integrate over the half-line with $\tanh(4z)$ instead of $s$. The substitution $x=\tanh(4z)$ gives $1/128$ times $\int_0^1\operatorname{atanh}^2(x)P_n(x)\,dx$. By the Legendre differential equation and integration by parts,
$$
 n(n+1)\int_0^1\operatorname{atanh}^2(x)P_n(x)\,dx
 =2\int_0^1 \operatorname{atanh}(x)P_n'(x)\,dx.
$$
Similarly, $\int_0^1\operatorname{atanh}(x)P_m(x)\,dx=1/[m(m+1)]$ for odd $m$. Boundary terms vanish since $(1-x^2)\operatorname{atanh}^2 x\to0$. Expand $P_n'$ as the sum of $(2m+1)P_m$ for odd $m<n$. The sum of $(2m+1)/[m(m+1)]$ is $H_n$. The tail past 12 is bounded by $\int_{12}^\infty 2z^2e^{-8z}dz<10^{-38}$. On the finite interval $|s-\tanh(4z)|\le1-T<5\cdot10^{-42}$. Using $|P_m|\le1$ on $[-1,1]$, the derivative expansion bounds $|P_n'|\le105$. These errors fit well inside the stated padding. The elementary estimates on $e^{-64}$ and $e^{-96}$ also follow by raising the bound on $e^{-16}$ to powers. See [DLMF definitions](https://dlmf.nist.gov/18.3), [differential equation](https://dlmf.nist.gov/14.2), [derivative identities](https://dlmf.nist.gov/18.9) and [inequalities](https://dlmf.nist.gov/18.14).

Now interpolate the knot values of $H$ **linearly in $s$** to obtain $\widetilde H$. The additional error on a cell is at most
$$
\frac{h}{1-8h}|H(z_{j+1})-H(z_j)|.
$$
Indeed $|s''|\le8s'$ and $\max s'/\min s'\le e^{8h}\le1/(1-8h)$. Apply the chord error bound to $s$ itself and divide by the change of $s$ across the cell, at least $h\min s'$. Let $E'$ be $E$ plus the sum over cells of $hN_*/2$ times the combined interpolation error.

The six complex integrals $C_j=\int_0^8N\widetilde H\phi_j\,dz$ are enclosed by exact polynomial formulas in interval arithmetic. On each cell put $s=\alpha+\beta t$, $0\le t\le1$, with $\beta<0$ in the chosen order. The positive measure factor is $-\beta T/8$. Expand each Legendre polynomial by its three-term recurrence. For the monomial $t^m$ the two weights multiplying the left and right knot values are $1/[(m+1)(m+2)]$ and $1/(m+2)$. This explains the array **quad**. There is no floating quadrature assumption.

For any real numbers $\lambda_i$ and points $s_i\in[0,1]$ we have
$$
\left|\sum_j b_j (d\cdot C_j)\right|
\le \tfrac12\sum_i|\lambda_i|+3\sum_j\left|d\cdot C_j-\sum_i\lambda_i\phi_j(s_i)\right|.
$$
This follows by inserting $\sum_i\lambda_i f(s_i)$ and using the uniform envelope. **polynomial** checks that $d\cdot v$ exceeds the right side plus $|d|(E'+10^{-26})$. The simplex routine only proposes multipliers. Extra artificial columns are discarded and **all six** residuals are charged in the verified inequality. No exact equality, convergence of a linear program, or sampling assumption on $f$ is needed.

### 6.3. Additional control of the nonlinear remainder by the two moments

The programs `prefix.cpp` and `moments.cpp` also use the following consequence of §6.2 in the recurrence of §5. It applies to a *single inward path*, before the final two paths are combined. For the prefix ending at a knot $t_i$, write
$$
D(t_i)\ell(t_i)=\sum_{j=2}^7 b_j Z_j + \epsilon,\quad
Z_j=\int_0^{t_i}\widetilde K(t)\,N(t)\phi_j(s(t))\,dt,\quad |\epsilon|\le R_i .
$$
Here time is measured from the start of the numerical part at local $z=8$. Tildes mean interpolation on each cell as in §6.2, now for $K$, and $R_i$ sums the same two interpolation error bounds multiplied by $hN_*/2$. In the code `outer` and `inner` are the two weights before adding neighboring cells into `quad`. When the local coordinate becomes negative, evaluate the even polynomials at $|s|$ and swap the two weights of the reflected cell. Complex coefficients in this calculation belong to the local solution. The norm bound is invariant under conjugation.

Put $r_j=M_{2j}/M_2$ and write $b_1=-\sum_{j=2}^7r_jb_j$ for the Legendre coefficient of $P_2$. By orthogonality and the real envelope,
$$
\frac{b_1^2}{5}+\sum_{j=2}^7\frac{b_j^2}{4j+1}
=\int_0^1 f(s)^2ds\le 1/4 .
$$
For **any complex** $z_*$, put $u_1=-z_*$ and $u_j=Z_j-r_j z_*$ for $2\le j\le7$. Then $\sum_{j=1}^7b_j u_j=\sum_{j=2}^7b_j Z_j$. The sign on $u_1$ is immaterial in the next two sums. Set
$$
A=\sum_{j=1}^7(4j+1)|u_j|^2,\qquad B=\sum_{j=1}^7(4j+1)u_j^2 .
$$
For any direction $\theta$, Cauchy–Schwarz bounds the squared real projection by $(A+\operatorname{Re}(e^{-2i\theta}B))/8$. Maximizing over directions gives a disk radius $\tfrac12\sqrt{(A+|B|)/2}$. In `prefix_disk` the choice
$$
z_*=\frac{\sum_{j=2}^7(4j+1)r_jZ_j}{5+\sum_{j=2}^7(4j+1)r_j^2}
$$
minimizes $A$ and is evaluated with intervals. Add $R_i$ to get a bound for the exact prefix. This estimate can be intersected with the eight-direction estimate of §5.

### 6.4. Additional prefix projections in `moments.cpp`

At selected knots, `lpDisk` applies the last inequality of §6.2 to the complex $Z_j$ above in each of the eight directions in §5. The largest absolute projection bound, divided by $0.98$, bounds the norm of the interpolated prefix. Add $R_i$ for the exact prefix. Reusing a bound for the exact prefix at the next knot costs at most
$$
\frac{hN_*}{2}\left(\frac{|K_{\rm left}|+|K_{\rm right}|}{2}+\epsilon_j^K\right)
$$
by the chord argument in §5. This bound is added only when an earlier prefix bound is available. The first bound in `bridge` is initialized directly from §6.3. Thereafter it advances through **every** remaining cell on that path, even when the division to recover $|\ell(t_i)|$ cannot be made. The proof takes the smallest of valid upper bounds. The exact nonlinear remainder is still estimated by §4, using these improved input radii.


## 7. Implementation and replay

Each C++ file below regenerates and verifies its own certificate. The complete tree is regenerated from the integer arguments, with no stored list of accepted cells to trust. Use the target in the table multiplied by 1000, the indicated spatial level, wavenumber block indices 1 through 12, and recursion limit 10. The integer target is divided by 1000 using interval arithmetic.

* Each initial box is $[i/32,(i+1)/32]\times[b/16,(b+1)/16]$ in $(a,k)$, for $0\le i<32$ and $1\le b\le12$. Each subdivided box has four closed children obtained by bisecting both coordinates. All centers and widths are exact binary fractions. Any unresolved leaf at the depth limit fails the run. The program additionally checks the sum of $4^{10-\text{depth}}$ over accepted leaves against the number of initial boxes times $4^{10}$. A process handles one block in the parallel replay. A successful batch has all twelve processes exit with verified coverage.
* From 8 down to 3 the step is $1/16$, from 3 to 1 it is $1/64$, and from 1 to zero and on to $-9/64$ (or $-1/4$ for the two variants) it is $1/128$, all divided by $2^{\text{level}}$. Every spatial endpoint, $h$, $h^2$, $h^3$ and squared knot used outside interval arithmetic is dyadic and exactly representable. The positive and negative paths together always use twice the number of steps from 8 to zero. Partial path failures lead to subdivision.
* The required arithmetic is IEEE 754 binary64 round-to-nearest with gradual underflow, correctly rounded basic operations and square root, no excess precision, no reassociation and no FMA contraction. Interval endpoints from elementary operations are widened by subtracting or adding $|x|2^{-50}+10^{-280}$ to the rounded value $x$. For normal-sized results the relative rounding error of the original operation and the final enlargement is bounded by $2^{-53}$ each. The enlargement is at least eight such units before its own rounding, leaving slack. Near zero the absolute floor dominates subnormal rounding. This argument presumes finite arithmetic without overflow. Endpoints of products are selected by monotonicity of rounding, with zero included explicitly for squares that straddle it. Reciprocals require strictly positive lower endpoints. Absolute maxima, complex conjugation and sign changes are exact. Products by dyadic powers of two outside interval operations are exact at the scales used, and decimal pads are chosen with slack. The small initial tail pad is also widened when added. Strict positive, finite final separation is required in `visit`.
* For $0\le x\le64$, `em` calculates $e^{-x}$ by the degree-16 Taylor polynomial at $-x/128$ padded by $5\cdot10^{-20}$, then seven interval squarings. The Taylor error is at most $2^{-17}/17!$. This supplies the hyperbolic tangents and the wall comparison. $T$ is enclosed by $[\operatorname{lo}(1),1]$. For the complex exponential in `cis_exp` the argument norm is checked below $1/2$. The degree-11 polynomial has tail at most $2/(2^{12}12!)<1.1\cdot10^{-12}$, added in both coordinates. No transcendental library function other than square root is needed for an enclosure. Trigonometric functions choose directions or clamped points in $[0,1]$. Their results are simply candidate real numbers.
* `direct` is the disk test of §4. `dual` and `rotated` use §6.1. `polynomial` uses §6.2, with the optional §5 and §6.3–6.4 refinements as applicable. Failed heuristic screens only cause additional subdivision. The minimum column below is a rounded diagnostic lower separation in a local matching test. It need not be comparable across tests and is **not** an error bar on $\Gamma_*$.


| Verifier and report | $\sigma_0$ | Steps from 8 to 0 | Accepted leaves | Max depth | Recorded minimum (rounded) |
|---|---:|---:|---:|---:|---:|
| [moments-76-2.json](moments-76-2.json) | 0.076 | 1344 | 25,476 | 7 | 4.41441e-7 |
| [moments-76-3.json](moments-76-3.json) | 0.076 | 2688 | 24,075 | 7 | 8.94054e-7 |
| [prefix-77-2.json](prefix-77-2.json) | 0.077 | 1344 | 35,655 | 7 | 6.74287e-6 |
| [prefix-78-2.json](prefix-78-2.json) | 0.078 | 1344 | 14,925 | 6 | 1.56214e-5 |
| [contour-80-2.json](contour-80-2.json) | 0.080 | 1344 | 25,197 | 7 | 8.46916e-7 |
| [contour-80-3.json](contour-80-3.json) | 0.080 | 2688 | 21,162 | 7 | 1.32387e-6 |

In `contour.cpp` only the refinements through §6.2 are used. The `prefix.cpp` checks also use §6.3. The strongest checks in `moments.cpp` additionally use §6.4. Each row is a full cover. The minimum diagnostic in the table can vary under recompilation. Complete coverage and strict positive separation are the acceptance tests. The build, invocations and lower-bound witness are in [README.md](README.md). Source digests in the reports are checked by [audit.py](audit.py).

The two spatial meshes are consistency checks with a shared analytic argument and implementation. The weaker runs reuse much of the same code. An independent review should examine the Riccati remainder, direction estimates, reflection through zero, interval arithmetic assumptions and binary builds. All arithmetic estimates here refer to the specified source and runs. There is no claim that a symbolic proof assistant has formalized them.
