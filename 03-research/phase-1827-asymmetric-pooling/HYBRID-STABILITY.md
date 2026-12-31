# Stability under a mean first-orbital deficit

## Record check
[Design](DESIGN.md), [screen](bibliography/), [CE](HYBRID-SITES.md), [CI](UNIFORM-LIFT.md), [CK–CL](LIFT-GAP.md), [CZ–DA](RIGIDITY.md), [FQ](COMPLEMENTARY-ROUTES.md). FQ prices mixed edges sharply near balance. Here use a coarser uniform perturbation with no branch or second-mode cutoff. The split, surplus and conservative constants were selected after inspection. [Rational certificate](checks/hybrid_stability.py), [output](experiments/hybrid_stability.txt). Priority OPEN.

## AP1827FR · PROVED · Orientation-free bound

At the independent disk center with η=4/5 use CZ's rank-2N missed projection R and normalized mean J. In each local diagonal block Q choose a leading unit eigenvector u with eigenvalue x and absolute branch probability difference z. Set t=Tr Q, T=t−x and sum over all N copies:

    D=Σ(1−x),     G=Σ(T+z²)(3−T).

Then

    √J ≤ √(5/9 − G/(2400N) + 101D/N) + 10²³√(D/N).

The constant is for asymptotic control only. At a degeneracy any eigenvector choice works. In particular the bound requires neither small total intersite mixing nor a second eigenvalue lower bound.

### Hybrid reference experiment

Call a site regular when its smaller to larger branch amplitude ratio r is at least 1/20. Use local bases with u=(a+r c)/√(1+r²), after exchanges. All other sites stay four-mode. On regular sites impose the u derivative only temporarily on local and two-site test columns. Compress R to the direct sum of the remaining triples and the four-mode sites, obtaining a positive contraction P. Local regular trace is T. Use the actual R columns in all commutator tests on retained observables. In the auxiliary derivative kernels the components along regular u vanish, so these tests use P there. No intersection projection is required.

Use the triple donors of CE on regular sites and only swapped C donors on the others as specified below. By the descent of CI the restriction of each raw functional to its derivative kernel has norm bounded by its counterpart after tracing out the regular u modes. The argument works on a mixed pair by using the identity on the four-mode factor. The projected pair words at a regular site remain nonzero and orthogonal, and removing u from either pair leaves a supported partner. The embedded triple donors preserve projected support, as do the full C rows taking a pair to a single. Thus both terms of CI's commutator pairing descend. The mean squared norm of the kernel projections adds over local and unordered edge functionals by centering and number charges. Local number conservation and total two-site number conservation suffice by gauge averaging.

The CE accounting needs only P²≤P. In fact each exterior squared row mass is bounded by the diagonal of P−P_local², in either orientation. Replacing these masses by the projection budgets increases the assigned nonnegative prices before subtracting the balance baseline. In particular use the full budget for the balanced exterior term and its rescaled version together, as a single nonnegative upper cost. The flag and incoming surcharges also have nonnegative coefficients. On mixed edges no single creation reverses the wrong-branch C donor. Thus the individual mixed recipient prices of CE apply even with different C coefficients.

On a regular site strengthen CE's surplus in units g=4/15 by subtracting

    (T+z²)(3−T)/1000.

The replay implements the same two endpoints in squared partner spread and both choices of mean diagonal weight. The subtracted term is independent of both. The polynomial has separate degree at most two in partner trace, flag weight and imbalance on each strip. Exact conversion from endpoint and midpoint evaluations to tensor Bernstein coefficients proves nonnegativity on 68 boxes. Since g/η²=5/12, the normalized cost is at most 5(3−T)/18−(T+z²)(3−T)/2400. Replacing 3−T by 4−t only enlarges this.

### Near-polar sites

Here (T+z²)(3−T)≤4. Use the same allocation 5(4−t)/18 minus this site's surplus divided by 2400, allowing an additional 101(1−x).

* For x<.99 use no donor. The uncorrected cost one fits.
* For x≥.99 and t≤29/8 use the single leading C test of CZ along Ru/x. The squared visibility 1−z²=4r²/(1+r²)²≤.01. The normalized cost is at most 1−1/(1+5/100+2(43/25)/99), strictly below 5(3/8)/18−4/2400.
* For larger t use [A](TRACE.md). With δ=4−t, A gives 9t²−(5t−2)c≥10δ and c≤8. Thus the slack is at least 10δ/144, whereas 3−T≤δ. This includes complete discard.

All these full-site tests use R on the physical orbitals and have the stated exterior upper costs after compression. Summing the allocation gives the radicand times N in normalized units.

### Uniform bound on the correction operator

Work on one or two sites with at least one regular site. On supported inputs use unweighted Hilbert–Schmidt column norm temporarily. Let ε be the combined commutator norm for the one or two chosen annihilators. Put A equal to projection onto their common vacuum, C=AX on supported inputs, and a_S the ordered sector annihilations including the identity. The column

    Y=Σ_S a_S* C a_S

commutes with the chosen annihilations on support by sector extraction and the CAR. Its distance to X is at most 3ε, since their sector differences are A[a_S,X], each single costs its own error and the double costs at most the sum by downward closure. The supported block of Y need not be Hermitian.

Write A₀ for A restricted to supported inputs and H=A₀* C−C* A₀. The supported skew difference of Y is Σ a_S* H a_S with the annihilations restricted to support. This map is the product of I plus the two commuting square-zero maps H↦a_i* H a_i (one factor for one omission). Its inverse replaces each plus by minus, hence has norm at most four. Thus ||H||≤4·2·3ε.

