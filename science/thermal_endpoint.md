# Thermal closure at maximal bath interference

Fix maximal pathway interference and zero detuning in the [four-level Davies model](model.md). At inverse temperatures between 0.33 and 0.40 there is exactly one thermal transition in the channel's first PPT time. The inverse temperature of the transition satisfies

```math
0.34556661\lt\beta_c\lt0.34556662.
```

Below this point in the stated interval, the first PPT channel is entangled and a positive-duration PPT-entangled window follows. At and above it, the first PPT channel is already entanglement breaking. This resolves the finite-temperature onset at maximal interference, where the perturbative [weak-interference proof](thermal_thresholds.md) alone does not control a separable decomposition. Inverse temperature and time use the [model's dimensionless units](model.md#conventions-and-scales).

## The onset equation

Apply the [invertible local Gibbs filter](thermal_thresholds.md#filtered-choi-entries) to four times the normalized Choi state and call the result $`R`$. Filtering preserves the PPT and separability tests. Write $`p_{ij}=R_{ij,ij}=p_{ji}`$ for the basis populations, $`c_{ij}=R_{ii,jj}`$ for the positive aligned coherences, and $`g_{ij}=p_{ij}-c_{ij}`$. Let the positive numbers $`A,B`$ denote the two transfer magnitudes, with

```math
R_{03,12}=R_{30,21}=A,\qquad R_{01,32}=R_{10,23}=-B.
```

Adjoints complete these entries. The populations form the symmetric matrix exponential given by the filtered model. The mixed coherence pairs have two-dimensional real symmetric generators. The magnitude of each off-diagonal generator entry is two, and its diagonal entries are the corresponding negative bare damping coefficients. Changing the sign of the off-diagonal entry leaves the diagonal entries of the exponential fixed and changes only the transfer sign.

For the specified temperatures, the first PPT time $`t_P(\beta)`$ is the root of $`g_{23}=0`$ enclosed by the [interval check](#enclosing-the-thermal-transition). At this time the remaining three cross-pair partial-transpose blocks have strictly positive smaller eigenvalues $`g_{01},g_{03},g_{12}`$. The same-parity block decomposes into two matrices, obtained from the symmetric and antisymmetric combinations of each pair:

```math
\begin{pmatrix}
p_{02}+s c_{02}& A-s B\\
A-s B & p_{13}+s c_{13}
\end{pmatrix},\qquad s\in\{-1,1\}.
```

Both matrices and all singleton contributions are strictly positive. The derivative of $`g_{23}`$ with respect to time is positive near the crossing. The local root is the first PPT time since composition with later channels preserves PPT, and the channel is NPT just before the root. The negative vector in the $`23`$ block just before the root is Schmidt rank two. Projection onto these two levels certifies distillable entanglement. The [adaptive PPT obstruction](operational_meaning.md#2-zero-capacity-after-ppt-onset-including-adaptive-protocols) therefore identifies this root as the loss of positive two-way assisted quantum capacity.

Evaluate all entries at $`t_P(\beta)`$. Define

```math
F(\beta)=A+B-\sqrt{g_{03}g_{12}}.
```

At this first PPT time the channel is entanglement breaking **if and only if** $`F(\beta)\le0`$. The necessity is the [product-minor argument](thermal_thresholds.md#necessity-from-product-vector-minors) with $`g_{23}=0`$. Sufficiency uses a different allocation of transfer terms.

## Separate product terms for the two transfers

Write $`T(x,y)`$ for the projector on the product $`x\otimes y`$ averaged under $`e^{-isH}\otimes e^{+isH}`$. The vectors may be unnormalized. Let

```math
r=\sqrt{g_{03}/g_{12}},\qquad w=4g_{01}/5,\qquad z=3.
```

Supply the positive transfer $`A`$ with $`A[T(x_A,y_A)+T(y_A,x_A)]`$, where

```math
x_A=(\sqrt r,1/\sqrt r,0,0),\qquad y_A=(0,0,1,1).
```

These terms supply both entries of the positive transfer and spend $`Ar`$ in each of $`g_{02},g_{03}`$ and $`A/r`$ in each of $`g_{12},g_{13}`$. They contribute no aligned coherence. For the negative transfer use $`T(x_B,y_B)+T(y_B,x_B)`$ with

```math
\begin{aligned}
x_B&=\left(w^{1/4},0,\sqrt{B/(r\sqrt w)},\sqrt{Bz/(r\sqrt w)}\right),\\
y_B&=\left(0,w^{1/4},-\sqrt{Br/(z\sqrt w)},-\sqrt{Br/\sqrt w}\right).
\end{aligned}
```

The latter products supply the two entries $`-B`$ without altering the $`01`$ aligned coherence. Their total $`23`$ slack cost is zero because their $`23`$ aligned coherence and each corresponding population contribution agree. All the slack costs follow by multiplying the product amplitudes and applying the twirl.

| Slack | Cost of the positive transfer terms | Cost of the negative transfer terms |
|---|---:|---:|
| $`g_{01}`$ | $`0`$ | $`w`$ |
| $`g_{02}`$ | $`Ar`$ | $`Br/z`$ |
| $`g_{03}`$ | $`Ar`$ | $`Br`$ |
| $`g_{12}`$ | $`A/r`$ | $`B/r`$ |
| $`g_{13}`$ | $`A/r`$ | $`Bz/r`$ |
| $`g_{23}`$ | $`0`$ | $`0`$ |

After subtraction the cross-pair slacks $`g_{03},g_{12}`$ are nonnegative exactly when $`F\le0`$. The [interval check](#enclosing-the-thermal-transition) gives strictly positive margins for the remaining paid slacks throughout the domain. No transfer remains. Form a real symmetric matrix from the residual aligned coherences off the diagonal and the full remaining populations $`p_{ii}`$ on the diagonal. Relative to the initial aligned block, the only nonzero changes are the subtractions $`2B^2/(wz)`$ from the $`22`$ diagonal population, $`2B^2z/w`$ from the $`33`$ diagonal population, and $`2B^2/w`$ from the aligned $`23`$ coherence and its adjoint.

The resulting matrix is positive definite and entrywise positive over the full checked domain. In dimension four it therefore decomposes into outer products of nonnegative vectors by [Maxfield and Minc](https://doi.org/10.1017/S0013091500014681). For a factor $`h`$, twirl the projector on $`\sqrt h\otimes\sqrt h`$ by independent diagonal phases on one side and their conjugates on the other. This supplies the aligned coherences and an equal amount in the matching diagonal populations. Each residual slack pays for the remaining population as a basis product projector. This establishes separability at equality as well as throughout the side $`F\le0`$.

## Enclosing the thermal transition

Ordinary floating-point diagonalization locates the crossing. Its classification uses [directed interval arithmetic](../verification/README.md#maximal-interference-thermal-closure). For each temperature subinterval, the check encloses the nearby first-PPT root, verifies the other partial-transpose blocks and certifies the required residual slack, entrywise and positive-definiteness margins. It also verifies that the derivative of $`F`$ along the enclosed root is negative. The two values at the endpoints of the displayed bracket have controlled opposite signs:

| Inverse temperature | Enclosure for the first-PPT discriminant $`F`$ |
|---|---|
| 0.34556661 | $`[1.9461,1.9462]\times10^{-9}`$ |
| 0.34556662 | $`[-1.4247,-1.4246]\times10^{-9}`$ |

Thus $`F`$ has a unique zero between these endpoints on the stated temperature interval. If $`F\gt0`$, continuity of the Choi path and closedness of the separable cone give a nonzero PPT-entangled time interval. If $`F\le0`$, the explicit allocation gives separability at onset and later evolution preserves it. Across interference values at any one temperature the population generator stays matched. Temperature itself changes the Gibbs weights. The result classifies the specified finite-temperature interval at maximal interference and zero detuning.
