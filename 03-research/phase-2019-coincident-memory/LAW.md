# Two captured modes, delayed answers and bandwidth
## Record check
[Design](DESIGN.md), [prior search](bibliography/), [paired model](../phase-2016-paired-fibres/LAW.md), [calibration](../phase-2017-calibrated-rate/LAW.md), [single count threshold](../phase-2018-bandwidth-threshold/LAW.md). The finite constants below were selected after deriving the bounds.

## CM2019A · PROVED · Comparison experiment
Keep BT2018A including its unknown backgrounds and calibrated efficiencies. On each fresh preparation capture one temporal mode per rail with separately chosen complex gates of unit norm in H¹₀[−1,1], each with squared derivative norm ≤π²/4+s. Model efficiency by independent vacuum loss on each mode, preserving the earlier marginal law. Allow arbitrary joint processing of the two outputs with a retained quantum memory and classical feedback before selecting the next gates and off, pilot or signal input. Include final collective measurements. The gate and source choices are classical, fixed before each capture. There is no coherent query to a superposition of gates or access to discarded modes. A single gate can be ignored. The lower bound allows even arbitrary matrix operations after capture, including those forbidden by parity. Count N preparations, up to twice as many modes as in 2018.

For s≥0 set n=N min(s,1)². The minimax expected half trace distance of reconstructed packet projectors is of order log log n / log n for n tending to infinity and bounded away from zero on bounded n. The upper bound follows by tracing out one mode and using BT2018B–C, including the fixed pilot, on the whole continuous class. For coincidences alone, record both bits then ignore one to do the same. Below we prove the converse even with quantum memory.

## CM2019B · PROVED · A paired continuum counterfamily
Fix unit efficiencies, real u=v=1/√2 on the band, empty paired inputs off and a single occupied odd orbital f on signal. On the complement of the paired bands use the same tracial CAR state (one-body operator I/2 there, no anomalous input). This is an allowed even product state: on any finite orthonormal family in the complement use the normalized matrix trace, consistent under restriction. It is an ideal broad background, not a finite-energy source claim. Unlike the vacuum exterior in BT2018D this choice supplies a uniform noise floor even at large gate bandwidth.

Pull gate 1 and the conjugated gate 2 back to the common band by W* as in PF2016B, calling the vectors a,b. Use inner products linear in the second variable. Write P=|f〉〈f| and

    x=〈a,Pa〉/2,   y=〈b,Pb〉/2,   z=−〈a,(I−P)b〉/2,   z₀=−〈a,b〉/2.

The occupations are p=1/2+x and q=1/2−y. The normal cross term vanishes. The anomalous expectation of the two annihilators in order is z: the a-band empty contraction becomes I−P and the partner occupation is zero. In particular |z|≤1/π since ||W||²≤2/π by integrating the squared kernel. In the ordered basis vacuum, first, second, both (first creator before second), parity leaves the diagonal and the vacuum-pair coherence −z in the both-vacuum entry. Indeed the ordered annihilator product sends both to minus vacuum. Its adjoint gives the conjugate entry. The diagonal in that order is

    (1−p−q+d, p−d, q−d, d),    d=pq+|z|²
      = 1/4+(x−y)/2+|z₀|²+2 Re[conj(z₀)(z−z₀)].

For the four-point identity restrict the input to the finite span of f and the paired and exterior gate components. Diagonalize its occupation in a basis containing f. Occupations are independent with probabilities 0, 1 or 1/2. On four basis fields a nonzero expectation requires balanced occurrences by mode. For two distinct paired indices reordering gives the pairing sign and the product of contractions by independence. For one index the only nonzero ordered strings alternate and give occupation or vacancy, equal to the signed pairing sum by CAR (the two other balanced strings with adjacent equal creators or annihilators per side cancel). Unbalanced strings vanish in both expressions. Multilinearity yields the displayed Wick formula after conversion. The simplification uses |z−z₀|²=xy, cancelling the apparent quartic signal term. Thus coincidences include an extra coherence but every signal-dependent entry is linear in P.

## CM2019C · PROVED · Uniform interior and distance
For odd packets the sine-kernel and Dirichlet bounds in BT2018 give

    0≤x,y≤A=min(1,s/7)/(9π),   |z−z₀|≤A.

Here 3π²/4>7 and the odd transform has squared norm ≤2/(9π). The odd parity entries are ≥1/4−A−1/π². The even block has diagonal 1/4±(x−y)/2−xy+|z|². Its least eigenvalue is at least (1/2−1/π)²−A/2−A² by subtracting |z| and minimizing on [0,1/π]. Consequently every signal density is ≥μI with μ=1/100 for all s, and μ=3/100 for s≤1/25.

Write Δ for differences of the two signal outputs at the same gates. If |Δx|, |Δy|, |Δz|≤b₀ then with c=2 Re[conj(z₀)Δz],

    ||Δρ||_HS²=(Δx)²+(Δy)²+4c²+2|Δz|²
              ≤(4+16/π²)b₀² < 6b₀².

This follows by squaring the four diagonal differences and adding both off-diagonal entries. It controls all POVMs on the two modes, even when the difference in d alone cancels.

## CM2019D · PROVED · From one capture to adaptive quantum memory
For densities ρ,σ≥μI, the Hilbert–Schmidt norm of √ρ−√σ is at most ||ρ−σ||_HS/(2√μ). Indeed put X=√ρ−√σ and expand √ρ X+X√σ=ρ−σ in separate left and right eigenbases. Vectorized positive square roots are normalized purifications with real overlap at least 1−γ, γ=6b₀²/(8μ), by C. Off and pilot outputs coincide across hypotheses, so choose identical purifications there.