The nonzero singular values of A₀ are at least 1/401. Indeed the supported physical words in the rotated single basis project to orthogonal nonzero words or zero, with each surviving pair length at least 1/√401. Make A₀* C Hermitian by keeping its zero rows zero, zeroing the corresponding columns and symmetrizing the remaining square block. The change has norm at most ||H|| and lies in the range of A₀*. Lift it through that map at cost at most 401||H||. Reconstruct Y with this corrected C, at additional distance at most four times that cost. It is now a Hermitian column on support and extends by adjoints. All steps preserve particle number. Returning to the state norm costs at most 25 by the smallest positive product weight. Thus distance to the kernel is bounded by L times the stacked derivative norm, with

    L=2·10⁶ > 25·3(1+4·401·4·2).

This bounds the minimum norm right inverse on the adjoint range, also on a mixed pair. The rank is constant on the regular interval by continuity and this uniform singular gap.

### Returning to the physical receiver

Use the centered and identity decomposition of CL. Details of the constants follow to make the batch uniformity explicit. A raw functional minus its kernel projection is represented by minimum norm correction labels at regular endpoints. Their derivatives may use (I−R)u_i on retained columns, since the Ru_i derivatives vanish. The squared lengths sum to at most D. Embedded donors for physical R columns have norm below 1000 per orbital. For regular hosts this follows from the imbalance floor 1−399/401 and the contractions in CE, with at most three triple coordinates combined by a unit orbital. On full hosts A's multiplier t/c≤2/t for large t and the normalized single C test uses multiplier at most 2/.99. These bounds include arbitrary local unitary changes. Use canonical physical coordinates throughout.

By [AQ](GRADED.md) each ordered entry of R costs at most 3000 times its modulus before correction. The local raw norm including the score is below 10⁵ by 16 entries. On an edge there are at most 32 entries with total squared mass summed over incident edges at most eight. Distinct edges at fixed correcting endpoint are orthogonal by the remote odd charge. Thus the centered label norm at each endpoint is below 10⁶ L. As in CI the graded derivative adjoint leaves this endpoint centered, and at most three sites occur in each tensor support. The centered repair norm is at most 4·10⁶ L√D.

For the identity component at correcting endpoint i on edge ij, temporarily fix its amplitude ratio to a common s in the minimum-norm processing operator only. Freeze all raw donor data. At each j this linear processing is independent of i in the ordered graded coordinates with i first. Its norm is at most L. The derivative with respect to s has norm at most 9L² by CL's three-term inverse derivative formula and AQ. Integrating from 1/20 with input masks 1_{r_i≥s} therefore costs an effective M=L+9L²≤4·10¹³. Whether j is regular is fixed for its output block.

Explicitly, for each of 16 physical index pairs and each direction, multiply scalar inputs at i by the off-diagonal routing submatrix of R, with transpose or conjugation as required. Its norm is at most two. When i donates, the inputs first multiply its donor columns of norm at most 1000, and the routing matrix acts tensored with the identity on these common column coordinates. When j donates, multiply by its donor after routing. Pairing with the fixed coordinate derivative costs at most √5. Real and imaginary components may be handled separately. Even allowing factor two for each of splitting and recombination gives a block norm below 10⁷ M. This uses donor dependence only in the input or output multiplication, never an entrywise norm estimate on R.

Apply this block bound to the real coordinates of the error vectors (I−R)u_i. Their total squared input norm is at most D. As in CL the graded adjoint on the remaining odd column at j adds at most √80 by eight real coordinates per site, squared derivative bound five and at most two choices of j per centered support. The two repair bounds divided by η fit 10²³√D. Taking the triangle inequality in the averaged two-axis direct sum proves FR.

## AP1827FS · PROVED · A necessary condition for sustained gain

For any sequence in FR with D/N→0, limsup J≤5/9. More quantitatively, if J≥5/9+ε for ε>0, then

    D/N ≥ ((√(5/9+ε)−√(5/9))/(10²³+11))².

This follows by dropping G and using square-root subadditivity. Thus a fixed premium requires an extensive sum of local leading deficits, regardless of the orientations. This condition is necessary only.

If 3 divides N, D/N→0 and J≥5/9−o(1), then FR forces G/N→0. In CZ's notation the mixing mass b obeys

    b ≤ D/N + Σ T(3−T)/(3N) ≤ D/N + G/(3N),

because the three trailing squares sum to at least T²/3. Consequently CZ gives d→0. Conversely d→0 implies D/N→0 by testing the comparison lines, and DA and CZ give J→5/9. Thus, within the first-deficit limit the only asymptotic saturators are close in normalized squared Hilbert–Schmidt distance to the independent equality family. The bound does not identify a unique decoder.

### Separation from vanishing mixing

On 4m active sites choose arbitrary orthonormal frames u,v,w,z per site. Miss √(1−δ)u_i+√δ w_{i+1} cyclically and a rank m Fourier projection on v in each of two groups of 2m sites. Add m wholly omitted copies. The missed rank is 10m. For 0<δ<1/2 the active spectra are (1−δ,1/2,δ,0), so D/N=4δ/5, G/N≥1 and b≥1/5. The inequality on G uses (1/2+δ)(5/2−δ)≥5/4. Arbitrary frames can include near-polar and balanced first modes in one batch. As δ→0 the upper limit is at most 5/9−1/2400 despite extensive mixing. This example does not estimate achievable joint classical information.

### Boundary

The large constant does not allow replacing FQ at its finite leakage threshold. A universal half-budget result still needs a comparison at nonvanishing D/N. The proof concerns the two-axis SLD benchmark at the disk center only.
