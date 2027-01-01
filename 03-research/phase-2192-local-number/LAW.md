# Finite local access to fermionic occupation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [HW](../phase-2191-heralded-write/LAW.md), [earlier loading](../phase-2101-state-budget/LAW.md), [aperture rates](../phase-974-aperture-minimax/FINAL-MEMO.md). Internal results. Priority open.

## LN2192A · CONDITIONAL · Two operational questions
Take a chiral time field over L²(R) with full-line CAR. Write n_f=a†(f)a(f) for a normalized mode f. A receiver has only the field in I=[0,D], independent apparatus and no prior side record. Its binary yes effect E is local and even. Minimize sup |ω(E−n_f)| first over all Fock density operators, then over those commuting with n_f. These are uniform probability errors, not bounds on the disturbance of the remaining field. In the application the spectator is diagonal in n_f after the phase interaction. Each site's conditional signal can depend on that bit. The time-limited loader acts only on this separate spectator channel after interaction. Positive energy applies to f, not to the full white input field.

## LN2192B · PROVED · Exact local distance
Put d=||1_{Iᶜ} f||². The two optimal errors in A are respectively

    √(d(1−d)) for d≤1/2, else 1/2,
    min(d,1/2).

For 0<d<1 write f=√(1−d)u+√d v for the normalized inside and outside parts. Average E over global number rotations. The target and both state classes are invariant so risk cannot increase. Compress all other modes to vacuum. By locality and evenness the result on the two modes is a diagonal effect e₀(1−n_u)+e₁n_u. Conversely each such effect is local and its difference with n_f acts only on these modes. The vacuum and double sectors give errors e₀ and 1−e₁. In the one-particle sector the target matrix has diagonal (1−d,d) and off-diagonal √(d(1−d)). Replacing (e₀,e₁) by (1−e₁,1−e₀) preserves the errors, as is seen by exchanging the basis axes, negating the difference and changing one basis sign. This exchanges the f and orthogonal directions up to signs. Convex averaging therefore permits (x,1−x).

For all states the objective is max(x,√((x−d)²+d(1−d))). For d≤1/2 the square root is minimized at x=d and dominates there. Otherwise x≥1/2 already costs 1/2 and x<1/2 makes the root larger. For diagonal inputs compress into the two n_f sectors. The one-particle errors both equal d+(1−2d)x. Minimizing its maximum with x gives x=0 for d≤1/2 and x=1/2 otherwise. These choices attain the formulas on the full Fock space since all spectator factors are identities. At d=0 direct counting is exact, and at d=1 the two outside occupations are locally identical. The lower bounds already use number-conserving states. Coherence here may live entirely in the one-particle sector.

## LN2192C · NO-GO · Exact control of compact-band occupation
A nonzero compact-band f has d>0 for every bounded I. Its inverse Fourier integral extends to an entire function by bounded frequency support and absolute integrability. Vanishing on an exterior interval would force it to vanish identically. Thus a local deterministic ideal occupation writer for the whole class in A is impossible, even allowing an arbitrary ancillary receiver. The result does not preclude conditioning on a more restrictive input family or heralding an inconclusive outcome.

## LN2192D · PROVED · A causal one-dot realization in the passive input-output model
In a frame rotating at the carrier use the one-particle equations with real coupling u(t)

    z' = −u² z/2 + u h_in,     h_out = h_in − u z.

Here z is a stored amplitude and h_in an L² incident envelope. For bounded u these define a causal isometry since (|z|²)'=|h_in|²−|h_out|². Given final z and h_out the backward equation z'=u²z/2+u h_out gives the unique inverse on the finite interval. Thus the map is unitary on the dot plus field and its exterior powers implement a charge-preserving CAR evolution. This assumes a lossless flat-band contact.

For a normalized real target g supported in I choose 0<η<1 and

    u(t)=√η g(t)/√(1−η+η∫₀ᵗ g²).

Integrating the equation yields final amplitude √(1−η) z(0)+√η〈g,h_in〉. Indeed the squared integrating weight exp(−∫ₜᴰ u²) has derivative ηg² and final value one. Conversely a real matched kernel fixes this weight and hence u uniquely almost everywhere. In particular ∫u²=−log(1−η), so finite integrated coupling excludes perfect transfer in this model. Start with an empty dot and isolate it before writing.

## LN2192E · PROVED · Explicit positive-band pulse, peak and slew
Let x=t/D, G(x)=C sin²⁴(πx) on [0,1], zero elsewhere, g=G/√D and C²=2⁴⁸/binomial(48,24)≤49 by the constant Fourier coefficient. Pick angular half-width B with BD≥160 and carrier ω₀>B. Prepare f as the normalized projection of carrier-modulated g onto [ω₀−B,ω₀+B]. Its lost spectral mass δ satisfies

    δ ≤ (24π/(BD))⁴⁸ < 10⁻¹⁵.

