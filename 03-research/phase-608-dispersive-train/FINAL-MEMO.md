# CLOSED · Dispersion, positive energies and access time

## Record check

[607-1](../phase-607-local-gibbs-chain/FINAL-MEMO.md) reopens under both changes. [438](../phase-438-nyquist-exchange/FINAL-MEMO.md) concerns signal design for exchange. [Search limits](bibliography/README.md). The sine spectrum, fixed-window countertest and guard examples were chosen after design. [Exact inequalities](checks/guards.py), [receipt](experiments/guards.txt).

## DTR1 · PROVED · Positive-band propagation with uniform guard control

Time is measured in pulse periods and frequency in cycles per period. In L²(R) with inverse kernel exp(2πiνt), use a carrier ν₀>0 and x=ν−ν₀. Take the jth spectrum

    sin(πx/2) indicator_{0≤x≤2} exp(−2πijx) exp(−iγ cos(2πx)).

The squared envelope periodizes to one by the complementary squares identity, giving orthonormal translates. The last phase acts on their span as exp(−iγ(S+S*)/2) for the bilateral shift S by Fourier multiplication. This is known coherent nearest-neighbor hopping after injection, with dimensionless integrated coupling γ. Call the resulting column isometry E. Prepare [LGC1](../phase-607-local-gibbs-chain/FINAL-MEMO.md) in the undispersed basis and add there, transporting both background and signal. An independent filled negative-frequency sea may replace vacuum below zero, unchanged by this band unitary. It contributes only a fixed term to success-click since success is 1/2. The density interaction is local in train index. Strict locality in continuous time is lost. The time gates act on the full CAR, without projecting the detector itself to positive frequencies.

With h=|γ| the modulus of pulse j is bounded by D/|t−j|² with D=(2+24h+16h²)/(4π). Indeed the extended sine has second derivative measure of variation 2π including endpoint jumps, first derivative L¹ norm 2 and mass 4/π. The phase has first and second derivative bounds 2πh and 4π²(h+h²). Product differentiation and two integrations by parts give the claim.

Restrict input indices to 1,…,n. Let P extend the index interval by g≥1 integer cells on both sides and let Q be time restriction to [1−2g,n+2g]. Then

    ‖(1−Q)EP‖ ≤ ε,   ε²=2D²(1/(3g³)+1/(6g²)).

Indeed the squared Hilbert-Schmidt integral per end is at most D² Σ_{j≥0} 1/[3(g+j)³] by integration over exterior time. Bound the sum by its first term plus the decreasing integral. An initial scratch check summed pointwise squares without the time integral. The corrected bound still passes at the same guard.

## DTR2 · PROVED · The same uniform stability threshold for growing windows

Let X be a difference of incident densities. The raw click matrix difference for all gates in Q is QE R E*Q by LGC3, with R the train response to X including the entire exterior. The fixed success probability cancels all independent exterior terms. On the diagonal the convolution is bounded on ℓ¹, and the Schur multiplier K is trace-norm contractive by averaging diagonal sign conjugations from the Gibbs chain. Thus for s=|r|,

    ‖R‖₁ ≤ L ‖X‖₁,  L=(2+(1+s)/(1−s))/4.

Indeed R=(X+K∘X−diag(K diag X))/4. For s<1/3, LGC3 gives ‖X‖₁ ≤ C ‖R‖₁ with

    C=4/(1−2s/(1−s))+8+8s/(1−s)²

by summing the geometric correction over nonzero diagonals. Outside P only diagonal tails remain, of norm at most s^(g+1) ‖X‖₁/[2(1−s)]. Comparing E R E* to its compression costs at most twice that tail plus 2εL ‖X‖₁ by telescoping the two factors on P. Hence use the conservative coefficient

    1/C − 2εL − s^(g+1)/(1−s).

It is positive for sufficiently large fixed guard independent of n. Above or at threshold compression contracts the LGC3 counterfamily. At fixed window length even below threshold uniform recovery fails for unrestricted train length: compare two single-site inputs translated arbitrarily far from Q. Their diagonal responses are translates of summable sequences and every fixed translated pulse weight in Q vanishes, so dominated convergence applies. These are matrix stability statements, not sample rates.

## DTR3 · PROVED · Local phase information sandwich

For the LGC2 pair choose the two ideal rotated columns V at nominal quadrature. Polar orthonormalization W of QV stays within 2ε of V in operator norm for ε<1, since its singular values before correction lie between √(1−ε²) and one. For the difference A of the two occupation counts, zero on failure, the new score differs in operator norm by at most 8ε by CAR contraction. Both scores have norm one so their squares differ by at most 16ε. A sharper bound on the square follows from A²=n₁+n₂−2n₁n₂. Replacing the first occupation only costs its norm difference since I−2n₂ is unitary, and similarly for the second by telescoping in that displayed order. Thus the square too changes by at most 8ε.

Write q=q_d. The ideal second moment is q, and the derivative of the ideal mean has modulus q. The full state derivative has trace norm q by the phase block in LGC2. Cauchy–Schwarz applied to the classical score and A therefore sandwiches the maximal aperture Fisher information per attempt between

    q² (1−8ε)₊²/(q+8ε)   and   q.

The upper bound follows by granting the full field. At h=1/4, g=128, r=1/2 and d=1 the lower bound exceeds 0.32 versus the independent full-field ceiling 0.25. This compares two known preparations with ideal local gate rotations and a nominal phase. It does not price preparation, slew or calibration. The exact infinite-access formula has not been asserted for a finite window.

## OPEN

Does a noncommuting interaction during propagation preserve the operational advantage after pricing finite control bandwidth?
