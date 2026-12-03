# Exact thresholds for detuning on the dissipative scale

The bath can still transfer coherences when the two transition frequencies within a cluster are split by an amount comparable to the dissipative rate. For the diagonal splitting below, the population trajectories stay fixed. At infinite temperature, the PPT-entangled time interval closes at isolated detunings and reopens between them. A separate rational certificate establishes a strict PPT-entangled point at positive inverse temperature.

## The clustered generator

Use the conventions of the [thermal model](model.md) and set $`V=IZ=\mathrm{diag}(1,-1,1,-1)`$. The physical Hamiltonian is $`E_0H+\hbar\kappa\delta V`$, where $`\kappa`$ is the common dissipative rate. Each of the frequency-2 and frequency-6 pairs has opposite shifts $`\pm2\hbar\kappa\delta`$ in its two transition energies. The frequency-4 and frequency-8 transitions are unchanged. In the interaction picture of the reference Hamiltonian $`E_0H`$, the slow generator and channel are

```math
\mathcal G_{\beta,\eta,\delta}
=\mathcal L_{\beta,\eta}-i\delta[V,\cdot],
\qquad
\Phi_{\beta,\eta,\delta,t}=e^{t\mathcal G_{\beta,\eta,\delta}}.
```

One weak-coupling realization takes $`\kappa=\lambda^2\kappa_0`$ and first sends the microscopic coupling $`\lambda`$ to zero with $`\delta`$ fixed. Trushechkin's [clustered weak-coupling construction](https://doi.org/10.1103/PhysRevA.103.062226), Eqs. (9)–(15) and Appendix A, uses dissipative rate matrices at the reference frequencies and retains the splitting in the slow Hamiltonian. We use the bath blocks specified in the model and assume any extra slow Lamb shift has been compensated. The KMS rates and the stationary Gibbs state refer to $`H`$. The commutator vanishes on that Gibbs state and on every diagonal input. It acts diagonally on matrix units with purely imaginary coefficients, preserving every population trajectory and the real coherence self-damping coefficients at all temperatures.

If the physical splitting is held nonzero through a fully secular weak-coupling limit, the two frequencies are resolved and the cross terms are discarded. That order of limits differs from retaining the bath clusters and varying $`\delta`$ after the clustered generator has been obtained. The formulas below apply to this effective generator and this choice of $`V`$.

## Exact reduction at infinite temperature

