# Coherence in a signal-independent sector
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CP1904A–B](../phase-1904-correlated-pairing/LAW.md) supply notation and passive receiver assumptions. No optimization over preparations.

## CP1905A · PROVED · Capture
Add γ |13⟩⟨24| and its adjoint to the dot state of CP1904A with −.01≤ξ<0 and 0<|γ|≤−2ξ. Each affected diagonal is m₀²(1−m₀)²+ξ≥100/2401−.01>.02, so this is positive. It preserves number and the one-body matrix.

In the captured four rails the only additional entry and adjoint are g=d²γ on U, absorbing fixed capture phases. Indeed grade matrix units by the four occupation differences under independent rail rotations. Local linear capture and the diagonal spectator state preserve this grading. The U difference (1,−1,1,−1) specifies a unique output matrix unit. Its expectation pulls back as a product of four distinct field factors, of which only the all-dot term has the required dot grade, giving four amplitudes of modulus √d in the same fermionic order. Either sign of the L difference (1,1,−1,−1) combined with either U difference produces a component of modulus two, impossible on one mode per rail. Thus no mixed term survives. The logical block is unchanged and replacing the normalized blind block converts either known experiment into the other.

## CP1905B · PROVED · Sharp passive law
Write a=2|g|, w=p+u. Then v≥u+a by CP1904A. For either center Fisher trace or worst-phase relative entropy to center at radius 0<r≤1, use respectively f(b)=c²/b or f(b)=b J(cr/b) as in CP1904B. The exact maximum is

    [f(w−a)+f(w+a)]/2 > f(w).

For each refined charge-two effect use z from CP1904B. Let R± be half the squared projections of its weighted wedge onto the U eigenvectors of eigenvalues (u±a)/2 and Rv half the squared V norm. Completeness gives Σ R−=1/2. The wedge identity and arithmetic-geometric mean give z≤R−+R++Rv, irrespective of phases. The center mass obeys

    μ ≥ pz+(u−a)R−+(u+a)R+ +v Rv
      ≥ (w−a)y+(w+a)(z−y),    y=min(z,R−).

For z positive, monotonicity and convexity bound z f(μ/z) by y f(w−a)+(z−y)f(w+a). Sum using Σz≤1 and Σy≤1/2. Zero slopes contribute nothing. This bounds Fisher trace and the angular average dominating worst-phase entropy, also for randomized networks and subsequent classical processing.

For attainment take the wedge of (1+ε exp(iα)4) and (2+δ exp(iβ)3) in rail notation, each normalized by √2, with ε,δ independent sign labels. In order 12,34,13,24 the amplitudes are

    (1, −εδ exp(i(α+β)), δ exp(iβ), −ε exp(iα))/2.

Hence with s=−εδ the probability is (w+s a cos χ+s c θ·nφ)/4, where nφ is the logical unit direction determined by the phase sum and χ the relative U angle determined by the difference and arg g. These angles are independently selectable. Other outcomes are blind. Set χ=0 and randomize φ uniformly, logging it. Each sign occurs twice among the four labels. Angular averaging therefore attains the displayed value at every input phase. Strict convexity gives the gain over the matched dephased optimum. This argument leaves v<u+a unresolved.

## CP1905C · PROVED · Diagnostic and rival
Score s on these four outcomes and zero elsewhere. Switching χ from zero to π at fixed φ changes its mean by 2a, independently of θ. Every diagonal dot law independent of the source gives zero change. Indeed each input occupation word has phase-independent squared wedge amplitudes and the only off-diagonal contribution is the unchanged L term. This excludes that particular rival under calibrated optics. It does not exclude arbitrary classical simulations or certify contextuality.

Conversely the Fisher optimum alone equals c²/(w−a²/w), exactly mimicked by dephased loading at ξ'=ξ−a²/(2d²w) whenever ξ' remains in range. Thus a scalar comparison without diagonal calibration is ambiguous.

## CP1905D · NUMERICAL · Control
[Exact enumeration](checks/control.py) at the nominal coefficients of CP1904D checks positivity, two phase settings at center, and the rival. [Output](experiments/control.txt). No measured parameters or macroscopic advantage inferred.
