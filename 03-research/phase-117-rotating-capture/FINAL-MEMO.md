# CLOSED · The removable part of pulse slew

## Record check

[Design](DESIGN.md), [precedents](bibliography/), [SWR1](../phase-114-switch-response/FINAL-MEMO.md), [UCR1](../phase-116-uncertain-register/FINAL-MEMO.md). Fix a real Lipschitz two-row kernel R vanishing at the endpoints, nonzero in the interior, with strict SWR1 slack for nominal scalar damping γ. Time x is in aperture units.

## RCD1 · PROVED · Exact feasible frontier

Use the dimensionless CACT1 dynamics with additional leakage γ and any Hermitian internal Hamiltonian H in angular units, ||H||≤K a.e. No bound is imposed on its derivative or integrated angle. The coupling β starts and ends at zero and its drive is u=β+τβ' with τ≥0 the pole time divided by the aperture duration. Let W be the real zero-Hamiltonian terminal solution, b=W^(-1)R, a=||b||, and w=det[b,b']/a² (oriented planar speed). Then the least essential peak of ||u|| is

    ess sup sqrt((a+τ a')² + τ² a² max(0, |w|−K)²).

In particular its sublevel set in τ is an interval by convexity. A separate coupling peak cap just tests sup a.

Indeed any terminal propagator V satisfies V'=V(iH+ββ*/2+γI/2) and Vβ=R. Thus VV*=WW* by the same terminal matrix equation as SWR1. Write V=WS with unitary S, S(1)=I. Substitution gives β=S*b and S'=S iH. Conversely any such path gives the required terminal row. Therefore ||u||=||b+τ(b'−S'S*b)||. The skew-Hermitian velocity S'S* has norm at most K, and its action on b has zero real radial component. The real perpendicular velocity of b has norm a|w|. Even a complex unitary cannot cancel more than Ka of it. Equality is attained by the real rotation satisfying S'S*=clip(w,−K,K) J, where J rotates a column counterclockwise by π/2. Integrate back from S(1)=I. This realizes H=−i clip(w,−K,K) J. The initial basis is free, and the terminal orientation is exactly fixed. Endpoint zeros of a have measure zero. The optimal path is Lipschitz and the drive essentially bounded. Initial noise of arbitrary filling is allowed under the same norm bounds.

## RCD2 · PROVED · Scalar evaluation without integrating the control

Write R=r e with r positive and unit direction e=(cos θ,sin θ), and Q=WW* in basis (e,Je) with entries A,B,D in upper triangular order. Let Δ=AD−B². Then

    a = r sqrt(D/Δ),
    a' = sqrt(D/Δ) [r'−r θ' B/D−r(γ+a²)/2],
    w = θ' sqrt(Δ)/D.

Indeed b'=W^(-1)R'−(γ+a²)b/2. Project onto b using the inverse Gram matrix and take determinants using det W=sqrt(Δ) by continuity from the terminal identity. This form avoids dividing by r at the endpoints. For the CPS1 convention e and o correspond to cosine and sine, so θ'=8π. Finite K does not necessarily suffice to remove the angular term unless the full w is priced.

## RCD3 · PROVED · Boundaries

The UCR1 perturbation argument is unchanged when both actual and nominal controls use this same H. Its skew generator cancels from the derivative of the squared norm. Thus the full uncertainty certificate transfers for a nominally exact row. An error in the implemented H is distinct and is not covered by this observation. The boundary applies to this prescribed nominal kernel, not all kernels meeting the branch score. Requiring a specific initial rotation, independent channel peak caps or time-limited drive electronics beyond a single pole can change the answer. Next enclose the continuous supremum for the UCR2 waveform.
