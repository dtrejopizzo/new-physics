# Local pair references versus a shared pair source

## Record check

[Design](DESIGN.md), [JT and JR](PAIR-OPTIMUM.md), [JN](HERALD-CEILING.md), [921](../phase-921-shared-pair-reference/README.md), [screen](bibliography/). Reopen JT by changing the superselection rule, then replace the two normal lines. Keep the independent JK inputs, central disk Fisher trace, fixed rows and independent empty loss η=4/5. The source parameter for the example was chosen during analysis. [Rational checks](checks/pair_reference.py) and [output](experiments/pair_reference.txt). Priority OPEN.

## AP1827JU · PROVED · Normal lines with local references

Use JT locality, now allowing local parity operations and separable ancillas of definite local parity or mixtures thereof. Write p,q for the two local occupations of one normal line, z for squared coherence, d=pq−z, e=1−p−q+d and b₁=p−d,b₂=q−d. Local parity dephasing is invisible since the signals respect parity. In JN the odd block costs at most 2z entangled weight. In the even block grant the whole exchange submatrix on local charges (2,0),(0,2) as entangled, weight b₁²+b₂². All remaining terms are diagonal. Since b₁b₂=de+z and positivity of ηI−N for the line covariance gives p+q≤η+d/η, total tagged weight is at most (b₁+b₂)²≤η².

More precisely give each side a fresh uniform coherent ladder of 0 through M pairs with aligned phases, mean M/2 pairs per side, and require total local charge conservation. In the even sector each interior total pair number 1 through M embeds both local basis vectors with identical amplitude 1/√(M+1). Either boundary selects a single local charge, destroying exchange. Thus only the fraction h² of exchange mass survives, h=M/(M+1). A common phase average preserves exchange while independent phase averaging removes it. For this ladder the weight is at most

    2z+h²(b₁²+b₂²) ≤ η²(1+h²)/2.

Indeed 2z≤2b₁b₂≤(b₁+b₂)²/2. By JT multiply the weight by Δ=(4J²−2rB)/(6B), with r,J,B the active probability and first two slope moments. Even ideal local parity control therefore gives relative gain below 15.71 percent. This is an upper bound, with no claim of saturation or optimal ladder shape.

## AP1827JV · PROVED · Shared paired input and herald accounting

Replace the lines by two independent copies of √(1−x)|00⟩+√x|11⟩ across slots, 0≤x≤1. This adds a nonlocal resource. For example on two initially empty dot pairs apply iℏ θ′(a†b†−ba) per pair with θ′=2 arcsin(√x) sin²(πt/T)/T on [0,T]. The generator rotates the empty and filled basis, integrating to angle arcsin(√x). Summed Hamiltonian norm and derivative are bounded by 4ℏ arcsin(√x)/T and 4πℏ arcsin(√x)/T². This assumes a coherent pump, ideal storage of the second halves until use and ideal gates. It prices only preparation and assumes no extra decoherence.

Loss gives line probabilities e=1−(2η−η²)x, b=η(1−η)x for each single, d=η²x and vacuum-to-double coherence √z=η√(x(1−x)), by separating zero, one and two lost particles. Tensoring and sorting by local parity gives

    H_o=2ηx(1−ηx), H_e=1−H_o,
    W_o=2de+2b², W_e=e²+d²+2b².

H is first-slot probability and W is joint matching probability. In odd logical rails the diagonal is (de,b²,b²,de), in even empty/double rails (e²,b²,b²,d²). Only opposite corners 00,11 connect with modulus z, up to removable fermionic signs. Here de=b²+z.

On a selected first slope L and parity, spend that signal in a complete Bell measurement. On mismatch use only the second signal. On match correct and erase the Bell label, then use JR. Indeed averaging the correlated Pauli conjugations diagonalizes in the Bell basis (distinct sign characters), so one can explicitly twirl before transfer. Bell components transfer the input with respective I,Z,X,Y corrections by expansion in the Bell basis. The first two weights differ by 2z/W and the last two coincide, hence both transverse slopes shrink by t=2z/W. Even transfer assumes ideal phase control. With G_L(t)=E_k F(tL,k)−B the trace change conditional on the first slope is exactly

    W G_L(t) − H L²

with zero delivery term for W=0. The first cost includes all mismatches. At x=3/20 triggering both informative slopes on odd parity alone gives relative gain above 1.4885 percent (rounded down to integer ppm in the certificate). It needs no coherence between total pair numbers since odd exchange uses the one-pair sector. For every x the odd rule obeys JS's 1.891 percent upper bound since convexity gives WG≤2zG(1) and z=p(η−p), H_o=2p(1−p), p=ηx.

## AP1827JW · PROVED · Even trigger fails for this decoder

JR has continuous first derivative in the variable slope across both joins and second derivative at least 4/3 on each piece. Subtracting the quadratic lower curvature and using G(0)=0 gives

    G_L(t) ≤ t[G_L(1)−(2/3)(1−t)L²].

For even parity, setting y=ηx/(1−ηx) gives 2z/H_e=2y[η−(1−η)y]/(1+y²)≤√(η²+(1−η)²)−(1−η)<5/8 by the top eigenvalue of the symmetric matrix with diagonal 0,−2(1−η) and off-diagonal η. Also W_e=2z+(1−2ηx)²+4b². The square is at least .36² below x=.4 and 4b²≥.016384 above or at .4. Since 2z≤.32, t<.953. For each informative slope the rational JR envelopes verify

    (5/8)[G_L(1)/L²−(2/3)·.047] < 1.

Thus every even initiation strictly loses trace, including endpoints where delivery carries zero slope. This excludes only corrected label-erasing transfer. OPEN. Retain the Bell label and its conditional longitudinal bias before optimizing the joint readout. Neither bound settles general paired instruments, continuum transport, nuisance calibration or the hardware frontier.
