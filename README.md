# Bath Interference Bound Entanglement

**Can an equilibrium bath erase quantum communication before it erases every possible input–reference entanglement, while leaving population relaxation unchanged?** This project gives an explicit four-level Davies model in which interference between equal-frequency transition pathways does exactly that.

The bath-interference parameter $`0\le\eta\le1`$ changes coherence transfer while preserving the entire classical population generator and every bare coherence self-damping coefficient. The Hamiltonian has distinct energy levels and repeated Bohr frequencies. The dissipator obeys quantum detailed balance with a faithful Gibbs state and gives zero stationary population currents.

## Exact entanglement lifetimes at zero detuning

At infinite temperature, define

```math
r=e^{-8t},\qquad
u=e^{-(10-2\eta)t},\qquad
v=e^{-(10+2\eta)t}.
```

The exact PPT time $`t_P`$ and entanglement-breaking time $`t_E`$ are the unique roots

```math
r+2u+2v=1\quad\text{at }t=t_P,
\qquad
r+4u=1\quad\text{at }t=t_E.
```

For **every positive interference** $`\eta>0`$, these times differ:

| Noise duration | Channel behavior | Two-way assisted quantum capacity |
|---|---|---|
| $`0\le t\lt t_P`$ | The Choi state has an explicitly distillable two-qubit projection | Strictly positive |
| $`t_P\le t\lt t_E`$ | The Choi state is PPT and entangled; the channel is not measure-and-prepare | Zero |
| $`t\ge t_E`$ | The channel is entanglement breaking and admits a measure-and-prepare description | Zero |

The middle interval contains bound entanglement between an untouched reference and the noisy system. It collapses when the bath fully distinguishes the pathways, $`\eta=0`$. Near that endpoint its width grows linearly in interference, while the PPT time first changes quadratically. The entire interpolation also has the same infinite-temperature dissipative spectral gap.

At maximal interference,

```math
t_P(1)=\frac{\log2}{4}\approx0.173287,
\qquad
t_E(1)=\frac{\log5}{8}\approx0.201180.
```

Time is measured in units of the common dissipative rate; [the model](science/model.md) specifies the physical scales. The [exact proof](science/exact_thresholds.md) combines a partial-transpose spectrum, a Breuer–Hall entanglement witness and a constructive mixture of twenty elementary EB channels.

![The PPT and entanglement-breaking thresholds separate as bath interference increases](figures/thresholds.svg)

## A finite-temperature certificate

At zero detuning, the weak-interference interval closes along a thermal boundary. For small $`\eta\gt0`$, the interval exists precisely below $`\beta_c(\eta)=0.670520761360\ldots\,\eta+O(\eta^2)`$. A temperature-induced splitting of four partial-transpose modes selects the PPT threshold. An inequality between the coherence transfers and the remaining positive margins gives the exact entanglement-breaking threshold in the same neighborhood. See [the thermal boundary](science/thermal_thresholds.md).

The effect also occurs at strictly positive inverse temperature. At $`\beta=10^{-4}`$, $`\eta=1`$ and

```math
t_* = \frac14\log\frac{25}{12},
```

an analytical norm bound certifies a strictly PPT, non-entanglement-breaking channel. The proof uses exact rational spectral margins and establishes a neighborhood of admissible generators and times. It does not assume that the infinite-temperature threshold formulas remain exact at finite temperature. See [the thermal extension](science/thermal_extension.md).

## Detuning that splits the frequency pairs

When the splitting is comparable to the dissipative rate, the clustered weak-coupling generator keeps the bath cross terms and evolves the split coherences under an additional diagonal Hamiltonian. Population dynamics remain fixed. At infinite temperature, the exact PPT-entangled interval closes at discrete detunings and reopens between them. A time-dependent effective interference parameter gives both boundaries by reducing the detuned channel to the zero-detuning channel up to local unitaries. With maximal bath interference, the first closure occurs at $`|\delta|\approx9.3668`$ in the dimensionless convention of [the detuning proof](science/detuning.md).

The same proof page gives a separate rational certificate at $`\beta=0.1`$, $`\eta=\delta=1`$, and $`t=0.1895`$. At that point the minimum eigenvalue of the Choi partial transpose exceeds $`0.00399999`$, and the Breuer–Hall witness expectation is below $`-0.00378`$.

## The thermal window near a detuning node

When the detuning differs from an infinite-temperature node by order $`\eta^2`$, the interference surviving at onset has order $`\eta^3`$. A positive inverse temperature on the same scale narrows the PPT-entangled interval and can close it exactly.

```math
\delta=\sqrt{d_j^2+\eta^2}+\xi\eta^2,\qquad \beta=b\eta^3,
\qquad d_j=\frac{j\pi}{2t_0}.
```