For clarity the overlap cost adds even if the memory states differ. Dilate common operations to isometries retaining the environment and an inaccessible copy of each classical choice. For discrete histories write the two purifications just before capture as orthogonal history components u_j,v_j. Attaching the conditional purifications changes their total overlap by at most γ Σ||u_j|| ||v_j||≤γ. There is no assumption that their probabilities of history j agree. For a general classical instrument use its isometric dilation with the classical outcome represented by a projection-valued measure E. The complex measure 〈u,E(·)v〉 has total variation ≤1 by the same partition Cauchy–Schwarz inequality. The conditional overlaps are bounded measurable multipliers (matrix square roots are continuous), giving the same estimate by integration. Equivalently, coherently attach the chosen purification by spectral integration of its finite vector components before discarding the classical environment. The two hypotheses use the same instrument at each decision. This argument needs only normal instruments on standard Borel choices and no bound on memory dimension.

After N attempts the real overlap is at least 1−Nγ. The trace distance between pure states is the square root of one minus absolute overlap squared by the two-dimensional formula. Pulling back final effects and ignoring inaccessible systems cannot increase this distance. Thus output total variation obeys

    TV ≤ min(1, √(N·6/(4μ)) b₀).

For Nγ≥1/2 the bound by one suffices. This argument does not assume independent final measurement outcomes.

## CM2019E · PROVED · Matching orders
Take the odd alternatives of BT2018E, f±=√(1−ε²)f₀±εh₀, with f₀ Dirichlet mode 2, ε=1/(2k+4) and h₀ a normalized combination of modes 4,6,…,2k+4 annihilating the first k moments. There are k+1 coefficients, so a nonzero real solution exists. Derivative orthogonality gives squared duration ≤5π²/4<16 and ||uvf±||₂=1/2. Taylor cancellation gives ||Wh₀||≤4/k!. As both transformed functions are odd, each amplitude uses only the gate component perpendicular to the lowest mode, of norm ≤√min(1,s/7). The projector difference is 2ε√(1−ε²) times the sum of the two cross outer products. Therefore every entry in C can use b₀=8ε min(1,s)/k!. By D the variation is ≤C√n ε/k!. For n→∞ take k=ceil(2 log n/log log n). The factorial gives variation tending to zero. For bounded n choose fixed k sufficiently large to make variation below 1/2. On common estimator outcomes the losses sum to at least the ray distance 2ε√(1−ε²) by the triangle inequality. Integrating against the overlap of the two output laws proves A. At s=0 every odd packet gives the very same two-mode density.

## CM2019F · NO-GO · A finite obstruction with both modes retained
At N≤100000 and s≤1/25 even arbitrary joint memory cannot guarantee expected ray error ≤0.27. Use f₀ and h₀ equal up to signs to sin(πx) and sin(2πx), with ε=2/5 as in BT2018F. Both alternatives obey squared duration (37/25)π²<16. The aperture transform of sin(jπx) has absolute value

    2jπ |sin t| / [√(2π)((jπ)²−t²)]

by integrating the product of sines. Its L² norm is at most [2jπ/((jπ)²−1)]/√(3π). For j=1,2 the bracket is below 0.72,0.33 respectively. Consequently the cross terms in E give

    b₀ ≤ 2(2/5)√(21/25) (s/7) (0.72·0.33)/(3π).

Using μ=3/100 in D yields TV<1/4. The maximal risk is at least (2√21/25)(1−TV)>0.27. The earlier 0.29 bound used a different observation class. Their numerical difference does not certify an improvement. This obstruction is for the allowed ideal background class, not a universal electronic ceiling or a bound for coherent mixing before capture.

## CM2019G · NUMERICAL · Finite controls
[Exact arithmetic](checks/control.py) checks the rational margins, coherence cancellation and Hilbert–Schmidt identity. [Output](experiments/control.txt). No finite control proves the continuum claim.

## CM2019H · PROVED · Finite-rank exterior suffices
Post-analysis challenge to B. The exterior tracial state is unnecessary. On each rail take the span of the out-of-band Fourier components of the first J zero-extended aperture Dirichlet functions. Use independent occupation 1/2 on an orthonormal basis of that span and vacuum elsewhere outside the band. It is a fixed product background before the choices of gates, independent of f. Each spanning vector has finite second detuning moment by zero boundary, Plancherel and spectral restriction. A finite orthonormalization preserves this property. Thus the exterior has at most J particles per rail and finite expected sum of squared detunings. No finite total energy claim is made for a continuum stationary paired converter.

Write P_J for the aperture sine truncation. The squared distance of the exterior gate component from the chosen span is at most

    ||h−P_J h||² ≤ Ω² / [λ(J+1)²],   λ=π²/4.

This follows by comparison with the exterior component of P_J h. It also holds for conjugated gates since the aperture basis is real and the common band symmetric. Choose J=ceil(100 Ω/√λ). For 0≤s≤1/25 one may simply take J=100 since (1+1/(25λ))/101²<1/10000. Each occupation p,q therefore falls by a known gate-dependent amount at most τ=1/20000 relative to B. The anomalous entry is unchanged. Each diagonal probability is a product of p or 1−p with q or 1−q plus or minus |z|², so changes by at most 2τ. The spectral margins checked in G exceed 1/1000, retaining both values of μ.

For a fixed gate the two occupation decrements are independent of the hypothesis. In the difference between hypotheses their effect on each diagonal difference is at most 2τ b₀ by expanding the product. The Hilbert–Schmidt bound therefore has coefficient at most √(4+16/π²)+4τ<√6, unchanged for D–F. In particular the finite obstruction needs at most 100 exterior modes per rail. The rank is uniform for bounded cap sets. For growing caps one may select the background as a function of the allowed cap in the minimax supremum. This refinement still uses an engineered mixed exterior, not a fixed equilibrium Fermi sea.
