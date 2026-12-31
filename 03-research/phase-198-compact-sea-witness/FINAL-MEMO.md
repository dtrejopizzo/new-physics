# CLOSED · Time-limited modes exclude convex Gaussian states

## Record check

[Live sea](../phase-197-live-fermi-bath/FINAL-MEMO.md), [four-mode bound](../phase-091-paired-mixture-witness/FINAL-MEMO.md), [sources](bibliography/), [check](checks/). Route 197-1 reopens with a finite aperture. Priority OPEN.

## CSW1 · PROVED · Compact partner

Use the LFB1 real unit sine f supported on [0,W] and let P be the negative-frequency projection. Put J=2P−I. Then Jf is purely imaginary and orthogonal to f by the even Fourier power. It is odd under reflection around W/2 since f is even there and J reverses sign under reflection. For D>0 the mass of Jf outside [−DW,(1+D)W] is at most 2/(π²D). Indeed at distance y>0 outside the support the integral kernel has modulus 1/(π|x−x'|). To derive it multiply the signed Fourier multiplier by exp(−ε|ν|) and integrate both half-lines, obtaining up to sign i(x−x')/[π(ε²+(x−x')²)]. Dominated convergence away from the support and L² convergence of the multiplier identify the limit. Thus |Jf|≤√W/(π y) by Cauchy–Schwarz. Integrate the square on the two tails.

Take a real cutoff equal to one on that interval, falling linearly to zero over DW on each side, and normalize its product with Jf to get g. The retained norm is nonzero for the D used here. Then g is orthogonal to f by reflection and r=⟨g,Jf⟩≥1−2/(π²D) since the normalization divisor is at most one. Both modes have half occupation by Fourier symmetry. Hence u=(f+g)/√2 and v=(f−g)/√2 diagonalize the compressed sea with occupations p=(1+r)/2 and 1−p. The initial law in those two modes is the product in this basis by gauge-invariant Wick factorization. In particular the probability of v alone is (1−p)², not 1−p. Both modes lie in a single aperture of length (1+4D)W. They are in H¹ since J preserves H¹ and the cutoff is Lipschitz.

## CSW2 · PROVED · Unconditional non-Gaussian score

Use the same interrupted diagnostic as LFB2. In the control and free interaction picture take system modes plus and minus on rails 1,2, and bath modes u,v. The initially occupied rail 3 is a spectator in the frozen calculation. Write |00〉 for plus and u occupied, |11〉 for minus and v occupied. Use the Bell vector (|00〉−i|11〉)/√2 and its projector F. This is a local phase choice of GW1. On the entire four-mode space use the observable

    O = 2F − Π₂ − Π₀ − Π₄

where Π counts total selected occupation. Its norm is one and its expectation is nonpositive on all convex mixtures of parity-invariant quasifree states by GW1 and the arithmetic mean inequality. No shot is discarded. F is accessible by the usual two-qubit identity (I+XX−YY+ZZ)/4 after a local phase change, with I the joint single-per-side projector and each Pauli zero off its single sector. This identity follows by expanding the four matrix units. Local passive rotations and number resolution suffice. The system basis change includes undoing the known pulse frame.

Freeze the interaction-picture generator at zero. With one selected bath particle the generator is X⊗X/4 in dimensionless time because Q exchanges plus and minus and f=(u+v)/√2. The u-only input gives score sin(s/2) at time s, and the v-only input stays in the opposite two-dimensional subspace with score −1. Empty and double bath terms have odd total selected number and score zero. The spectator yields the same ordering phase for both system modes. Thus the frozen score is

    p² sin(s/2) − (1−p)².

The full dynamics need not preserve these four modes. LFB2 bounds the dimensionless generator Lipschitz constant by L=π/40+768π. Duhamel bounds the unitary difference by Ls²/2 and the score difference by Ls², including all unobserved modes. At D=128 and s=1/100000 the [receipt](experiments/compact.txt) certifies score above 0.0000039 by π>3, π<22/7 and sin x≥x−x³/6 for this x. Therefore even the restricted four-mode state is outside the closed convex Gaussian hull.

This is an expectation on the first interrupted trial. A finite support in the free comoving coordinate does not supply a causal coupler or a statistical demonstration. In particular the tiny margin is unsuitable for a claim of power at the program budget. Next test a dedicated, longer diagnostic without echo and price every outcome against both Gaussian and local classical nulls.