Here $`t_0`$ is the common resolved-jump onset. At the first detuning node the leading width is positive for $`0\le b<0.071996197197\ldots|\xi|`$. For fixed $`b`$ strictly above that boundary, the PPT and entanglement-breaking onsets coincide for all sufficiently small $`\eta`$. At equality the cubic width coefficient vanishes. [The joint scaling proof](science/thermal_detuning.md) gives the coefficient and the argument for exact closure.

## Thermal closure at maximal interference

At maximal interference and zero detuning, the PPT-entangled window closes at a unique critical inverse temperature between 0.34556661 and 0.34556662 within the interval from 0.33 to 0.40. Below the critical point the first PPT channel remains entangled. From the critical point onward in this interval, the first PPT channel is entanglement breaking. The proof allocates the two coherence transfers to separate pairs of product states and certifies the remaining separability margins with directed interval arithmetic. [Thermal closure proof](science/thermal_endpoint.md)

## Read the science

Start with the [scientific overview and definitions](science/README.md), then follow the model, threshold proof and operational interpretation.

| Question | Authoritative account |
|---|---|
| Which bath correlations change, and why do populations stay fixed? | [Model and detailed balance](science/model.md) |
| When does finite temperature close the weak-interference interval? | [Exact local thermal thresholds and critical curve](science/thermal_thresholds.md) |
| Why are both threshold times exact? | [PPT spectrum and constructive EB proof](science/exact_thresholds.md) |
| Why is the earlier boundary exactly the loss of positive two-way quantum capacity? | [Local filtering and adaptive PPT obstruction](science/operational_meaning.md) |
| Does the mechanism survive away from infinite temperature? | [Rigorous thermal certificate](science/thermal_extension.md) |
| When does detuning close the PPT-entangled interval? | [Clustered generator, exact closure law and finite-temperature certificate](science/detuning.md) |
| How does temperature compete with the remaining transfer near a detuning node? | [Cubic scaling and exact closure](science/thermal_detuning.md) |
| At maximal interference, which inverse temperature closes the window? | [Exact finite-temperature closure at zero detuning](science/thermal_endpoint.md) |
| What do repeated gaps and the comparison with resolved jumps mean physically? | [Interpretation and scope](science/interpretation.md) |
| Which ingredients and nearby phenomena were already known? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |
| How can the finite calculations be reproduced? | [Verification](verification/README.md) |

The [LLM reading guide](llms.txt) maps scientific questions to these files. Known symplectic channel geometry supplies the fully interfering endpoint, and generic noise-induced bound entanglement is established prior work. The contribution developed here is the matched equilibrium bath family and its exact dynamical boundaries throughout the interference interpolation.

## Learn the project

The educational anchor is **Ángel Rivas and Susana F. Huelga, *Open Quantum Systems: An Introduction*, first edition (2012)**. The [Rivas–Huelga bridge](learning/RIVAS_HUELGA_BRIDGE.md) maps its treatment of dynamical maps, Markov generators and thermal frequency blocks to this model. It translates the notation and supplies the route from reservoir dynamics to the Choi-state, positive-map and communication arguments used here.

The [30-milestone map](learning/MILESTONES.md) develops **14 background/preliminaries milestones** followed by **16 narrative/innovation milestones**. The first phase joins the open-system and referenced-channel viewpoints; the second follows the bath mechanism through the exact boundaries, operational meaning, thermal continuation and clustered detuning. Each milestone gives its question, understanding target, earlier dependencies, conceptual connection and source pointers.

The [learning entrypoint](learning/README.md) connects the bridge, milestone map and specialist proofs. The book's published chapter numbers and the corrected author preprint's section numbers differ; the bridge identifies which source each pointer uses.

## Reproduce the checks

From the repository root:

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
python3 verification/thermal_endpoint_checks.py
```

The suite constructs the Lindblad superoperator directly from its matrix jumps and compares it with the analytical Pauli solution. It checks thermal stationarity and detailed balance, population matching, Choi and partial-transpose spectra, the EB decomposition and the two-qubit filtering certificate. The detuning checks reconstruct the full channel, verify the separate rational thermal certificate, and bracket the cubic width on both sides of the first two nodes. The [verification instructions](verification/README.md) distinguish these finite checks from the general analytical proofs and document the plot.

## Scope

The full interference interpolation is solved at infinite temperature. At zero detuning the finite-temperature results cover the weak-interference neighborhood and the specified inverse-temperature interval at maximal interference. The detuning law uses a specified diagonal splitting on the dissipative scale and a clustered generator with the stated Lamb-shift convention. The two positive-temperature certificates establish strict interior points at maximal interference. The cubic law takes weak interference at a fixed node and fixed scaled thermal and detuning offsets. Holding a physical splitting fixed through the fully secular limit resolves the transitions and gives a different generator. The operational results classify the sign of two-way quantum capacity. The model gives a mathematical thermal-reservoir realization.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
