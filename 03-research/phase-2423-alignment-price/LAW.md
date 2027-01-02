# The price of aligning two orbital geometries
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [HS2422F](../phase-2422-hidden-subspace/LAW.md). Keep its full capped shell class, 0<s<1/2, variable 0<b≤1/2, separate pilots, fixed k≥2 and preassigned passive occupations with empty auxiliaries. The lower bound here requires passive counting, not arbitrary joint effects. Constants may depend on s,k.

## AP2423A · PROVED · A relative sign
Use the [PA2420A](../phase-2420-pair-alignment/LAW.md) blocks A,B of dimensions D,L with L between D and 3D and m partner modes for B. For D≥4 use independent uniform signed unit vectors a,c (entries independent signs divided by square root dimension) on A,B. In one copy assign mass 1/4 to vacuum, 1/8 to single orbital 0, 1/8 uniformly to singles 1 through m, and 1/4 each to the pure pairs a,c. Add vacuum coherence t(a±c) with t²=(6D)^(−2s)/64. The Schur condition is 8t²≤1/4. All coefficients lie within 6D and the tail bound holds. Quotient squared separation is 4t². After the RD2417D twirl only the total-two sector depends on the sign. Relative to the sign mixture the change is ±bt² times the two cross-rail transfers a₁ to c₂ and c₁ to a₂ and their adjoints. The sign mixture here is a per-trial comparison law conditional on a,c.

## AP2423B · PROVED · Passive minors
For two distinct outputs f,g put z=f∧g. Write U for the squared norm of z projected onto A on rail one and V for B on rail two. Let H be squared norm on mixed pairs of orbital 0 on rail one with modes 1 through m on rail two. Then UV≤2H. Indeed for each partner j on rail one and l<n on rail two,
    z_{0j} z_{ln}=z_{0l} z_{jn}−z_{0n} z_{jl}.
