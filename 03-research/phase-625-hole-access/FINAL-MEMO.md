# CLOSED · Information carried by an unresolved hole

## Record check

[624-1](../phase-624-intralead-sea/FINAL-MEMO.md) reopens with charge exchange. [279](../phase-279-exchange-metric/FINAL-MEMO.md) optimizes a different risk. [Search limits](bibliography/README.md). The randomized extra direction and complete-loss stress test were added after design. [Rational arithmetic](checks/access.py) checks [examples](experiments/access.txt), not the continuum argument.

## HAC1 · PROVED · Continuum channel under restriction

Use the completely dephased A tag of ILS2, after tracing its dephasing record. Exchange acts on B after the phase interaction, independently of the unknown phases. Reserve an infinite occupied subspace K orthogonal to the dephasing modes, for instance the unused negative spectrum in B0. The active one-particle space is K plus the two positive-frequency B pulses. Relative to full occupation of this space there is exactly one hole since the pulses initially contain one electron. In the ordered two-mode filled word, annihilating the first mode gives the second and annihilating the second gives minus the first. Choose this signed complementary basis in the conjugate hole space. Then the input hole vector conditional on A=i is

    ψ(φ)=(exp(−iφ/2),exp(iφ/2))/√2,   φ=β+iθ

where i in the angle denotes the bit, and in the exponential the imaginary unit. The dephasing modes outside this space stay inaccessible. A fixed number-preserving one-body unitary mixing K and the pulses carries the hole by the conjugate unitary. In infinite dimension this follows directly from invariance of the fully occupied CAR state under basis changes and the transformation of a single annihilator. No infinite filled wedge in the vacuum representation is needed. For example choose two orthogonal normalized packets k_j in K, each an infinite sum over disjoint negative bands with coefficients √3·2^(−n), n≥1. Independent two-mode rotations with cosines √x,√y between the pulses and these packets transfer charge from occupied bands into the signal. Such exchange is not a random phase on an invariant pulse.

Write V for the outgoing hole isometry on the two-dimensional input, Q for any accessible mode projection within the active space, E=V*QV, L=I−E. Denote M=QV, R=(I−Q)V. The restricted state is a one-hole vector v=Mψ of squared norm p, plus the fully occupied flag of weight 1−p. Indeed the two components of the hole in complementary spaces have orthogonal number records in the discarded modes. Equivalently this follows on each finite local CAR algebra by contracting the missing occupation. All record information is available in the at most two modes spanning ran M, since other accessible modes stay filled. This assumes coherent rotations in that span and known exchange. It is not a claim about arbitrary local time gates mixing empty positive modes into Q.

## HAC2 · PROVED · Sharp differential loss

Let τ=2∂φψ, a unit vector orthogonal to ψ. Set z=⟨ψ,Eτ⟩ and b=⟨τ,Eτ⟩. For 0<p<1 the optimal single-parameter pointwise Fisher information J satisfies

    J = b − (Im z)²/p + (Re z)²/(1−p),
    1−J = det(L)/(1−p) + (Im z)²/[p(1−p)].

Reading the sector flag costs nothing because the state and derivative are block diagonal. Its information is (Re z)²/[p(1−p)]. In the normalized pure sector the horizontal derivative contributes, after multiplying by p, b−|z|²/p by differentiating v/√p. The pure-state effect bound of LGC2 is attained by measuring the normalized vector plus or minus the normalized horizontal tangent in equal superpositions, with arbitrary completion when the tangent vanishes. Hole rotations and occupation counts implement this. Adding and using det(L)=(1−p)(1−b)−|z|² proves both identities. At p=0 the first derivative of the record vanishes, hence ordinary pointwise J=0. At p=1 positivity forces z=0 and J=b, with no information assigned to dark events.

For interior p, equality requires and suffices that L have rank at most one and E have equal diagonal entries in the input rail basis, since Im z=(E₂₂−E₁₁)/2. For diagonal access x,y the value is 2xy/(x+y) for nonzero sum (including perfect access by continuity here). With x=0 and y>0 the surviving population is entirely phase blind.

Read A and then the locally optimal conditional measurement. With J₀,J₁ evaluated at the two phases, eliminating unknown β gives efficient collision information

    J₀ J₁ / [2(J₀+J₁)],

zero if both vanish. Indeed the two score rows are (0,1),(1,1) for (θ,β), weighted by J_i/2. No joint effect improves this since the tag is classical and the conditional bound holds in every direction. The ideal 1/4 requires both J_i=1.

## HAC3 · PROVED · One additional mode per trial suffices uniformly

Suppose rank L=2. Choose a random unit equatorial input vector u=ψ(λ) with recorded uniform λ, independently on each trial. Inside ran R let w=R L^(−1)u/‖R L^(−1)u‖. Make the one orthogonal direction to w in ran R accessible in addition to Q. The residual loss is then

    L′=R*|w⟩⟨w|R=ρ |u⟩⟨u|,    ρ=1/⟨u,L^(−1)u⟩.

Thus E′=I−L′ is balanced. For rank one L simply access its entire lost range, and for rank zero nothing is needed.

There is an implementation independent of the true phase. In the orthonormal basis u,2∂λu the input coordinates are real cosine and sine of the half difference. The two accessible columns are orthogonal with norms √(1−ρ),1. Count holes in their normalized directions, skipping a zero column. The probabilities including the missing-hole flag are

    (1−ρ)cos² t, sin² t, ρ cos² t,    t=(φ−λ)/2.

Their Fisher sum is one at every regular angle, also for ρ=1 with the identically zero event removed. Isolated dark angles have zero measure in the recorded randomization for every fixed φ. This recovers the optimal collision value 1/4 for all phases without adapting to the unknowns. The sin² outcome as a function of λ also identifies each phase globally by its first harmonic. Rank-zero and rank-one full restoration use the same randomized input basis after inversion. For rank-two loss the extra coherent direction is necessary for full information by HAC2. This counts the increase in accessible mode dimension, not the number of optical elements or the total set of directions across repetitions.

For x=y=0 the entire original detector is blind and ρ=1. Measuring just one randomly rotated lost mode still suffices, whereas measuring both occupations in the original lost rail basis yields identical fair populations for every phase. This is not universal state recovery from the randomized classical channel. For instance the two rail eigenstates give equal probabilities in every equatorial basis at complete loss.

## HAC4 · CONDITIONAL · Finite record stress test

In the complete-loss example the retained sin² event and its complement yield a sign of mean cos(φ−λ) by appropriate labeling. With ideal tag and counts, 50000 independent pairs and fixed phases, take the first 20000 records for each tag or abstain. Conditional means of twice the sign times exp(iλ) recover the two unit phasors. The [CCT3](../phase-618-collision-contrast/FINAL-MEMO.md) concentration argument with tag probability 1/2 and no strip bias gives simultaneous angle error below 0.20 radians for their difference with failure below 0.0001. This prices records, not synthesis of the spectral modes. A compact-time gate is not generally in the active filled subspace. Couplings during phase accumulation, thermal holes and unknown rotations may all defeat the construction.

## OPEN

Determine the exact information cost of replacing the extra spectral direction by a finite-time, finite-bandwidth occupation gate, including thermal vacancies and calibration of the exchange.
