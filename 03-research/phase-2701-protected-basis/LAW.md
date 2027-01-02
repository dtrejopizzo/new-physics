# Optimal passive basis under complete orbital dephasing
## Record check
[Sources](bibliography/), [LS2700F](../phase-2700-loader-stability/LAW.md), [disk](../phase-2678-complement-disk/LAW.md), [receiver](../phase-2698-eight-phases/LAW.md). Reopen the fixed-interface obstruction with a changed loader basis. Priority pending.

## PB2701A · CONDITIONAL · Access
Keep LS2700's 100000 slots, error budgets and oracle, replacing its .9 coherence promise by independent uniform phase on one known physical register orbital after capture. Permit any fixed passive four-mode encoding and its exact inverse before the switch. No fifth storage direction or pre-noise interaction. The two later routing registers are unavailable during storage. A constant unitary encoding can be folded into the PL2699 loader by rotating its coupling vector and the empty register coordinates, preserving peak, slew and L² error. The inverse requires a passive stage whose precision is assumed. The oracle may omit this noise. All directional optima below refer to the ideal code before aperture perturbation.

## PB2701B · PROVED · Directional law
In decoded coordinates let u be the unit noisy orbital, P=n_u on the six-dimensional two-electron sector and Q=I−P. Uniform averaging gives E(A)=PAP+QAQ. For direction θ let G=cos θ X+sin θ Y and J be conjugation in the orbital basis (exp(iθ)f₁,f₂,f₃,f₄). Then
G P G=I−n_{Ju}.
Indeed conjugation by the product of four Majoranas in that basis sends each annihilator to minus its creator by CAR (three other Majoranas anticommute with it). Antilinearity gives the conjugated orbital. The product preserves half filling.

Write w=Ju and s²=1−|⟨u,w⟩|². The squared first compression is P(I−n_w)P. For s>0 take w in span(u,z) with z orthonormal to u, and complete by a,b. On the ordered P basis u∧z,u∧a,u∧b this has diagonal 0,s²,s² and no off-diagonal terms by exterior multiplication. The squared second compression is Q n_w Q, diagonal s²,s²,0 on z∧a,z∧b,a∧b. At s=0 both vanish. Thus the ratio of post- to pre-noise trace distances along any nonzero disk chord in direction θ is
||E(G)||₁/6 = 2s/3.
This is operational distinguishability with unrestricted readout. It is not a Fisher ratio.

## PB2701C · PROVED · Simultaneous optimum
Writing u in the original basis gives |⟨u,Ju⟩|=|exp(−2iθ)u₁²+Σ_{j=2}^4 u_j²|. Its maximum over θ is |u₁|²+|Σ_{j=2}^4 u_j²| by alignment. Hence worst-direction retention reaches 2/3 exactly when u₁=0 and Σ_{j=2}^4 u_j²=0. Take u=(f₂+i f₃)/√2. For u=f₁ retention is zero in every direction. Every real u loses at least one direction. The optimal complex choice requires the phase-sensitive basis change.

## PB2701D · PROVED · Dual ports
For this choice w=conj(u) is orthogonal to u independently of θ. Let H project onto states with exactly one of u,w occupied. G sends (n_u,n_w) to (1−n_w,1−n_u), so E(G)=HG=GH. H has rank four. Twirling commutes with the first-orbital switch, and the ideal zero-point and lost sectors remain invariant. On the surviving two-electron sector the actual static port difference slope l therefore has norm ≤2/3 by B and trace duality. Its first component is ≥.92·2/3 since HX has four nonzero eigenvalues ±1 and EP2698C gives signed expectation at least .92 on each associated unit eigenvector. The port-sum bound is unchanged because the twirl preserves particle number. Thus the common complex scalar in LS2700D now has modulus between .613 and 2/3. The same waveform error, aperture error, dark counts and switch error give block mean errors ≤.003 relative to the respective drift averages and variance ≤.0091. Contraction under the twirl suffices for the trace-error terms.

## PB2701E · PROVED · Risk at complete phase loss
Use independent pilot and target block means A,B as before and r=|v|≤b=.1. Denote their ideal drift-averaged means by A₀,B₀. Each has modulus ≤(2/3)b. Every cross-block phase difference is at most .1 radians, hence cosine ≥.995. Consequently
Re[conj(v) conj(A₀) B₀/b] ≥ .995·.613² r².
Replacing the ideal means by the actual means costs at most (r/b)(2·.003·(2/3)b+.003²)≤.000409. Both actual means have modulus ≤.07. Use T=conj(A)B/b. Independence bounds E|T|² by (.0091+.07²)²/b². Project .17T onto the disk. The squared risk is at most
(1−.34·.995·.613²)r² + .34·.000409 + .17²(.0091+.07²)²/b².
The coefficient of r² is positive. Substitution of b gives less than .009435 against the [oracle lower bound](../phase-2700-loader-stability/LAW.md) .0094887879. This is an expectation with no filtering.

## PB2701F · NO-GO · Full protection
No passive four-orbital basis can preserve all trace distances against this noise by B, even with arbitrary later processing: a later effect pulls back to an effect before processing and cannot improve the optimal binary test. The risk upper bound is below LS2700F's .0097096 lower bound for the nominal basis. Neither bound addresses unknown noise axes, extra storage or imperfect decoding.

## PB2701G · NUMERICAL · Controls
[Arithmetic](checks/control.py), [output](experiments/control.txt). Check the compression spectrum independently on occupation pairs and verify finite margins.
