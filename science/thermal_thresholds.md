# The weak-interference thermal boundary

The [four-level Davies model](model.md) keeps the entire population generator fixed as the bath-path interference $`\eta`$ changes. At infinite temperature every positive interference opens a PPT-entangled time interval. At positive inverse temperature $`\beta`$, weak enough interference keeps the PPT and entanglement-breaking (EB) times equal. In the undetuned model the separation starts along the local curve

```math
\beta_c(\eta)=0.670520761360\ldots\,\eta+O(\eta^2).
```

For sufficiently small positive $`\eta`$ and nonnegative $`\beta`$ there is an interval precisely for $`\beta\lt\beta_c(\eta)`$. The analysis determines both onset times. Inverse temperature and time are dimensionless as in [the model](model.md#conventions-and-scales).

## Filtered Choi entries

Write $`P=\exp(tQ_\beta)`$ for the population matrix, $`\Gamma_i=-(Q_\beta)_{ii}`$ for the escape rates, and $`J`$ for the normalized Choi state. Apply the invertible local filter

```math
R=(e^{-\beta H/4}\otimes e^{+\beta H/4})(4J)
  (e^{-\beta H/4}\otimes e^{+\beta H/4}).
```

This congruence preserves separability and positivity of the partial transpose in both directions. The basis populations of $`R`$ are the entries of the symmetric population matrix $`P^s=e^{+\beta H/2}P e^{-\beta H/2}`$. Let $`c_{ij}=R_{ii,jj}`$ for $`i\ne j`$ and define $`g_{ij}=P^s_{ij}-c_{ij}`$. The aligned entries $`c_{ij}`$ are real positive return amplitudes. Aside from adjoints, the only other off-diagonal entries are

```math
R_{03,12}=R_{30,21}=A,\qquad
R_{01,32}=R_{10,23}=-B.
```

The filter cancels the unequal thermal factors in the forward and reverse transfers. In the ordered coherence bases $`(F_{01},F_{32})`$ and $`(F_{03},F_{12})`$ the resulting real symmetric blocks have off-diagonal generator terms $`+2\eta`$ and $`-2\eta`$, respectively. Both have diagonal mean $`-\bar a`$ with $`\bar a=2+\sum_i\Gamma_i/4`$. The half-differences in damping are

```math
v_A=(\Gamma_0+\Gamma_1-\Gamma_2-\Gamma_3)/4,\qquad
v_B=(\Gamma_0+\Gamma_3-\Gamma_1-\Gamma_2)/4.
```

With $`d_X=\sqrt{v_X^2+4\eta^2}`$ the transfer magnitudes are $`A=2\eta e^{-\bar a t}\sinh(td_A)/d_A`$ and $`B=2\eta e^{-\bar a t}\sinh(td_B)/d_B`$. The quotient is $`t`$ at a zero denominator. The $`c_{ij}`$ are diagonal entries of the block exponentials or single-coherence decays in the two unaffected pairs.

The partial transpose has four two-dimensional blocks on $`\{|ij\rangle,|ji\rangle\}`$ for $`ij=01,03,12,23`$, with smaller eigenvalues $`g_{ij}`$. Transfer acts in the separate energy-sum-zero block on $`\{|02\rangle,|20\rangle,|13\rangle,|31\rangle\}`$. This block and all singleton blocks have a strict positive margin at $`(\beta,\eta,t)=(0,0,t_0)`$, where $`t_0`$ is defined below. This follows from the [infinite-temperature spectrum](exact_thresholds.md#2-exact-ppt-criterion) or from $`g_{02}=g_{13}=(1+e^{-8t_0}-6e^{-12t_0})/4\gt0`$ and positive populations. Thus the four inequalities $`g_{ij}\ge0`$ characterize PPT near that point.

## Thermal splitting of the PPT onset

Let $`t_0`$ solve $`e^{-8t_0}+4e^{-10t_0}=1`$, and set

```math
a=e^{-10t_0},\qquad D=2e^{-8t_0}+10a,\qquad
I(t)=\frac{1-3e^{-8t}+2e^{-12t}}{48},\qquad
L=3\big[t_0 a-2I(t_0)\big].
```

The four cross-pair slacks have time derivative $`D\gt0`$ at $`(0,0,t_0)`$. Their inverse-temperature derivatives are $`(E_i+E_j)L`$, with $`E=(4,2,-4,-2)`$. Differentiating the rates gives $`\Gamma'_i(0)=6E_i`$. The generator of $`P^s`$ has constant off-diagonal rates and diagonal derivative $`-6\mathrm{diag}(E)`$. Duhamel's formula on a cross pair yields $`-6(E_i+E_j)I(t)`$, where

```math
I(t)=\int_0^t e^{-12(t-s)}\frac{1-e^{-8s}}4\,ds.
```

The factor $`e^{-12(t-s)}`$ is the decay of a difference vector within either $`\{0,2\}`$ or $`\{1,3\}`$. The return amplitude at $`\eta=0`$ has temperature derivative $`-3(E_i+E_j)t e^{-10t}`$. Subtraction gives the splitting. At $`t_0`$ we have $`I(t_0)\le a(1-e^{-12t_0})/12`$ and $`t_0\gt1/6`$, so $`L\gt0`$. The latter bound follows from $`e^{4/3}\lt4`$ and $`e^{5/3}\lt16/3`$ at $`t=1/6`$.

The differences $`g_{ij}-g_{23}`$ vanish at $`\beta=0`$ for every $`\eta`$. Dividing by $`\beta`$ and extending analytically gives limiting coefficients $`12L,8L,4L`$ for $`ij=01,03,12`$. Hence $`23`$ is uniquely tight at PPT onset for small positive $`\beta`$. The first PPT time $`t_P`$ solves $`g_{23}=0`$, with all four cross pairs tied when $`\beta=0`$. Composition by subsequent channels preserves PPT, so the local crossing determines the full semigroup's first PPT time.

Just below this time the negative eigenvector in the $`23`$ block has Schmidt rank two. Projection onto levels $`2,3`$ on both parties gives a distillable two-qubit state. Further evolution can simulate such a pre-onset channel from any earlier one. The [adaptive PPT obstruction](operational_meaning.md#2-zero-capacity-after-ppt-onset-including-adaptive-protocols) applies from the onset onward. Thus $`t_P`$ is also the exact boundary for positive two-way-assisted quantum capacity in this local regime.

## Exact separability near the onset

A PPT slice in this neighborhood is entanglement breaking precisely when

```math
A+B\le \sqrt{g_{03}g_{12}}+\sqrt{g_{01}g_{23}} .
```

### Necessity from product-vector minors

If $`R`$ is separable, write its partial transpose as a sum of projectors on product vectors $`x\otimes z`$, absorbing weights into the vectors. Put $`D_{ij}=x_i z_j-x_j z_i`$ for each vector. The matrix entries give

```math
\sum |D_{ij}|^2=2g_{ij},\qquad
\sum D_{02}\overline{D_{13}}=2(A+B).
```

The second equality uses the four transfer entries after partial transpose. The minors of the two-column matrix $`[x\ z]`$ satisfy $`D_{02}D_{13}=D_{03}D_{12}+D_{01}D_{23}`$ by direct expansion. Take absolute values, sum, and apply Cauchy–Schwarz on both terms.

### Sufficiency from separable product terms

Twirling a product projector by $`e^{-isH}\otimes e^{+isH}`$ preserves separability and keeps the energy-difference blocks of $`R`$. Use this twirl on the product vectors below. Put $`X=\sqrt{g_{03}g_{12}}`$ and $`Y=\sqrt{g_{01}g_{23}}`$. Locally $`A\ge B`$ since $`v_A=18\beta+O(\beta^2)`$, $`v_B=6\beta+O(\beta^2)`$, and the transfer quotient increases with its argument. The formula also gives $`A-B=O(\eta\beta^2)`$. At PPT slices $`g_{03},g_{12}`$ are bounded below by positive multiples of $`\beta`$, so $`A-B\le X`$. At $`\beta=0`$ the difference is zero.

First assign the excess $`A-B`$ to the slacks $`(g_{03},g_{12})`$. For $`r=\sqrt{g_{03}/g_{12}}`$, the twirled projectors from $`x=(\sqrt r,1/\sqrt r,0,0)`$ and $`y=(0,0,1,1)`$ in both orders supply unit $`A`$ and zero $`B`$. Together their costs in the slack pair are $`r,1/r`$. Weight each by $`A-B`$.

The remaining transfers have equal magnitudes. A twirled projector on $`x\otimes(s_i x_i)_i`$ supplies one unit of each from either row below.

| Slacks used | Signs $`s`$ | Amplitudes $`x`$ |
|---|---|---|
| $`(g_{03},g_{12})`$ | $`(+,+,-,-)`$ | $`(r^{1/4},r^{-1/4},r^{-1/4},r^{1/4})`$ |
| $`(g_{01},g_{23})`$ | $`(+,-,-,+)`$ | $`(-r^{1/4},r^{1/4},r^{-1/4},r^{-1/4})`$ |

In each row use $`r`$ equal to the square root of the ratio of the first slack to the second. The projector costs $`2r,2/r`$ in its designated pair and zero in the other cross pair. This follows by multiplying the amplitudes and including the sign of the aligned coherence in each slack. The available budgets are $`X-(A-B)`$ and $`Y`$. The inequality allows costs totaling $`2B`$ to be split between them. Omit every zero-weight term, including a row whose slack product is zero.

Subtract these twirled projectors. Every cross-pair slack remains nonnegative. The weighted entries vanish uniformly at the common point even if $`r`$ diverges. A paired projector with weight $`q`$ uses at most its two slack budgets, so $`2qr`$ and $`2q/r`$ are bounded by the corresponding slacks. All its entries have magnitude at most $`q\max(r,1/r)`$. The excess terms have the same bound with weight $`A-B`$ and costs without the factor of two. Consequently the same-parity slacks and the diagonal population margins stay positive.

The residual has symmetric basis populations and only aligned off-diagonal coherences. Form a symmetric Gram matrix with those coherences off diagonal and $`e^{-t\Gamma_i}`$ on the diagonal. At the common point it equals $`e^{-8t_0}`$ times the tensor product of two copies of $`\begin{pmatrix}1&e^{-2t_0}\\e^{-2t_0}&1\end{pmatrix}`$. It is positive definite and entrywise positive, and these properties persist nearby. In dimension four this implies a decomposition into outer products of nonnegative vectors. [Maxfield and Minc](https://doi.org/10.1017/S0013091500014681)

For a nonnegative factor $`w`$ of the Gram matrix, twirl the product $`\sqrt w\otimes\sqrt w`$ by independent diagonal phases on one side and their conjugates on the other. This supplies the aligned coherences and the same amount in the matching basis populations. Off the diagonal the residual slacks pay for these populations. On the diagonal the population exceeds the no-jump probability strictly at the common point, and the margin persists. The remaining basis populations are a nonnegative mixture of basis product projectors. This proves sufficiency including equality. The [resolved-jump Gram construction](../references/RELATED_WORK.md#related-project-current-induced-bound-entanglement) enters only after the coherence transfers have been supplied.

## Threshold and width

At $`t_P`$ the $`23`$ slack is zero. The remaining term on the right of the criterion equals $`\beta(4\sqrt 2 L+O(\beta+\eta))`$ and extends analytically across $`\beta=0`$ from the positive side. The transfer sum equals $`\eta(4t_0a+O(\beta+\eta))`$. The implicit function theorem gives the unique local curve

```math
\beta_c(\eta)=\frac{t_0a}{\sqrt 2 L}\eta+O(\eta^2).
```

At and above the curve the PPT onset is EB. The derivative with respect to time of each square root of a nonnegative slack product is at least the minimum of the two positive slack derivatives whenever both are positive. Below it the Choi state at first PPT is entangled, and closedness of the separable cone gives a positive-width interval. In the time neighborhood the transfer sum has time derivative of order $`\eta`$. The slacks increase with time at a rate bounded below, and so do the square roots of their products once positive. The EB time when there is an interval is therefore the unique later equality time. At $`\beta=0`$ the criterion reduces to the [infinite-temperature EB condition](exact_thresholds.md).

For a fixed ray $`\beta/\eta\to k\ge0`$, put $`M=4t_0a`$, $`m=2Lk`$ and $`n=6Lk`$. Then $`t_P=t_0+(n/D)\eta+o(\eta)`$. Below the critical ray the coefficient $`u_E`$ of $`\eta`$ in $`t_E-t_0`$ solves

```math
M=\sqrt{(D u_E)^2-m^2}+\sqrt{(D u_E)^2-n^2},\qquad D u_E\ge n.
```

Equivalently $`D u_E=\sqrt{n^2+[M-(n^2-m^2)/M]^2/4}`$. The linear width coefficient is $`u_E-n/D`$, and it is zero on or above the critical ray. It vanishes quadratically as the ray approaches criticality from below. At $`k=0`$ the width coefficient is $`0.026348523789\ldots`$, in agreement with the infinite-temperature calculation.

[The verifier](../verification/README.md#weak-interference-thermal-thresholds) reconstructs the full Choi matrices and checks the crossing and the decomposition. This local result concerns $`\delta=0`$. The [thermal interior certificates](thermal_extension.md) and [clustered detuning](detuning.md) cover separate parameter regimes. [Thermal scaling near a detuning node](thermal_detuning.md) carries the real decomposition to positive inverse temperature close to a detuning node, where the surviving transfer and the onset width can have order $`\eta^3`$.