Square in modulus, bound by twice the sum of squares of products and sum. Each fixed mixed minor at 0 is multiplied by a sum of squared other mixed minors at most one. This uses decomposability. Define H' with rails reversed. By independence and isotropy the mean square change δ_fg of the probability of both clicks is at most
    16 b² t⁴ (H+H')/(DL).
Indeed each transfer amplitude has mean square UV/(DL), and the two real parts cost at most factor eight. In the sign mixture the exact two-click cell has mass at least (H+H')/(64m) from the two single sectors. These input sectors contribute incoherently. Thus its expected squared change divided by baseline is O(b²t⁴ m/(DL)), also if H+H'=0.

## AP2423C · PROVED · All records
Higher click cells have zero change since the perturbation has only two particles. Single occupation means have zero change since a one-body operator cannot transfer a pair. Hence the change of an exact one-click cell at f is minus the sum of δ_fg over other observed g. Let J_f be the squared projection of f on the two distinguished orbitals plus both sets of m clique modes. For every g, H+H'≤J_f by projecting both wedge factors onto that combined space. The one-click baseline is at least J_f/(32m) from single plus vacuum. The empty cell has baseline ≥1/16 and change equal to the sum of δ_fg over unordered observed pairs. Cauchy for the finite sums therefore bounds the expected per-trial KL to the mixture by C_k b²t⁴/D^(3/2), using m=O(√D). Zero denominators carry zero change.

Reveal a,c after setting selection. Conditional on directions, pilots and schedule, compare either sign to the product of the trial mixtures. Average KL adds across N trials. Choose D=ceil(C max(1,(Nb²)^(1/(4s+3/2)))) with C sufficiently large depending only on k,s so that mean KL ≤1/32. By the binary KL bound KL≥2TV² (group on the positive difference set and use second derivative ≥4 in the first argument), triangle and Cauchy give mean sign TV ≤1/4. Nearest-sign testing forces risk at least 3t²/8. The resulting alignment term is min(1,(Nb²)^(−4s/(8s+3))).

## AP2423D · PROVED · Neutral tomography on B
Embed the conjugated pair density T on B isometrically into the antisymmetric tensors by mapping each basis pair to the normalized antisymmetric difference. For independent unit vectors u,v in m dimensions one can sample a bit with mean ⟨u⊗v,T(u⊗v)⟩: measure coincidence on an orthonormal basis of the conjugate span and thin by (1−|u*v|²)/2, returning zero for parallel vectors. This follows by projecting the product onto the antisymmetric space and the two-particle cap.

For each factor independently use the two branches of HS2422D. Coordinate input u uniform on axes has dual m uu*. Flat independent fourth roots divided by √m have dual m²(uu*−I/m). Sum the four independent bit times tensor-dual scores, compressing to B. Expectation is T since the summed single-factor maps restore diagonal and off-diagonal separately and simple tensors span matrices.

For a unit test vector h the quadratic second moment is O(m²). Here are details. Expand flat subtractions using I/m as the average of an independent flat projector and use Jensen. With l flat factors and 2−l coordinate factors the scalar multiplier is m^(2+l). For a pure density g (suffices by linearity and trace ≤1), condition on the coordinate indices J. The probability factor is squared contraction of the slice g_J with l independent flat vectors. The squared test score before scaling is fourth power of the corresponding h_J contraction, possibly with resampled vectors. Hölder bounds their mean product by
    6^l m^(−3l) ‖g_J‖² ‖h_J‖⁴.
Indeed the sixth contraction moment is ≤6^l m^(−3l) times the sixth norm by HS2422D iterated over factors, using the triangle inequality in L³ for sums of squared slice contractions. Averaging J costs a further m^(−(2−l)) since the sum of slice norm products is ≤1. Multiplying by m^(4+2l) leaves m². Finite expansion costs only absolute factors.

## AP2423E · PROVED · Two lines and their phase
Divide trials into a constant number of independent comparable batches. On A use HS2422D–E, on B use D for neutral estimation and PA2420C for exchange. In each block the conjugated anomalous outer product is bounded by its neutral density by the vacuum minor. Use leading R=ceil(D^(2s)) neutral directions per block. The HS2422E net proof applies since both neutral and exchange quadratic variances are O(D), including on projected directions. Taking the line of each fitted exchange product, the expected total squared mass missed inside both blocks is
    O(1/R+D/√N+√(DR/N)/b).
Indeed outside the neutral space use the trace bound, and inside use the perpendicular compression of PA2420D. Zero fits allow arbitrary lines. Exponential failure costs are absorbed by 1/R.

Use independent settings for the final two-dimensional product. Diagonal entries use fresh within-block exchange scores projected onto the fitted lines, variance O(D). For the cross entry use the A wedge e₀∧u with random partner signs and an independent B wedge c from PA2420B. Mix corresponding orbitals with the second output mixing u and the second orbital of c. The filtered matrix score 4DL z C u c* in block coordinates has the desired cross mean by isotropy. For any fixed unit test lines f,g the scalar second moment is O(D^(3/2)). Indeed coincidence is bounded by second-output occupation, the average of the two respective orbital occupations by parity. CP2419E gives weighted partner expectation ≤6/D² and PA2420C gives weighted second-orbital expectation ≤64/(Lm). Hence the second moment is bounded by
    8D²L² [6/(D²L)+64/(DLm)].
Use the adjoint for the reverse entry. PA2420E's conditional fit and pilot division therefore cost O(D^(3/4)/(b√N)+1/(Mb²)). Settings use no fitted direction. Total omitted tail costs O(D^(−2s)).

## AP2423F · PROVED · Uniform rate
Choose D the floor of the minimum of N^(1/(4s+2)), (Nb²)^(1/(6s+1)) and (Nb²)^(1/(4s+3/2)). For large effective budgets all batches suffice. Otherwise use zero. Combining E with C and HS2422C gives squared orbit minimax order
    min(1, N^(−s/(2s+1)) + (Nb²)^(−2s/(6s+1)) + (Nb²)^(−4s/(8s+3)) + 1/(Mb²)).
For Nb² large the slower visibility term is alignment when s<1/4 and hidden support when s>1/4, with equality at 1/4. Neutral or calibration costs may dominate both. This comparison concerns rates, not a thermodynamic transition. No adaptive, energy-constrained or unrestricted POVM optimality is asserted.

## AP2423G · NUMERICAL · Checks
[Controls](checks/control.py) verify finite minor identities, flat dual inversion and exponent ordering. These checks do not establish novelty.
