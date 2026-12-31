# CLOSED · A continuum path network and an approximate preservation test

## Record check

[593-1](../phase-593-finite-fringe-witness/FINAL-MEMO.md) reopens for a one-electron realization. [519](../phase-519-relative-arrival/FINAL-MEMO.md) also uses linear chiral propagation. [Search limits](bibliography/README.md). The varying populations, tolerances and network layout follow design. No priority or device claim.

## CFN1 · PROVED · Energy-independent scattering on a continuum

In units ℏ=1 take L²(R) ⊗ C³_path ⊗ (C³_+ ⊕ C³_−), with common velocity v>0. The generator −iv∂_x on H¹ is self-adjoint by Fourier transform. Add a bounded compactly supported Hermitian matrix potential, retaining this domain by bounded perturbation. For a desired rail unitary U choose a Hermitian spectral logarithm K with exp(−iK)=U and norm ≤π. On a length L slab take V(x)=v K w(x) for a nonnegative smooth profile of integral one supported in the slab. Along characteristics the internal evolution solves dψ/dx=−iK w(x)ψ. Hence asymptotic transmission with common free propagation removed is exactly U for every energy. The formula first holds on smooth packets then extends by density. Ordered disjoint slabs multiply their unitaries. For example w=2 sin²(πx/L)/L inside and zero outside is C¹, sufficient here, with peak potential ≤2πv/L and derivative ≤2π²v/L². The general construction permits a full matrix of local couplings, with no nearest-neighbor layout assumption.

Take any normalized incoming envelope with smooth energy support compactly inside (0,∞). With a zero-temperature sea filling all negative energies in all channels the stationary scattering operator commutes with the occupied projection. Thus the transformed covariance is the same sea plus the projector onto the transmitted extra orbital, by unitary conjugation. Ideal counters project onto positive-energy outgoing rails over the complete scattering event. A rail projector on the excess orbital gives its occupation probability: the sea has no population there and only one extra particle is present. Finite detector gates, thermal counts and curvature of dispersion are excluded. No compact temporal support is assumed.

## CFN2 · PROVED · Six analyzer settings with varying input labels

Use the three [FFW3](../phase-593-finite-fringe-witness/FINAL-MEMO.md) plateau intervals of length 1/4. For local coordinate t in [0,1] set z(t)=0.02 sin(2πt). In path i prepare the conditional internal state

    ξ_i(t) = √((1+z(t))/2) v_i^+ ⊕ √((1−z(t))/2) v_i^-.

Use the same envelope on all paths. If G_s is the three-by-three matrix with diagonal 1 and other entries s/2, take v_i^s=√G_s e_i. The eigenvalues are 1+s and 1−s/2 twice. Thus each v_i^s is a unit vector. On the two unsampled gaps interpolate the neighboring endpoint vectors by normalized linear interpolation. This defines a norm-continuous family with nonconstant record populations even on the sampled intervals.

Concretely inject the label-dependent sector amplitudes into the first rail of each sector. A fixed block unitary on each path and sector sends the first basis vector to v_i^s, e.g. the real reflection across the orthogonal complement of e_1−v_i^s (identity if zero). For calibration use one path and undo that path's sector rotations in a downstream analyzer. Count sector and whether the output is in its first rail. This measures the commuting P and Q tests of FFW1. For fringes inject a coherent equal superposition of the two selected path inputs with independently chosen labels. Apply the sector sign on the second path and a path Hadamard separately on every matching rail. The signed output mean is the real overlap with that sign. All operations are CFN1 matrices. The three calibration and three interference choices count analyzer settings, excluding continuously programmable source preparation. Assume independent repetitions and stable relative phases. A static scattering model compares settings across trials. It does not prove lossless fast reconfiguration of a filled sea.

For any sampled pair from different groups the mean is

    [√((1+z_i)(1+z_j)) + √((1−z_i)(1−z_j))]/4 ≥ 0.4998.

Indeed the square of twice this expression is (1+z_i z_j+√((1−z_i²)(1−z_j²)))/2 ≥ 1−0.02². Calibration has zero failure and mean paired sign product at most 0.02². With the same thresholds and counts as FFW3 the ideal miss probability is below 0.005 by the [check](checks/rail.py) using the bounded-mean tails. This is a predicted distribution.

## CFN3 · CONDITIONAL · Even state-specific approximate preservation suffices

Let a competing common family of branch repairs send each branch to a normalized output in a common enlarged environment, with the same two sector projectors and Q_i tests. Allow arbitrary hidden multiplicity. Require only that on the sampled label population the output Q failure h' satisfies E[(h'−h)₊]≤10⁻⁶ and output sector mean z' satisfies ‖z'−z‖₂≤0.005. Expectations here use equal group mixing. No operator commutation or exact sector conservation is required of the competitor. For coherence scores use overlaps of the joint output purifications, retaining any environment carrying path information. Each label has one repaired vector independent of the partner. Assume the extra tolerances as constraints on the allowed competitors. The six settings do not validate an unknown repair device.

The projected part of FFW1 only uses that projected vectors lie in the stated subspaces. Apply that proof directly to the outputs. With FFW3's simultaneous confidence event, ‖z'‖₂≤√0.065+0.005<0.260 and the projected mean is below 0.438. Also E√h'≤E√h+0.001 by subadditivity and Jensen, and E h'≤0.00054+0.000001. Thus the mixed and omitted terms together cost less than 0.032 by FFW2. Every such family has mean cross-group visibility below 0.470 whereas the measured individual strategy certifies at least 0.472. Taking the pair optimum over the same admissible class gives a μ²-average deficit at least 0.00075, since the sector sign preserves the two tests and each pair can use any feasible common family. The other pairs give nonnegative loss by definition. Exact commutant repairs retain the stronger FFW3 certificate of 0.0015. The joint confidence event is unchanged. The [receipt](experiments/rail.txt) covers ideal power, not unknown systematic bias.

## CFN4 · PROVED · Changing the retained algebra removes the gap at either extreme

For this family with a fixed pure envelope keep only the sector algebra generated by P₊,P₋. Each branch may rotate its normalized components to the same fixed vector within each sector, simultaneously attaining the sum of products of sector norms for every pair. Cauchy–Schwarz in each sector gives the matching upper bound. These rotations can be chosen measurably by finite-dimensional basis completion. At the opposite extreme keep the entire six-rail matrix algebra including inter-sector coherences. Repairs then act trivially on the internal factor, so for the common envelope all pair overlaps are bounded by their original moduli and identity attains all. The sector sign is no longer an allowed repair there. The positive gap belongs to the intermediate block algebra. Enlarging the retained algebra restricts both the pair benchmark and the joint strategy, so the difference need not be monotone.

## OPEN

The record rotations and source preparation could share calibration errors. In particular an inverse analyzer can pass its own preparation even if both implement the wrong vectors. Determine which independent settings certify the required Gram geometry at a finite cost and whether the current shot budget survives.
