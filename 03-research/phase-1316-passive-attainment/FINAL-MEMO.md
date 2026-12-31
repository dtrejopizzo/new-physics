# CLOSED · Abstract equality versus adaptive orbital counts

## Record check

[Coverage](bibliography/). AR1302A attains 1/4 in a Slater POVM relaxation. CI1315D's reference to this construction must be read only in that relaxation. We test direct counts and give a realizable lower bound for the larger streaming class. DERIVED. Mixer selected during analysis.

## PA1316A · PROVED · Equality forces balanced matching planes

Use SI1300A with L≥3 and 0<r<1. A normalized leaf is a simple L-vector with coefficients a_j,b_j in complementary words, v_j=2|a_j b_j|, c=2^(1−L). Equality of the Fisher trace with c r² requires equality almost everywhere in AR1302A because each integrated slack is nonnegative. Write x=rΣv_j cos β_j for the offset phases in that proof. Equality requires

Σ v_j sin² β_j = 1−(x/r)².

Weighted Cauchy and Σv_j≤1 force Σv_j=1 and constant cosine on the support. Thus |a_j|=|b_j| for all j. If the common cosine has magnitude one, the left side vanishes. The actual trace integrand is then zero whereas c r²(1−x)>0. More explicitly the last AR1302A inequality uses r²−x²≤r²(1−x²), forcing x=0 since r<1. All supported sines therefore have magnitude one. Equality in Σv_j² sin² β_j≤cΣv_j sin² β_j forces each nonzero v_j=c.

Choose any supported word A. The determinant bound of CI1315A is saturated, so every eigenvalue of the compression of the A projection is 1/2. In the A and complementary coordinates an orthonormal frame for the occupied plane is consequently [I;U]/√2 for a unitary U after a column basis change. Replacing one row of A by one complementary row gives a minor of modulus 2^(−L/2)|U_ij|. Every nonzero word coefficient has modulus 2^(−L/2), so U is monomial. The plane is spanned by balanced superpositions on disjoint pairs with arbitrary phases. In particular its orbital projector has diagonal 1/2.

## PA1316B · PROVED · Explicit direct mixer

At the common zero phase for L=3 use the real symmetric conference matrix V with indices 0 through 5. The diagonal vanishes, off-diagonal entries meeting index 0 are +1, and on the remaining indices use +1 for differences ±1 modulo five and −1 otherwise. The [enumeration](checks/local.py) checks row orthogonality, each row having squared norm five. Apply a phase i on input orbital 0 and count in V/√5. Exactly one word of each pair contains that orbital, so all complementary products are imaginary. Every probability at zero is 1/20 and the local Fisher trace divided by r² is

(1/10) Σ_Y Σ_A |det V[Y,A]|² |det V[Y,Aᶜ]|² / 5⁶ = 416/3125.

Both sums run over triples. The factor includes both orientations of each pair. This legal passive measurement can be repeated while ignoring storage. It certifies a lower bound, not optimality.

## PA1316C · PROVED · Attainment in the relaxation

For clarity the SI1300C construction uses all perfect matchings with weight 1/L! per product vector, resolving the transverse sector in X bases with one Y basis per matching. Each word belongs to L! sectors and all complementary products are imaginary at zero. Hence the POVM sums to identity and attains c r² by A's equality conditions. This is different from choosing one matching and measuring its full Fock basis, which also produces nontransverse outcomes.

## PA1316D · NO-GO · Direct sequential counts

Allow any ordered projective occupation tests on the 2L orbitals, with arbitrary passive basis changes on the remaining orbitals conditioned on earlier results. Counted orbitals are frozen, with no added modes. Complete all branches, which cannot lower Fisher information. The resulting basis consists of simple leaves. If the ceiling were attained every leaf would satisfy A. A mixture cannot evade this by revealing its random seed.

Let v be the first tested unit orbital. Averaging the orbital projectors of leaves in the occupied branch gives

P_v + (L−1)/(2L−1) (I−P_v).

Indeed these leaves resolve the identity on the sector with v occupied, so the normalized trace of each one-body test equals its uniform occupation average there. Since every leaf has diagonal 1/2, |v_i|²=1/(2L) for each i. Let w be the second tested orbital on that branch. With both occupied the same average is P_v+P_w+(L−2)/(2L−2)(I−P_v−P_w). Thus w too is flat in modulus. The sector is nonempty since the input is faithful.

Gauge v to constant positive entries. Any matching plane containing v must be constant on each matched pair. Since it also contains w, each pair lies within an equal-value class of w. If any class has odd size no leaf is possible. Otherwise w is nonconstant by orthogonality, so some class has size at most L. On that class the restriction of each leaf plane has dimension half the class size. A stronger common obstruction follows from the class indicator vectors: every leaf plane contains every such indicator. With three or more classes this forces an extra common occupied direction beyond v,w. But the average projector above has eigenvalue one only on span(v,w).

With exactly two classes, flatness and zero sum force opposite phases and equal sizes L. Odd L is excluded. For even L≥4 each leaf has exactly L/2 particles in the first class because its basis is supported pairwise. Yet the both-occupied sector contains the two normalized class indicators together with L−2 extra orthogonal orbitals supported in the first class and orthogonal to its indicator. This gives L−1 particles there, contradicting completeness. Thus direct adaptive counts cannot saturate for any L≥3. At fixed L and phase the deterministic finite trees form a compact family by parameterizing each node by a unitary on the remaining modes. Leaf probabilities stay positive and the objective is continuous. The direct maximum is therefore strictly smaller, with no numerical gap claimed.

## OPEN

For the full passive streaming class at L=3 the certified local interval at zero is [416/3125,393/560]. The lower endpoint is a construction. The upper endpoint follows from CI1315C. Neither is asserted sharp. The direct obstruction does not cover ancillary dilations, recycling measured modes or retained memory. Determine whether those resources implement the matching POVM or exceed its trace with multiple copies.