Indeed the first 23 derivative orders including order zero vanish at the endpoints. The weak derivative of order 24 is the zero-extended interior derivative. Orthogonality of the exponentials with even frequency indices on [0,1] bounds its norm by (24π)²⁴ before time scaling. Apply Plancherel outside the band. In particular the time tail of f is at most δ by projection onto the supported g in the rotating frame.

Use η=1−10⁻¹⁴. For b(x)=√D u(Dx) we have |b|≤20 and |b'|≤12000. On [0,1/8] bound the inverse denominator by 10⁷ and use sin πx≤π/8 in G and G'. On [1/8,1/2] concavity gives ∫₀ˣ G²≥xG(x)²/49, whence b²≤392. The first term in b'=√η G'/√(1−η+η∫G²)−b³/2 is bounded there by 24|b|/x using cot(πx)≤1/(πx). On the second half the integral is ≥1/2, G decreases and |G'|≤7×24π. These estimates include zero endpoints by continuity. Thus for peak coupling U and slew S a sufficient duration is

    D ≥ max(160/B, (20/U)², (12000/S)^(2/3)).

The coupling has units time^(−1/2), distinct from the writer's angular rate. The bounds concern the rotating envelope. Neither strict Fourier support of the drive nor a hard band cutoff of the field is assumed.

## LN2192F · CONDITIONAL · From stored charge to pointers
Use HW2191 with P replaced by the dot number and no logical latch. On each one-electron pointer the required interaction is a local drive X₀ plus n_dot times X₁−X₀ in units of ℏ times the pulse envelope. In the rail basis B, (1−0)/√2, (1+0)/√2, where 0 and 1 denote the two rail kets, the difference couples the first two with strength √2. Diagonalize this fixed block. The interaction then consists of density couplings with coefficients √2,−√2,0. Adding √2 to each makes them nonnegative and adds only a dot phase on the one-pointer-electron sector since the total pointer number there is one. This commutes with the full drive and disappears on tracing the dot. A fixed basis change also transforms the unconditional drive and readout. Three pointers can share the dot with commuting conditional terms. This synthesis requires simultaneous tunable density couplings and coherent one-body control. The time after the collision is D plus HW2191C's duration for parallel writing, excluding preparation, routing, storage overhead and detection. No device parameters are inferred.

## LN2192G · PROVED · Error transport through the joint record
The captured dot mode has squared overlap η(1−δ) with the desired input f. Decompose its annihilator as that component plus an orthogonal normalized CAR mode with squared coefficient ξ=1−η(1−δ). Conditional on n_f=j the interference terms vanish by sector orthogonality. The wrong dot occupation therefore has probability at most ξ for either j, even with an occupied orthogonal background. The argument uses only CAR positivity and also applies in a filled-sea state diagonal in the target number. Dot coherences between number sectors cannot enter the pointer statistics because the subsequent evolution is controlled by dot number and the dot is discarded.

For each true occupation string the subnormalized signal blocks indexed by captured labels sum to the original conditional signal state by locality and trace preservation. Replace their reported labels by the true string to obtain the ideal experiment. Only wrong strings contribute to total variation, even for correlated signal blocks and common downstream processing. A union bound over 2N modes costs ≤2Nξ. This transfer requires the original block-diagonal preparation and does not invoke a square-root trace-distance estimate for arbitrary superpositions. The projected estimate has squared error ≤.30², hence scaled risk changes by at most 2N(.30)² times this total variation.

## LN2192H · NUMERICAL · Joint certificate
[Control](checks/control.py), [output](experiments/control.txt), [base replay](../phase-2191-heralded-write/checks/control.py). At N=100000 pairs total variation is at most 2.2×10⁻⁹. Combined false declaration probability is below .049002 and simultaneous power exceeds .961117. Scaled unconditional risk is ≤3.300031 against the inherited restricted comparator floor 3.326019. At both alternatives the declaration-conditioned bound is ≤3.324958 by adding the scaled perturbation to the ideal event-weighted loss and reducing the denominator by the variation allowance. The exact grid is a check of B, not its proof.

This uses two spectator dot captures per pair in addition to HW's 600000 pointers. It prices a designed spectator after the collision. Producing that collision on this same positive-band mode, ensuring a flat contact over the required dynamic range and limiting storage loss remain separate obligations. No priority or hardware claim.
