# A batch-uniform lift from balanced omissions

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [CH](REVERSE-CUT.md) near the local obstruction by using a common exact intersection and repairing one- and two-site functionals. Unlike [AD](LIFTED-TRACE.md) the residual projection can involve any flag and partner combinations. The budget example and loose constant were chosen after the argument. [Arithmetic audit](checks/uniform_lift.py), [output](experiments/uniform_lift.txt).

## AP1827CI · PROVED · Uniform estimate

Use [AB](TRACE-REPAIR.md) at η=4/5 with N sites and missed projection R of rank 2N. Choose one balanced orbital u_i per site in arbitrary local branch bases. Set

    D = Σ ||(I−R)u_i||².

Choose any rank N projection P in ran R orthogonal to every u_i, possible by dimension. Let T_i be its local trace and G=Σ T_i(3−T_i). Then

    √J ≤ √(5/9−G/(480N)) + C √(D/N).

Here C=10⁶/σ is independent of batch, geometry and ranks. Define σ as the minimum of 1 and the smallest positive singular values of the following two fixed real maps on one and two sites. Domain is number-preserving Hermitian columns with full center state norm, codomain the direct sum of column spaces with that norm. The maps list the commutators with each local u annihilator. Null columns are identified. These maps are well-defined by downward closure of support and nonzero by testing local number. Branch rotations give isometries. See the explicit constant below.

### Local descent on the kernel

Work on either one or two sites, ordering the u modes first. Write A for projection onto their joint vacuum, identifying the remaining space with the triples. For each subset S let a_S be the ordered annihilation product extracting its sector, so A a_S extracts the S coefficient including its fermionic sign. For a Hermitian column X in the kernel put C(v)=A Xv on supported vectors. Commutation on support implies A a_S Xv=C(a_S v). Moreover

    ⟨Aw,C(v)⟩ = Σ_S (−1)^|S| ⟨a_S w,X a_S v⟩

by expanding the vacuum projector. This form is Hermitian. In particular C on ker A within support is orthogonal to the projected support.

Use the orthogonal center eigenbasis at each site consisting of vacuum, singles u,z,b,e and pairs ab,ce, with u,z the balanced combinations of a,c. Nonzero vacuum projections of these words are mutually orthogonal, including the two projected pairs proportional to zb,ze. Define X' on projected support by X'Av=C(v) for products of these words with nonzero projection. Its supported block is Hermitian by the identity, so extend by adjoints. For every supported v the supported part of C(v) agrees with that of X'Av. For each basis word v, a_S v is zero or proportional to another basis word, since removing u from a pair leaves a partner. Consequently

    ||X'||²_triple ≤ ||X||²_full

by summing squared sector norms with the center probabilities. Indeed the triple density is the sum of the sector partial densities, and only components with zero projected input are dropped.

### Matching the ideal functional

Start in full columns with the physical score functional minus AB's commutator tests using P, embedding each triple donor as identity on the omitted modes in the graded sense. These tests vanish on retained observables. Split into local terms and unordered transfer edges. On the kernel on the corresponding sites each term equals its triple functional on X'.

For the tangent this follows by the sector identity on supported matrix elements and partial tracing the tangent. For the commutator, each donor B lowers number and maps triple support into itself (partner removal or flag removal with a swap). For each sector input w=a_S v, the first order pairs BAw with C(a_j w) for a remaining orbital j, so only supported components matter. The second pairs a_j† BAw with C(w). If Aw vanishes so does the pairing, otherwise C(w)=X'Aw on these basis words. The two odd factors have cancelling sector signs. This proves the assertion also for off-site rows. It avoids assuming X commutes with creation on unsupported columns.

Project each full functional orthogonally onto the local kernel in the real state norm. Its norm is at most the corresponding triple functional norm by descent. The difference is represented by a list of commutator tests with summed squared norms at most the original functional norm squared divided by σ², using the finite-dimensional singular decomposition. Projection preserves site charge sectors by covariance under independent number rotations. Local projected functionals are centered since the identity belongs to the kernel. Distinct edges and local terms are therefore orthogonal, including after embedding with identity spectators. Equivalently slice X against the spectator state, a contraction by Cauchy. Thus the mean squared norm of the projected sum is at most η²(5N/9−G/480) by AB.

### Repair without a factor of N

