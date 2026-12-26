# Which five-mode memories can protect the optimum?

## Record check

13 December 2026. [Decision and revision](../03-research/phase-039-training-cost/DESIGN.md#moving-the-required-plane-before-the-wait), [screen](../03-research/phase-039-training-cost/bibliography/), [context](../01-context/), [routes through 039-340](../05-meta-and-planning/ROUTES-INDEX.md), [GNE1–4](OFFSET-OPTIMUM.md), [GND](FIVE-OPTIMUM.md). Reopen 039-340 by allowing a fixed passive encoder across the five physical storage slots before the wait. It can be built into the capture isometry. Keep the GNE source, one particle, one common visible vacuum, no path announcement or auxiliary memory, fair signs and questions, initial transmission .8 and one measurement after disclosure. A unitary here is free in the mode budget only. Its duration, drive and errors require calibration.

**CITED.** Bény, Kempf and Kribs, [Quantum Error Correction of Observables, Theorem 9, p. 10](https://arxiv.org/pdf/0705.1574#page=10), give the general commutator criterion for correctable algebras. The proof below derives the requirements for two delayed reports, counts the required outputs and retains the passive input constraint. No priority claim for the correction principle.

## GNF1 · PROVED · Reduction to two sharp decisions

In GNE's scaled units put $R_*=26+z$, $z=\sqrt{45}-1+4/(\sqrt{45}+1)$. Let $0<q\le1$ be uniform independent extra survival and let $\mathcal N$ be a fixed trace-preserving quantum channel from the surviving five-dimensional one-particle space to itself. The vacuum is unchanged. No outcome or decoding depends on which loss mechanism produced it. The success ceiling is
$$
 P_*(q)=\tfrac12+qR_*/115 .
$$
Any late effects pull back through the channel to effects in the noiseless experiment. Independent loss scales signed differences by q. These facts prove the ceiling.

**Equality.** Let K be the common capture contraction before this channel and before the extra loss. Fix deterministic optimal vacuum replies by linearity. Restrict to the eight signal modes. In the initial support of K the two particle effects satisfy $0\le E_i\le K^\dagger K\le I$. For equality replace them by the positive spectral projections of the signed compressions as in GMS1. This cannot increase the already optimal reward. The support must then be the full five-dimensional optimal support of GNE3. At that point both compressed contrasts are invertible. The first two H directions have positive definite compression by GNE3 at $r_*$, the corresponding J eigenvalues are $\pm4r_*$, the third ray has both values four and the fourth-path eigenvalues are ±5. Equality of each binary trace maximum forces the original effects to equal those same sharp projections. Since their ranges span the support and both are below $K^\dagger K$, K is isometric there. Thus deliberate partial capture cannot restore equality through a noisy memory.

In the resulting logical basis, group the fourth-path qubit, the GNB2 ray x (replies +,−) and the two rays y,w (both +,+). With the notation of GNE3 the letters x,y denote the normalized sum and difference of u and the mixed ray. Then the required projections have the form
$$
 P=p\oplus 1\oplus I_2,\qquad Q=l\oplus 0\oplus I_2 ,
$$
where p and l are the positive projectors of the two fourth-path contrasts. Their Bloch vectors have dot product $-7/25$, so they neither commute nor have a common eigenvector. On the span of x,y,w only the distinction of x from the other two matters. The fourth **input** path must be retained. Its placement among the physical slots is a free choice of isometry.

## GNF2 · PROVED · An exact criterion for general five-output noise

For Kraus operators $F_a$ of $\mathcal N$, equality in GNF1 holds if and only if one can choose a common encoded basis in which every $F_a^\dagger F_b$ belongs to
$$
 \mathbb C I_2\oplus\mathbb C\oplus M_2(\mathbb C).
$$
Indeed if an output effect recovers a projection, its expectation is one on every image of a state in the yes subspace and zero on every image of a state in the no subspace. Each individual Kraus image must lie in the corresponding one or zero eigenspace, by summing nonnegative deficits. Thus the yes and no images are mutually orthogonal even across different Kraus indices. This is exactly commutation of every product with the input projection. Conversely those orthogonal image spans allow an output projection giving the required pullback for that question. Both questions use the same encoding but can use different measurements. Commuting with P and Q requires the stated block structure. Off-diagonal blocks from the qubit to the classical rays would produce a common eigenvector. Within the qubit two distinct nonorthogonal rays force a scalar, and the other two reply classes must be separate.

**Output dimension matters.** On the qubit the products restrict to $\alpha_{ab} I_2$. The Gram matrix of all Kraus images of an orthonormal pair is $\alpha\otimes I_2$ up to ordering. Their output span has dimension $2\operatorname{rank}\alpha$. The two other reply classes each need at least one nonzero output dimension orthogonal to each other and to this span. Thus $2\operatorname{rank}\alpha+2\le5$, forcing rank one. All restricted Kraus maps are proportional to a common isometry by the rank-one Gram relation and trace preservation. The logical qubit must propagate isometrically conditional on survival, while the two identical-reply modes can lose their mutual distinguishability. A single protected qubit without the two orthogonal reply classes would be insufficient.

## GNF3 · PROVED · Phase noise and the encoding

Assume each physical basis population is preserved for all inputs. Then every Kraus matrix is diagonal since each basis state stays pure in the same ray. Write $\mathcal N(\rho)_{ij}=G_{ij}\rho_{ij}$ with $G\ge0$, $G_{ii}=1$, the Gram of the diagonal Kraus amplitudes up to conjugation. Conversely a Gram factor gives such a channel. Set $v_{\max}=\max_{i<j}|G_{ij}|$. Then
$$
 P_{\rm opt}(q)=P_*(q)\quad\Longleftrightarrow\quad v_{\max}=1 .
$$
Two physical indices have equal joint eigenvalues for all diagonal products $F_a^\dagger F_b$ precisely when their unit amplitude vectors have identical outer products, equivalently coincide up to phase. This is exactly unit visibility. If no pair has unit visibility, the joint eigenvalues distinguish every index, so the commutant is diagonal. It cannot contain the required noncommuting projections, even after changing the encoding. Compactness of the finite contraction and effect sets makes the inequality strict.

For sufficiency put the entire fourth-path qubit on a unit-visibility pair and correct its known relative phase at decoding. Route x,y,w to the three remaining slots in any order. Their populations suffice. Unwanted cross coherences drop out of a block-diagonal readout. The other three slots need no mutual visibility. This uses no extra particle or flag. On this channel the strict advantage persists exactly while $q>32/R_*$, regardless of the phase of the former fourth-path slots. No infinite storage lifetime follows.

**A usable bracket away from perfection.** Use a highest-visibility pair and optimally align the protected axis as in GNE4. Let $\lambda=\lambda_{\min}(G)$. For the globally optimized raw score before q,
$$
 16+z+2\sqrt{16+9v_{\max}^2}\ \le R_{\rm opt}
 \ \le R_*-\lambda(R_*-32).
$$
For the upper bound split $G=\lambda I+(1-\lambda)G'$ with $G'$ another correlation matrix if $\lambda<1$. The first term fully dephases in the slot basis, permitting only an early classical report, and the second is bounded by GNE2. At $\lambda=1$ use the first term alone. The lower bound is one construction. No necessity for that construction's visibility threshold is asserted. For singular G with $v_{\max}<1$ the strict equality test is stronger than this upper bound.

## GNF4 · PROVED · The old timing data do not determine the new limit

Let $S(V)$ have unit diagonal and real off-diagonal V. In the old placement, store x,y,w on slots 1–3, and the fourth path on slots 4–5. Compare the two correlation matrices
$$
 G_A=\mathbf1_3\mathbf1_3^t\oplus S(V),\qquad G_B=I_3\oplus S(V).
$$
Both are physical. The original readout measures populations on the first three slots and the same damped qubit on the last two, so the two channels agree on all those report laws. This comparison allows dephasing within the first three slots because the old protocol used only their populations. Full process tomography would distinguish the channels.

On A, swap the logical qubit with two of the first three physical slots and route the displaced classical replies to slots 4–5. GNF3 attains the global ceiling at every V. On B, $\lambda=1-V$ and every passive encoding obeys $R_{\rm opt}\le32+V(R_*-32)$. For $q=.999$ strict advantage requires $V>(32/q-32)/(R_*-32)\simeq .141029$ on B. At $V=.1$ the optimized A success is about 77.99557 percent, whereas even the B upper bound is below 77.8180 percent. The early benchmark is about 77.82609 percent. Thus the old visibility alone does not decide whether re-encoding can restore the advantage.

## GNF5 · CONDITIONAL · A same-device waiting test

Use the [GNE source and controls](OFFSET-OPTIMUM.md) with initial transmission .8. Independently inject each slot and check populations, loss and leakage. Use balanced superpositions of each of the ten slot pairs and interference measurements in two quadratures to estimate their complex visibilities conditional on survival. Test that the channel is stable, linear on the one-particle states, independent of the request and consistent with the assumed population model. Calibrate the encoder and decoder, including added latency, relative phase and loss. Do not infer off-diagonal transfer from charge counts. The ten calibration settings are separate from the one-shot decision. All blank events count in the final trials.

For a fixed hold choose the original pair with $V\le.1$, and require a different pair with visibility at least .995 and independently calibrated uniform $q\ge.999$, including routing overhead. The GNF3 construction then gives success above .77979. The old fixed placement with the GNE4 decoder has success below .76305 even at $q=1$ for its optimal mixing amplitude. Compare the rerouted decoder with the early benchmark $1/2+32/115$ and the old placement on the same calibrated device. Freeze cut .779 before data. With at most .0001 residual absolute success error per arm beyond these envelopes, both margins exceed .00063. With 16,000,000 independent launches per arm plus calibration the one-sided error is below $\exp[-32000000(.00063)^2]<.000004$ per arm. Use .000012 for the three-arm union bound conditional on calibration. Calibration failures require their own error accounting. A high early result challenges the model or isolation, a low rerouted result challenges implementation within tolerance.

For illustration, if the original pair has exponential visibility with $T_2=1$ ns and another pair remains protected, at 100 ps the old visibility is $e^{-.1}$, already below the GNE4 threshold for q .999. The rerouted ideal value holds if q remains .999. The proposed low-visibility discrimination test at .1 would require a longer hold for that exponential law. Neither example measures a lifetime.

## Reproduction

The GNF block of [verify.py](../05-meta-and-planning/verify.py) checks the scalar comparisons and trial budget by rational enclosures. The channel and equality arguments are analytic. The channel completions and control values were selected after the earlier timing analysis. No experimental data or independent priority determination.
