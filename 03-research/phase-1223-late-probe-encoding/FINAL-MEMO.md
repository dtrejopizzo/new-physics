# CLOSED · A local witness without an independent probe state

## Record check

[Design](DESIGN.md), [screen](bibliography/), [occupied banks](../phase-1222-occupied-port-twirl/FINAL-MEMO.md), [charge lift](../phase-1221-fluctuating-pentagon/FINAL-MEMO.md), [spectrum](../phase-1220-pentagon-loss-audit/FINAL-MEMO.md). Keep the ten-mode pentagon receiver and raw per-launch directional reward R, zero outside the prescribed triples. The question is a late phase-encoding test. It does not certify the unknown phase of a source allowed to see the probe label.

## LP1223A · PROVED · Signal randomization and exact operator

Let the two signal modes S, four active packet modes A and four auxiliary modes B have an arbitrary joint state, possibly correlated with past history. Fix the state before sampling the current private choices. Apply independent fair operations on S: either multiply both orbitals by −1 or leave them alone, and either interchange the orbitals or leave them in place. Forget the two bits. Then apply a fresh uniform quadrature phase exp(iθ) to the second signal orbital. Use the independent B signed permutation and subsequent output permutation with the same history-dependent, classical deletion-only model as OP1222. No current settings or hidden state information beyond the occupied physical subset are supplied to the deletion channel. The receiver uses the same fixed report. Conditional on history, the state and deletion kernel are fixed before current randomization.

The common sign dephases odd against even signal charge. On the odd sector the swap dephases the two X eigenvectors |±⟩=(|0 rail⟩±|1 rail⟩)/√2. On even charge it dephases vacuum against the double by the determinant sign. Thus this average is exactly a rank-one dephasing on S. The four resulting conditional background states need not be Gaussian. Vacuum and double give no mean harmonic since the encoding acts as a global phase there. The two singles give the OP1222 score with opposite signs because their encoded phases differ by π. In particular the source was not required to supply a product state.

Write k,l for charges on A,B. On the active k-sector let H_k be the sum of the two-body reward H over unordered pairs (zero below two), defined by its expectation Tr(H Γ) using FP1221A. Put a=(2+√2)/10, b=(4+√2)/40, h=(a+4b)/6 and g=(a+b)/2. The effective ideal operator on a single-signal X branch is

    ± d_{k+l} [ H_k − h binomial(l,2) I ],

tensored with identity on B of charge l, where d_n=q_n/binomial(n+1,3) for n≥2 and zero otherwise. Here q_n is the probability of retaining three from n+1 occupied outputs under private routing. This follows by applying OP1222B to the unnormalized conditional states. The operator is block diagonal in k,l because the auxiliary average eliminates changes of B occupation subset and the count effects conserve total charge. Thus sign steering of negative auxiliary terms must be priced.

## LP1223B · PROVED · A single local majorant

Define the positive operator L on A by the following blocks in charge order 0 to 4, with Φ the normalized cyclic target:

    h,   h/2 I,   b I+(a−b)|Φ⟩⟨Φ|,   (a+2b)/4 I,   (a+4b)/10.

The effective operator lies between −L and L with identities on S and B. Indeed for the positive term use FP1221B's three-particle determinant argument, H₂≤bI+(a−b)|Φ⟩⟨Φ| and the four-particle trace. These three sector bounds use no Gaussian assumption. For the negative term and l≥2 the maximum of binomial(l,2)/binomial(k+l+1,3) over l=2,3,4 in successive k sectors is 1, 3/10, 6/35, 3/28, 1/14. Multiplication by h places each below or at the smallest eigenvalue of the corresponding block. Since both terms are positive before subtraction, the same L bounds both signs of their difference. This step permits arbitrary initial steering.

For the **unconditional active marginal** σ, write p_k for its charge weights. Under the convex Gaussian null, GW1 as used in FP1221B gives

    Tr Lσ ≤ h p₀ + (h/2)p₁ + g p₂ + (a−b)√(p₀p₄)
            + (a+2b)p₃/4 + (a+4b)p₄/10 ≤ g.

For the last inequality use (g−h)(g−(a+4b)/10) ≥ (a−b)²/4 and both factors positive, then complete the square in √p₀,√p₄. For instance 0.341<a<0.342, 0.135<b<0.136, g>0.238 and h<0.148 give a product above 0.09·0.149 and a right side below 0.207²/4. The other scalar blocks are below g. Thus no assumption on the active marginal after learning the probe sector is needed. The ideal bound is sharp by |+⟩, the PL1220A maximizing Gaussian mixture, empty B and perfect detection. The coherent ideal score a remains attainable with Φ in its place.

## LP1223C · PROVED · Quantitative inference and finite power

Let D(σ) be the infimum half trace distance to convex Gaussian states on the four active modes. Since 0≤L≤aI, comparison with any such state gives E R ≤ g+a D(σ) ideally. The identical finite gate of OP1222C contributes at most 1/2000 in mean, provided independent identical residuals outside the ten packet modes. This coupling works for entangled inputs because commuting the scalar channels through the passive operations reduces the final occupation probabilities to a classical bit channel for any input. No independence inside the ten selected modes is used.

For N=100000, conditional reward range two and the PL1220B exponential argument imply, with probability at least 0.95,

    average_i D(σ_i) ≥ max(0, (observed mean R − 0.0078 − 0.0005 − g)/a).

The σ_i are pre-setting conditional marginals along the realized histories. The bound is on their average distance, not the distance of their average. No data were observed. Under the local null the threshold 0.2474 has false rejection probability below 1/20 since g<0.239. For power let f be the conditional input weight of |+⟩⊗Φ⊗vacuum_B. This ray is an eigenvector of the effective operator with eigenvalue q₂ a. All other eigenvalues are at least −a. If f≥0.98 and q₂≥0.8 at each launch, the finite-gate conditional mean is at least

    a [0.98·0.8−0.02] − 0.0005 > 0.2600.

This gives a margin greater than 0.0078 and hence the same false negative guarantee. These requirements refer to power. The null permits any joint ten-mode state with convex Gaussian active reduction, including vacuum and double probes. The extra two random bits cost no additional shots. The physical switching cost and privacy are not certified.

## LP1223D · NO-GO · Why timing matters

A deletion controller knowing the current phase and routing can retain the favorable triples of PL1220C. Use |+⟩ on S (unchanged as a ray by the two added randomizations), the maximally mixed two-particle active state, empty B and otherwise ideal detection. More explicitly, keep a mixed-sector triple only when its report has projection at least 1/√2 on the current phase. This attack violates the privacy model. To evaluate against the present raw threshold one must distinguish it from the lower threshold of PL1220C.

A decisive counterexample if the source learns **all** settings before commitment is to invert the known network and encoders on a selected three-click determinant. For each phase choose a mixed triple with aligned report when available, or with projection at least 1/√2. Edge 01 has reports −1, i and (1−i)/√2, and opposite-sector reports are their conjugates, so all four quadratures admit this choice. Passive inverse evolution preserves a Slater determinant and its active reduction is Gaussian by restriction. Perfect counting now gives reward at least 1/√2 every time. This refutes soundness under unrestricted advance disclosure. It does not show that phase leakage alone breaks this raw threshold.

## OPEN

Bound limited leakage, imperfect private control and coupling to additional occupied modes outside the packet model. The result is an input-robust witness of local non-Gaussianity in a trusted experiment. It does not prove device-independent contextuality, a universal network advantage or an uncertainty principle.
