# CLOSED · The cost of local phase correction

## Record check

[692-1](../phase-692-schedule-distance/FINAL-MEMO.md) allows local diagnostics. [Search](bibliography/README.md). Measuring the environment and correcting a phase are established ideas. This derivation prices a restricted classical record. Sixteen shifts and the power row were selected during analysis. [Checker](checks/feedback.py) adapts 688 with [receipt](experiments/feedback.txt).

## LPF1 · PROVED · Sharp minimax law

Use the controlled unitaries of SDL1, known to each station. Allow arbitrary joint normal apparatus states independent of the incoming logical pair. Include separable infinite-dimensional register spaces with bounded unitaries and density operators. After the interaction each station measures its own outgoing register with at most k outcomes and applies a phase on the logical bit from that outcome. All outcomes are retained. No coherent inverse, cross-station communication or additional record about the current program. Allow free shared or private classical seeds independent of the current registers and unknown to the source when it prepares them. Count outcomes per seed, not total possible actuator angles.

For positive integers k_A,k_B the optimal guaranteed real multiplier of the 00,11 coherence, averaged over seeds and outcomes, is

    sinc(π/k_A) sinc(π/k_B),    sinc(x)=sin(x)/x.

The guarantee is worst case over registers and interactions, with controls designed for the known interactions. It need not describe a specific apparatus with a short spectrum.

**Construction.** Locally write W=U_1* U_0. For any spectral cell projector E of W measure the outgoing projector U_1 E U_1*. By cyclicity the 01 block contributes the expectation of EW, while each diagonal contributes E since W commutes with E. At two stations the tensor products of these effects give the corresponding joint expectations even for entangled programs. Equivalently the logical channel is a mixture of phase rotations under the joint spectral probability law. The spectral theorem and bounded integrands justify the same calculation for continuous spectra.

Partition the circle into k equal half-open arcs. Subtract the cell center from the phase by a logical diagonal correction. Independently rotate each grid uniformly over one arc before measurement. For every input phase its residual is uniform on [−π/k,π/k), so its mean exponential is sinc(π/k). Independence of the two shifts gives the product pointwise, hence for every joint law. This averages before scoring, without conditioning on a preferred bin.

**Converse.** Take independent uniform n-th root labels at both sites, U_1 identity and U_0 diagonal with those roots. For each fixed seed, even arbitrary local POVMs induce only stochastic encoders on these diagonal inputs. The joint multiplier factors. For a local mean, project onto its argument to compute its modulus. At each phase the resulting expected cosine cannot exceed the maximum over k correction angles. On the continuous uniform circle this maximum has average sum_j sin(g_j/2)/π, integrating from each correction center to adjacent midpoints, where cyclic gaps g_j sum to 2π. Concavity on [0,π] gives at most sinc(π/k), attained by equal spacing, including the one-center zero average case. The envelope is 1-Lipschitz in angular distance. Replacing uniform integration by n equally spaced points costs at most π/n using centered cells, uniformly over encoders and seeds. Multiply the two modulus bounds, average over seeds and let n grow. This proves the converse even with shared randomness. The continuous upper example also exists on L² of the circle with W multiplication by the phase for spectral encoders, but the finite sequence alone suffices for the stated general POVM result.

## LPF2 · PROVED · A finite controller

At incoming visibility .98 and target .96 require multiplier 48/49. For equal alphabet caps the minimum is 13 by LPF1 and monotonicity of sinc on [0,π] (sin x−x cos x has derivative x sin x). Even with arbitrary shared seeds the 12-outcome worst-case visibility is below .957815.

Use only m=16 equiprobable shifts per station spaced by 2π/(km) within one cell. For any fixed phase the m residuals form an arithmetic progression of this spacing with midpoint within π/(km) of zero. Summing the geometric series gives modulus sinc(π/k)/sinc(π/(km)) with argument that midpoint. For k=13 the product therefore has real part at least sinc(π/k)² cos(2π/(km)). This gives visibility above .960577 using four fresh random bits per station and a four-bit outcome register. It requires up to 208 phase corrections per station. The outcome alone does not encode the seed.

For comparison the specific unshifted equal-cell nearest-center scheme with k≥2 has worst real product cos(2π/k), approached at two like-signed cell edges. It first reaches the target at 32. This is not a converse for arbitrary deterministic controllers. The checker bounds π by alternating sums for 16 atan(1/5)−4 atan(1/239) (the tangent addition formula gives tan of one quarter equal to one in the first quadrant), then uses alternating sine and cosine bounds. All comparisons use fractions.

## LPF3 · CONDITIONAL · Direct transfer to the delayed test

Return to [688](../phase-688-delayed-tags/FINAL-MEMO.md) without probe rounds. Require complete access to the specified outgoing registers, known unitaries, fresh independent shifts after program preparation, independent incoming visibility at least .98 including correction delay, and all DTC source, timing, loss and signed-mask assumptions. The logical diagonal corrections commute with mask phases. Matched masks cancel. Averaging the new seed and bin outcomes preserves ZZ and ensures XX≥.96 on every intact matched candidate conditional on previous history. A fresh uniform logical end stays uniform under each product phase rotation. Do not feed bin data into routing. Hence the same scored transfer applies even for predictably changing program states. Complete all correction before free settings and include it in the timing budget. At toggle .9200–.9201 and match floor .99 the exact 688 vertex replay yields miss below 10^−16 at local false rejection ≤10^−6 over 33333 rounds and at most 99999 emitted signal electrons. Auxiliary readout and control resources are additional and unpriced.

This bypasses the need to infer joint trace distance for this channel. It does not estimate that distance. A hidden register copying the logical bit can erase coherence while leaving accessible local monitor outputs unchanged. The theorem requires control of the relevant relative unitary.

## OPEN

Characterize the accessible part of the outgoing algebra needed for correction when some program modes are lost. Price spectral resolution, switching and seed independence in a continuum apparatus. The result does not certify physical feasibility or priority.