In the ordered matrix-unit bases $`(F_{01},F_{32})`$ and $`(F_{03},F_{12})`$, the [unperturbed coherence blocks](exact_thresholds.md#12-coherences) acquire opposite diagonal detuning phases. Their matrices are

```math
G_\pm=-10I_2\pm2\eta X-2i\delta Z.
```

The adjoint blocks are their complex conjugates. The population block and the $`F_{02},F_{13}`$ sectors and their adjoints retain the unperturbed evolution. Put

```math
\begin{aligned}
k&=2\sqrt{\eta^2-\delta^2},&
S(t)&=\frac{\sinh(kt)}{k},\\
B(t)&=2\eta S(t),&
d(t)&=\cosh(kt)-2i\delta S(t).
\end{aligned}
```

For $`k=0`$, use $`S(t)=t`$. For imaginary $`k`$, $`S(t)`$ is a real sine quotient. Since $`(\pm2\eta X-2i\delta Z)^2=k^2I_2`$,

```math
e^{tG_\pm}
=e^{-10t}\begin{pmatrix}
d(t)&\pm B(t)\\
\pm B(t)&\overline{d(t)}
\end{pmatrix},
\qquad |d(t)|^2=1+B(t)^2.
```

Let $`\theta=\arg d(t)`$ and apply $`\mathrm{Ad}_{e^{-i\theta V/4}}`$ before and after the channel. In each ordered block its action is $`\mathrm{diag}(e^{-i\theta/2},e^{i\theta/2})`$. The input and output rotations remove the phase of the diagonal entries and preserve the off-diagonal entries. If $`B(t)`$ is negative, also compose with $`\mathrm{Ad}_{e^{i\pi V/4}}`$ on the output and its inverse on the input. This changes both transfer signs, leaving the positive-interference block with positive transfer. All these rotations are trivial on the unaffected sectors. The entire rotated channel equals the zero-detuning channel at the same time with effective interference

```math
a(t)=\mathrm{arsinh}|B(t)|,
\qquad \eta_{\mathrm{eff}}(t)=\frac{a(t)}{2t}
\quad (t\gt0).
```

Indeed $`\sqrt{1+B^2}=\cosh a`$ and $`|B|=\sinh a`$. When $`\eta>0`$, $`(B')^2/(4\eta^2)=1+k^2S(t)^2\leq 1+B(t)^2`$, and therefore $`|a'(t)|\leq2\eta`$ almost everywhere. This gives $`0\leq\eta_{\mathrm{eff}}\leq\eta`$ by $`a(0)=0`$. For $`\eta=0`$ the same conclusion follows from $`a=0`$. The equivalence is pointwise at each time.

## Closing and reopening the window

Input and output unitaries act locally on the Choi state and preserve PPT, separability and two-way assisted quantum capacity. The [exact zero-detuning criteria](exact_thresholds.md) now give

```math
\begin{aligned}
\Phi_{0,\eta,\delta,t}\text{ is PPT}
&\Longleftrightarrow e^{-8t}+4e^{-10t}\cosh a(t)\leq 1,\\
\Phi_{0,\eta,\delta,t}\text{ is EB}
&\Longleftrightarrow e^{-8t}+4e^{-10t}e^{a(t)}\leq 1.
\end{aligned}
```

The [constructive EB decomposition](exact_thresholds.md#4-a-constructive-eb-decomposition-at-the-boundary) and [two-qubit distillation test](operational_meaning.md) apply after undoing the local unitaries. The first equality gives the loss of positive two-way quantum capacity. Both left-hand sides decrease strictly from five to zero because the logarithmic derivatives of the terms $`e^{-10t}\cosh a(t)`$ and $`e^{-10t}e^{a(t)}`$ are at most $`-10+2\eta\leq-8`$ wherever defined. The functions are locally absolutely continuous, including at the transfer zeros.

Write $`t_0`$ for the common resolved time, the unique root of $`e^{-8t_0}+4e^{-10t_0}=1`$. The terms in the two criteria agree only where $`B(t)=0`$. Thus a coincidence can occur only at $`t=t_0`$, and it occurs there exactly when $`B(t_0)=0`$. For any $`\eta>0`$, this requires imaginary $`k`$ and gives

```math
\delta=\pm\sqrt{\eta^2+\left(\frac{j\pi}{2t_0}\right)^2},
\qquad j=1,2,3,\ldots .
```

For every other fixed detuning, the PPT threshold precedes the EB threshold strictly. At $`\eta=1`$, the first positive closure is near $`\delta=9.3668`$. At $`\eta=0`$ the thresholds coincide for every detuning. For $`|\delta|>\eta`$ the transfer can change sign, while the relevant channel criteria depend on its absolute value. As $`|\delta|\to\infty`$ in the clustered model, $`|B(t)|\leq \eta/\sqrt{\delta^2-\eta^2}`$ uniformly in time. The two equality times converge to $`t_0`$, with deviations $`O(\delta^{-2})`$ for PPT and $`O(|\delta|^{-1})`$ for EB. These orders follow from the respective quadratic and linear deviations of $`\cosh a`$ and $`e^a`$ from one and the nonzero slope of the resolved threshold equation at $`t_0`$.

## A strict positive-temperature point

At $`\beta=1/10`$, $`\eta=1`$, $`\delta=1`$ and $`t=379/2000`$, the normalized Choi state $`J`$ of the clustered generator satisfies

```math
\begin{aligned}
\lambda_{\min}(J^\Gamma)&\gt0.00399999,\\
\langle\Omega_4|(\mathrm{id}\otimes\mathcal B)(J)|\Omega_4\rangle
&\lt-0.00378,
\end{aligned}
```

where $`\mathcal B`$ is the [Breuer–Hall map](exact_thresholds.md#3-an-entanglement-witness-up-to-the-eb-boundary). These strict margins show that the state is PPT and entangled. They certify an interval of times and an admissible neighborhood around the specified parameters.

Here is the error control for the [exact-arithmetic certificate](../verification/detuning_certificate.py). For a matrix $`A`$, let $`\|A\|_\infty`$ denote its maximum absolute row sum. Replace each thermal factor $`e^{\pm\omega/20}`$ by its Taylor polynomial of degree ten. Since $`|\omega/20|\leq2/5`$, the absolute error is at most $`r=2(2/5)^{11}/11!`$. The sum of absolute Kossakowski coefficients over the nonzero-frequency terms is 48 at $`\eta=1`$, and each corresponding cross dissipator has row norm at most two. Thus the error in the time-scaled generator is at most $`96tr`$. The rational approximant has row norm less than $`7/2`$, so both time-scaled generators have row norm less than four.

Use the degree-28 exponential polynomial of the rational approximant to compute the channel. Duhamel's formula and the exponential series bound its row-norm error by

```math
E=55\left(96tr+\frac{4^{29}}{29!}\right)\lt2.105\times10^{-9}.
```

Each entry in its normalized Choi matrix and partial transpose then differs by at most $`E/4`$ from the true entry. The respective spectral norm errors are at most $`4E`$, and the error in the Breuer–Hall expectation is at most $`8E`$. The polynomial's partial transpose is Hermitian and decomposes into subspaces of fixed reference-plus-output energy $`E_i+E_a`$. The verifier checks these blocks and proves that every leading principal minor in each block remains positive after subtracting $`0.004I`$. It evaluates the witness on $`|\Omega_4\rangle`$ by rational arithmetic before accounting for the $`8E`$ uncertainty. This yields the stated margins without relying on floating-point eigenvalue signs.

At positive inverse temperature, this argument certifies strict persistence at the stated detuning. The exact closure law concerns the infinite-temperature generator. A microscopic finite-coupling correction can shift the thresholds. The [joint thermal and detuning result](thermal_detuning.md) treats positive inverse temperatures that scale with weak interference near a detuning node of this effective model.
