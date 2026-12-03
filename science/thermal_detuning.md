# Thermal scaling near a detuning node

A dissipative-scale frequency splitting can cancel the transfer between bath pathways at the time the channel first becomes positive under partial transpose (PPT). At a detuning offset of order $`\eta^2`$ from such a node, the transfer that remains has order $`\eta^3`$. Inverse temperature on that scale competes with the surviving transfer and can close the interval between the PPT and entanglement-breaking (EB) onsets. The [clustered generator](detuning.md#the-clustered-generator) keeps the complete population process matched when interference and detuning vary at a fixed temperature.

## The cubic law

Let $`t_0`$ solve $`e^{-8t_0}+4e^{-10t_0}=1`$. For a fixed integer $`j\ge1`$, write

```math
d_j=\frac{j\pi}{2t_0},\qquad
\delta_j(\eta)=\sqrt{d_j^2+\eta^2}.
```

Take $`\eta\downarrow0`$ along the paths

```math
\delta=\delta_j(\eta)+\xi\eta^2,\qquad \beta=b\eta^3,
\qquad \xi\in\mathbb R,\quad b\ge0,
```

with $`j,\xi,b`$ fixed. The negative-detuning nodes have the same result by complex conjugation, with the sign of the offset reversed. Define

```math
\begin{aligned}
s&=\frac{|\xi|}{d_j}, & a&=e^{-10t_0}, & D&=2e^{-8t_0}+10a,\\
I_0&=\frac{1-3e^{-8t_0}+2e^{-12t_0}}{48}, & L&=3(t_0a-2I_0), & b_c&=\frac{t_0a}{\sqrt{2}L}s.
\end{aligned}
```

Here $`D,L>0`$ are the [resolved-state derivatives](thermal_thresholds.md#thermal-splitting-of-the-ppt-onset). Let $`M=4t_0as`$, $`m=2Lb`$, and $`n=6Lb`$. The onset and width satisfy

```math
\begin{aligned}
t_P&=t_0+\frac{n}{D}\eta^3+O(\eta^4),\\
t_E-t_P&=W\eta^3+o(\eta^3),\\
W&=\begin{cases}
\dfrac{\sqrt{n^2+\tfrac14[M-(n^2-m^2)/M]^2}-n}{D}, & 0\le b\lt b_c,\\[3pt]
0, & b\ge b_c.
\end{cases}
\end{aligned}
```

For $`b\gt b_c`$, the two onsets coincide exactly for all sufficiently small $`\eta`$ along the stated path. On the critical ray $`b=b_c`$, the formula specifies the leading width. At $`\xi=b=0`$ the [infinite-temperature node](detuning.md#closing-and-reopening-the-window) already gives exact coincidence. At the first node, $`b_c=0.071996197197\ldots|\xi|`$. With $`|\xi|=1`$ and $`b=b_c/2`$, the width coefficient is $`0.000674403271\ldots`$.

## Rephasing and the thermal perturbation

Let $`R=R_{\beta,\eta,\delta}(t)`$ denote the normalized Choi state multiplied by four and transformed by the [invertible Gibbs filter](thermal_thresholds.md#filtered-choi-entries). Local unitary rephasing commutes with that filter. We use the same rephasing at finite inverse temperature as in the [infinite-temperature block reduction](detuning.md#exact-reduction-at-infinite-temperature), including the sign operation for negative transfer. Let $`\widetilde R`$ denote the rephased matrix. At $`\beta=0`$ it equals the undetuned matrix with effective interference $`h(t)=\eta_{\mathrm{eff}}(t)`$.

For $`t=t_0+u\eta^3`$ and bounded $`u`$, put $`\omega=\sqrt{\delta^2-\eta^2}`$. The transfer entering the reduction is $`B=\eta\sin(2\omega t)/\omega`$. The phase expands as

```math
2\omega t=j\pi+2t_0\xi\eta^2+O(\eta^3),\qquad
h(t)=\frac{\mathrm{arsinh}|B|}{2t}=s\eta^3+O(\eta^4).
```

On this time scale the rephased matrix differs from the real undetuned surrogate by

```math
\widetilde R_{\beta,\eta,\delta}(t)-R_{\beta,h(t),0}(t)=O(\beta\eta)=O(\eta^4)
```

in any fixed matrix norm. To see this, first set the original interference to zero. The diagonal Hamiltonian then commutes with the entire resolved-jump generator, including its temperature dependence. The half rotations remove the diagonal Hamiltonian and the transfer-sign rotation has no effect on the rephased channel. At small nonzero interference the half-rotation angle differs from its zero-interference value by $`O(\eta^2)`$ on a continuous choice of argument. Apply the mean value theorem to the inverse-temperature derivative of each filtered matrix. The generator, matrix exponential and filter are analytic in the parameters in a fixed finite neighborhood. The derivative changes by $`O(\eta)`$ on the detuned side and by $`O(h)`$ on the undetuned side, uniformly on the stated time scale. The sign operation is one of two fixed conjugations and preserves the zero-interference matrix at every temperature. Integration of the derivative difference from zero to $`\beta`$, where the rephased matrices agree initially, gives the bound.

## Positivity and the entanglement test

The population matrix of the filtered state is symmetric. Write $`p_{ij}=\widetilde R_{ij,ij}=\widetilde R_{ji,ji}`$ and $`c_{ij}=\widetilde R_{ii,jj}`$. The smaller eigenvalues in the four cross-parity blocks of the partial transpose are $`p_{ij}-|c_{ij}|`$. By the [undetuned splitting](thermal_thresholds.md#thermal-splitting-of-the-ppt-onset), the four slacks near $`t_0+u\eta^3`$ are

```math
p_{ij}-|c_{ij}|=[Du+(E_i+E_j)Lb]\eta^3+O(\eta^4),
\qquad ij=03,12,01,23,
```

where $`E=(4,2,-4,-2)`$. Every other block has a fixed positive margin at the common resolved point. If $`b>0`$, the last block is uniquely tight near the threshold. At $`b=0`$, the exact rephasing makes all four tight at the same time. The cross-parity derivatives with respect to $`t`$ are continuous near the resolved point and approach $`D>0`$. The resulting local crossing gives the first PPT time because composing with further channels preserves PPT. For the same reason, the rank-two negative vector immediately before onset identifies the boundary for positive two-way assisted quantum capacity via [two-qubit projection and the adaptive PPT obstruction](operational_meaning.md).

For a complex matrix $`R`$ of this structure, put $`\bar g_{ij}=p_{ij}-\mathrm{Re}c_{ij}`$ and $`w_{ij}=|ij\rangle-|ji\rangle`$. If $`R`$ is separable, its partial transpose is a sum of projectors on products $`x\otimes z`$. With $`D_{ij}=x_i z_j-x_j z_i`$, we have $`\sum|D_{ij}|^2=2\bar g_{ij}`$ and $`\sum D_{02}\overline{D_{13}}=\langle w_{02},R^\Gamma w_{13}\rangle`$. The product-minor identity $`D_{02}D_{13}=D_{03}D_{12}+D_{01}D_{23}`$ and Cauchy–Schwarz give the necessary condition

```math
\frac12\left|\langle w_{02},R^\Gamma w_{13}\rangle\right|
\le \sqrt{\bar g_{03}\bar g_{12}}+\sqrt{\bar g_{01}\bar g_{23}}.
```

At a fixed $`u\gt n/D`$, divide this inequality by $`\eta^3`$ and take the limit. The left side tends to $`M`$. The right side tends to

```math
F(u)=\sqrt{(Du)^2-m^2}+\sqrt{(Du)^2-n^2}.
```

At $`u=n/D`$, the value is $`4\sqrt{2}Lb`$. If $`b\lt b_c`$, there is a unique $`u_E\gt n/D`$ with $`F(u_E)=M`$. All fixed $`u`$ between $`n/D`$ and $`u_E`$ give strict PPT and violate the separability condition for small $`\eta`$. When $`b\ge b_c`$, define $`u_E=n/D`$.

For any fixed $`u\gt u_E`$, the real surrogate has strictly positive cross-parity slacks and a strictly positive separability budget of order $`\eta^3`$. Subtract $`\epsilon\eta^3 I_{16}`$ with a sufficiently small fixed $`\epsilon>0`$. The product allocation and residual Gram factorization in the [real threshold proof](thermal_thresholds.md#sufficiency-from-separable-product-terms) still apply: the diagonal subtraction changes the slacks by $`\epsilon\eta^3`$, keeps the two transfers fixed, and preserves the strictly positive residual margins. The transfer imbalance is $`O(h\beta^2)`$ and fits inside its allocated slack. The remaining perturbation of the actual matrix is smaller in Frobenius norm than the reserved $`\epsilon\eta^3 I_{16}`$ ball for small $`\eta`$. This perturbation added to that multiple of the identity is separable by [Gurvits and Barnum](../references/RELATED_WORK.md#joint-thermal-and-detuning-scaling). Thus the actual channel is EB at this time. The upper and lower tests determine the leading width, including its vanishing at and above the critical ray.

## Exact closure above the critical ray

Fix $`b\gt b_c`$ and work at the actual $`t_P`$. A further local diagonal phase makes $`c_{23}`$ positive real. The phase change has size $`O(\eta^4)`$ since the corresponding element of the real surrogate has a strictly positive limit. Then the actual partial transpose is supported on $`\mathcal H=\{v:\langle w_{23},v\rangle=0\}`$. Adjust the two symmetric basis populations $`p_{23},p_{32}`$ of the real surrogate by $`O(\eta^4)`$, setting their common slack to zero. The adjusted surrogate is also supported on $`\mathcal H`$ after partial transpose. The remaining three cross-parity slacks are positive at order $`\eta^3`$, and the difference between the first square-root budget and the sum of the transfers has positive coefficient $`4\sqrt2 Lb-M`$.

The following separable matrix can supply a reserve within this face:

```math
C=I_{16}+(|22\rangle+|33\rangle)(\langle22|+\langle33|).
```

Its partial transpose is an interior point relative to the real vector space of Hermitian matrices supported on $`\mathcal H`$ in the cone generated by products with $`x_2z_3=x_3z_2`$. Indeed, let $`g_0,\ldots,g_3,h_0,h_1,\lambda`$ be independent circular complex Gaussians of unit variance and set $`x=g`$, $`z=(h_0,h_1,\lambda g_2,\lambda g_3)`$. Direct second and fourth moments give $`C^\Gamma=\mathbb E[|x\otimes z\rangle\langle x\otimes z|]`$. This distribution covers the open part of the product constraint with $`x_2,x_3`$ both nonzero. Its vectors span $`\mathcal H`$ by taking limits to obtain every basis vector other than $`|23\rangle,|32\rangle`$ and also their sum after subtracting the two diagonal terms.

If a real linear functional on Hermitian matrices supported on $`\mathcal H`$ is nonnegative on all these product projectors and vanishes on $`C^\Gamma`$, it vanishes on every sampled projector by continuity and the full support of the Gaussian parameters. Write the functional as a Hermitian form. Its evaluation on one parametrized product is a polynomial in the complex parameters and their conjugates. A polynomial vanishing for all complex parameters has all its coefficients zero, by treating real and imaginary parts as independent real variables and making the invertible formal change to complex variables and their conjugates. Evaluating the polarized form on two independently parametrized products then gives zero for each pair. Since the product vectors span $`\mathcal H`$, the functional is zero. The cone is closed because normalized rank-one product projectors satisfying the face constraint form a compact set and its conic hull is closed by the trace normalization. The dual criterion therefore puts $`C^\Gamma`$ in the relative interior.

Subtract a small fixed multiple $`\epsilon\eta^3 C`$ from the adjusted real surrogate. Its $`23`$ slack stays zero because $`C`$ contributes equally to the two symmetric basis populations and the aligned coherence. The other cross-parity slacks and the first product budget stay positive since $`b\gt b_c`$. The transfers are unchanged and the decomposition with only that first budget applies. The difference from the actual matrix after partial transpose is supported on $`\mathcal H`$ and has norm $`O(\eta^4)`$ before adding back the reserve. The relative interior of $`C^\Gamma`$ absorbs this difference at scale $`\epsilon\eta^3`$ within the separable cone on the face. This proves that the channel is EB at its first PPT time on every fixed above-critical path.

The argument holds after taking the [clustered weak-coupling limit](detuning.md#the-clustered-generator), with the node index and the scaled path parameters fixed during the subsequent weak-interference limit. The limiting scale is dimensionless as in the [model conventions](model.md#conventions-and-scales). The [matrix verifier](../verification/README.md#joint-thermal-and-detuning-scaling) checks both detuning directions, the complex-minor obstruction, and a separability bracket for the leading width.
