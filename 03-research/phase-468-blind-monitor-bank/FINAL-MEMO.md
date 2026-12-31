# CLOSED · No finite universal bank of linear field modes

## Record check

[467-1](../phase-467-field-witness/FINAL-MEMO.md) reopens for pulse-independent monitoring. [Search](bibliography/). Priority OPEN. The real cross-space construction and simultaneous monitor constraints were added after the two-lobe design. The proof is for a fixed finite bank, not an unrestricted field POVM.

## BMB1 · PROVED · Two pulse spaces with a uniform cross term

Fix θ>0 and the continuum setup of [HTC1](../phase-466-hidden-thermal-cost/FINAL-MEMO.md) with r writer and r reader modes. Allow full joint quantum access also to m arbitrary known orthonormal outgoing field modes. They may depend on the carrier but must be chosen before the unknown pulse. Reserve disjoint successive open subintervals A,B of the early gate. Put n=4r+6m.

For real pulses let J denote the bilinear polarization of HTC2's J_θ. It is one half of the real inner product against the full-line multiplier p(e)=1/(1+exp(|e|/θ)), by Fourier conjugation. The map from a smooth compact real function on A to the restriction of that multiplier's output on B is injective. In fact exponential decay of p gives a holomorphic extension to a strip of positive width by absolute convergence and differentiation on smaller strips. Zero on B forces the function to vanish everywhere, and p is strictly positive.

Choose n+1 orthonormal smooth real functions a_i supported inside A. Their linear functionals J(a_i,·) on real smooth compact tests in B are independent by the preceding injection and density. Hence there exist smooth real b_j supported in B with J(a_i,b_j)=δ_ij by surjectivity onto the finite coordinate space. For x on the real unit sphere S^n put

    a_x=Σ x_i a_i,     b_x=Σ x_i b_i / ‖Σ x_i b_i‖,
    g_±=(a_x ± b_x)/√2.

Both component maps are continuous and odd. The denominator is positive and bounded above by a finite constant L on the sphere. Thus J_θ(g_+)−J_θ(g_−)=2J(a_x,b_x)≥2/L uniformly. There is no claim that L stays small as the bank grows.

## BMB2 · PROVED · Exact blindness of the enlarged algebra

Use the HTC1 couplings of early power b=α²/ν² for g_±. Their cumulative squares agree at each time, so all survival factors agree. The couplings on A coincide and those on B have opposite signs. Write β_B for the plus coupling on B and let h_B(t)=β_B(t) exp(−∫_{start B}^t β_B²/2) be its emitted shape from the start of that interval. Impose zero overlap of h_B with each monitor restricted to B. These are m complex odd conditions on x. In particular all measured early monitor rows now lose their entire dependence on the memory arriving at B.

More explicitly, split each monitor row into its early and remaining time pieces. On each early subinterval the field-to-field map starting with zero initial memory is the identity minus a Volterra kernel proportional to β(t)β(s) with survival between s and t. It is independent of the local sign. Pull the monitor back through just these diagonal early blocks (identity on gaps) to obtain a field input vector d_j. These vectors are even in x. The omitted cross term from A to B and the memory contribution on B are proportional to the tested overlap with h_B and hence vanish. The writer contribution on A is identical for the two signs. No measurement has been replaced by an independent classical sample.

The remaining evolution, including all late pieces of monitors, acts on the memory at early exit and on later incident field coordinates. Its coefficients do not depend on x since the early survival is fixed and the late writer is chosen as in HTC1. Let l_j denote its incident field rows, at most 2r+m, including any free-field parts outside the early gate. Thus the only sign-dependent input coordinate in the enlarged output is the early writer's g_±. Require in addition

    ⟨b_x, f_θ d_j⟩=0,       ⟨b_x, f_θ l_j⟩=0

for all indicated vectors, with f_θ the thermal Fourier multiplier. These are m and at most 2r+m complex odd conditions. The ordinary inner products with b_x vanish as well: l_j has disjoint support, and on B the isolated field map takes its normalized capture mode b_x to a multiple of h_B by the two-by-two unitary decomposition. To verify the latter, its terminal memory row is proportional on the field side to b_x by the HTC1 integral, and its field column from initial memory is −h_B. Applying the full unitary to the adjoint terminal memory row yields zero outgoing field. Thus the tested overlap suffices.

All conditions are continuous on the sphere, including the Volterra rows by boundedness on the finite pulse spaces. Splitting real and imaginary parts gives at most n real odd constraints, so they vanish simultaneously by BMB3. At such an x the joint incident field list (g_±,d_j,l_j) has identical ordinary Gram and thermal covariance for both signs. The g_± occupations are both 1/2 by reality. Applying the quasifree moment argument of HTC1 proves equality of the entire terminal-plus-bank channels on all independent register inputs, even with retained ancillas. Both implementations have identical action, transfer and pointwise coupling intensity. An arbitrary fixed finite collection of banks can be treated by taking their span.

## BMB3 · PROVED · Odd constraint lemma

Here is the classical Borsuk–Ulam argument in the form needed above. A nonvanishing odd map S^n to real n-space would normalize to an odd map into S^(n−1). Triangulate the source by the boundary of a cross-polytope, radially identified with the sphere, and take sufficiently many barycentric subdivisions. At each vertex label the largest absolute coordinate of its image by signed index, breaking ties by smallest index. Labels are antipodal. By uniform continuity no edge has opposite labels since such images are at least 2/√n apart. Thus the labels give an equivariant simplicial map into the boundary of the n-dimensional cross-polytope.

Over the field of two elements take nested coordinate spheres in the source and one closed hemisphere chain per dimension, starting with one vertex. Each hemisphere boundary is the previous hemisphere plus its antipode because interior faces cancel. Their images c_j obey ∂c_j=(1+T)c_{j−1}, where T is the antipodal action, and c_n=0 by dimension. Degenerate images are zero in the simplicial chain map (the two surviving boundary faces of a single repeated vertex cancel). On target chains ker(1+T)=im(1+T) since all simplices occur in free pairs. Descend from c_n=0: if c_j=∂b_{j+1}+(1+T)b_j, then (1+T)(c_{j−1}+∂b_j)=0, giving the same decomposition one dimension lower. At dimension zero this forces even augmentation, contradicting the single image vertex. Fewer constraints can be padded by zero.

## BMB4 · NO-GO · Thermal cost from fixed finite access

The uniform HTC2 expansion on these two finite-dimensional pulse spaces now gives a deficit difference of magnitude at least α²/(Lν²) for all sufficiently large ν with v occupied. The solution x may depend on ν. All pulse controls satisfy common finite first-slew bounds for this fixed bank size. The [check](checks/) tests the two-visit sign algebra and constraint counts on [fixtures](experiments/bank.txt). The infinite-dimensional separation follows from the proof.

Thus even complete joint tomography of any fixed finite bank fails uniformly over the unrestricted pulse class. For each specified distinct pair, their early emitted shapes are orthogonal before the common capture-to-emission distortion, so the tailored construction of FWI1 remains available. The quantifiers are different. No finite-bandwidth or minimum detectable gap independent of m is asserted.

## OPEN

Quantify the worst remaining ambiguity as a function of a common pulse bandwidth or derivative budget and bank dimension. A single observable integrating an entire spectral interval is not a single linear CAR mode. The obstruction does not exclude that measurement.