Write w_i=(I−R)u_i. On retained tests the correction for u_i equals the correction for w_i. Use the minimum-norm correction list, real linear in the functional and covariant under site charges. Denote its i component by B_i. Work in the graded tensor product of state column spaces, splitting each local space into identity and its orthogonal complement. The derivative adjoint for a single orbital at k maps into the centered factor at k because the derivative kills identity. It preserves centered or identity factors elsewhere, up to parity signs. This follows directly from the graded Leibniz rule on homogeneous products. Use the unrestricted column adjoint before restricting to Hermitian tests. Its norm is at most √5 times orbital length by [AQ](GRADED.md).

A local correction is odd at i. For an edge ij the i correction is even at i and odd at j by site parity covariance. Separate the centered and identity parts at i. For each fixed i the centered list has norm at most 1000/σ. Indeed each AB donor has operator norm ≤4 by its multipliers and the commutator formula. Each of nine ordered orbital entries per direction on an edge costs at most 4√5 times its modulus before division by σ. The local score norm is ≤1. Apply Cauchy to the at most eighteen entries and use Σ_j ||P_ij||²_F≤3, counting either orientation, with distinct j orthogonal by parity. After repair these centered terms still have i centered and at most three centered sites. Hence at most three possible i per tensor support, giving norm at most √15·1000√D/σ.

For the identity parts write the test at i as a sum of odd one-site columns at j≠i. Explicitly expand each embedded triple donor in the six supported triple words, extending by zero on other inputs. Each orbital row has at most 36 complex matrix entries bounded by 4. In coordinates with i first, each fixed ordered orbital pair, donor entry, orientation and real or imaginary part of the product of donor entry with routing coefficient has a fixed correction column at j of norm ≤√5/σ. Indeed the elementary test has norm ≤√5 by AQ, and projection to identity at i contracts. Local branch phases are included in donor entries. There are at most 2·9·36·2=1296 such templates. Reordering sites does not change a one-site odd factor with identity elsewhere in the graded product.

For each template the real coefficient matrix H indexed by i,j has operator norm ≤8. Before taking real or imaginary parts it is a fixed orbital submatrix of P or its transpose or conjugate, multiplied on one side by a diagonal of norm ≤4, then stripped of its diagonal. The latter operation at most doubles the norm. Combine the repaired orbitals for each j into Σ_i H_ij w_i. Their squared lengths sum to at most 64D by the Hilbert–Schmidt inequality. Each derivative adjoint now has j centered and at most two centered sites, so total norm per template is at most √2·8·5√D/σ. Summing these bounds and dividing by η fits C. The triangle inequality in the two-axis direct sum proves CI.

## AP1827CJ · PROVED · Nonaligned stress family

Take 20 active copies and seven wholly omitted copies. On the active triples choose arbitrary unit v_i and perpendicular unit d_i. Miss six orthonormal Fourier combinations of the v_i (frequencies 0 through 5 on the 20-cycle), and the twenty orthonormal vectors

    √(1−ε) u_i + √ε d_{i+1}

with cyclic indices. The total missed rank is 54. Use P consisting of those six combinations and the 21 omitted triple modes. Then D=20ε and G=20·.3·2.7. On active sites the missed spectrum is (1−ε,.3,ε,0) for small positive ε, with no fully missed orbital. The second mode may mix flag and partners arbitrarily. CI excludes strict gain whenever

    0 < ε < (G/480)² / (4·27·20·C²),

by rationalizing the square-root gap and bounding its denominator by two. This is a positive existence radius, not a practical tolerance. The family includes perturbations of the BY orientation. General nonbalanced first orbitals, large deficits and the zero-slack case require further work.

## Explicit constant

The replay enumerates all supported inputs and all outputs with one fewer particle for n=1,2 sites. It forms integer commutator rows for √2 u using signed annihilation on input and output, separately in real symmetric and imaginary antisymmetric coordinates. Elimination assigns original right hand sides unit absolute bound and propagates triangle bounds through pivot subtraction, division and back substitution with free entries zero. On the range all discarded rows are consistent. For rank r and largest printed bound B the solution has squared state norm at most 2rB² times the largest squared right hand side since each Hermitian variable appears at most twice. That maximum is at most 2·25ⁿ times the squared normalized output norm by minimum supported weight. The real sectors are orthogonal. The replay checks the product ≤10¹⁶, hence σ≥10⁻⁸. An initial inverse budget of 10⁶ failed this estimate. Binary digit counting replaced unavailable bit_count. Taking C=10¹⁴ certifies ε=10⁻³⁵ in CJ, an extremely small sufficient radius.
