# CLOSED · Complex slew and positive-band loading

## Record check

[Search record](bibliography/). Reopen RM1285C with full derivative, allowing nonconstant phase velocity. All results DERIVED. Design constants chosen during analysis.

## FS1286A · PROVED · Sharp variational target and speed obstruction

In AT1284A write h(t)=w(t/T)/√T. Allow all complex Lipschitz w on [0,1] with zero endpoints, |w|≤A and |w'|≤D almost everywhere. Physical caps are A/√T and D/T^(3/2). Fix positive dimensionless angular band [l,r], 0<l<r. Set R(u)=exp(−∫_u^1 |w|²), k=w√R extended by zero. With unitary Fourier convention of AT1284A the exact maximum squared transfer from a normalized band source at this control is s(w)=‖P_[l,r] k‖² by projection, attained by the normalized projection whenever nonzero. Write η=1−R(0)=‖k‖². The area ceiling RM1285C still applies to η since |w| is D-Lipschitz.

There is a separate speed obstruction. With J=∫R,

l² s(w) ≤ ‖k'‖² = ∫R |w'|² − ∫R |w|⁶/4 ≤ D² J − η³/(4J²).

Indeed Parseval applies because the endpoint values vanish. Expanding the derivative gives cross term R(|w|⁴)'/4. Integration by parts uses R'=R|w|² and cancels twice the positive sixth-order term. Jensen under R/J gives the last bound. In particular D²≥l²s+s³/4. Shifting a positive band arbitrarily high at fixed D forces transfer to zero. This applies to arbitrary phase modulation.

## FS1286B · PROVED · Convergent global enclosures

For controls at sup distance ε, the exponents of √R differ by at most Aε and the exponential is 1-Lipschitz on negative arguments. Thus kernel distance in L² is ≤(1+A²)ε and s differs by ≤2(1+A²)ε. Compactness by Arzelà–Ascoli gives a maximizer.

For positive rational caps and band edges, take n≥2 equal time cells and a square complex lattice of step d=min(A,D)/(4n²). Enumerate linear interpolants through lattice nodes satisfying both caps and endpoints exactly (squared distances suffice). Shrink any feasible control by 1−1/n and round its samples to nearest lattice points. Node error from rounding is ≤d. Chords have slope ≤(1−1/n)D+2nd≤D and nodes stay in the disk. Interpolation therefore gives a net of radius ε_n=(A+D)/n+d by the triangle inequality. If the maximum over this finite set has enclosure [a,b], then [a,min(1,b+2(1+A²)ε_n)] encloses the unrestricted optimum.

For completeness integrate s as the triple integral over u,v in [0,1] and ξ in [l,r] of Re(k(u) conj(k(v)) exp(iξ(u−v)))/(2π). Before division, coordinate Lipschitz constants are A(D+A³/2)+rA² in either time and A² in frequency by differentiation. Midpoint boxes with maximum side h therefore incur at most (r−l)h times the sum of these constants. At rational centers ∫|w|² is piecewise polynomial with rational integral. Taylor remainders for negative real exponentials and real sine and cosine are bounded by |x|^(j+1)/(j+1)! at degree j. Enclose π by the alternating arctangent series at one times four. Refining until each candidate width is ≤1/n proves convergence. This is an existence algorithm, with exponential enumeration cost. No numerical global search is claimed.

## FS1286C · PROVED · Explicit finite-speed point

Take [l,r]=[4,204], q=1/50000, g=√(8/3) sin²(πu), H=q+(1−q)∫₀ᵘ g². Use w=a exp(−104iu), a=√(1−q)g/√H. Then R=H and the kernel envelope is exactly √(1−q)g. For u>0, concavity of sine on [0,π] gives g(v)≥(v/u)²g(u) for 0≤v≤u. Since g(u)≤17u²,

1/a² ≥ q/(289u⁴)+u/5

in the interior. The right side has minimum u*/4 at u*=(20q/289)^(1/5)>1/16. Thus a≤8. The derivative a'=√(1−q)g'/√H−a³/2 has absolute value ≤637. Indeed for u≤1/20 use |g'|≤34u and 1/√q<224. Up to 1/2 after that use g'/g≤2/u from tan x≥x. Beyond 1/2 use H≥1/2 and |g'|≤6. Add 8³/2. Hence |w'|≤√(637²+832²)<1050. Both endpoints have zero slope.

By the fourth moment in AT1284C and π<22/7, loss 1−s≤q+16π⁴/(3·100⁴)<26/10⁶. Here s refers to this pulse and matched band source. The bound π<22/7 follows by dividing and integrating x⁴(1−x)⁴/(1+x²) on [0,1], giving positive 22/7−π. Thus under A=8,D=1050 the optimum is between 0.999974 and 1. For comparison the earlier RM1285C trapezoid at carrier 32768 needs D≥131072 on its plateau, with smaller peak A=4. These are different bands and peak budgets.

## FS1286D · PROVED · Transfer to tested records

For 12 identical captures with AT1284A bath replacement, a matched input and trusted upstream masks, the random control error μ≤12·26/10⁶ by the independent flip law. The chance of rejecting this point is ≤C(6000,9)μ⁹<1/400. The RM1285D false acceptance calculation is unchanged. Thus the 30400 slot protocol retains its stated error guarantees. Nominal cycled contrast retention s⁶ exceeds .99984. At fixed measured peak H_max and complex slew S_max the construction suffices for T≥max((8/H_max)²,(1050/S_max)^(2/3)) provided the source band can scale as [4/T,204/T] and other assumptions remain valid. This is a sufficient duration, not the minimum.

## OPEN

Fixed physical source spectra cannot generally be rescaled with aperture. Price that constraint and upstream analyzer errors. No realistic device parameters, interactions or benchmark advantage are inferred here.
