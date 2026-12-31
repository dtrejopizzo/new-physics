# CLOSED · Strict separation with an inaccessible trial budget
## Record check
[Screen](bibliography/). Reopen [1707 B](../phase-1707-aperture-witness/FINAL-MEMO.md) at finite trial cost. The first single integration bound missed the desired half-distance estimate. The second integration and boundary strip were added during analysis. Priority OPEN.

## AC1708A · PROVED · Full aperture rival
Use exactly the stored four-mode preparation, vacuum elsewhere on the readout lines, inaccessible spectator and loss port of 1707. The test is before signal insertion. Compare independent identical preparations against the convex Gaussian class with the same readout. Let Q restrict to the original centered interval of length T on the signal line. Write L=BT/π≥4 where B is angular half-bandwidth. With the notation of 1707 B,
    t=‖Q(I−P_band)g‖²/β,   r=‖Qd‖².
These are the powers in the entire aperture, not the powers for a particular detector gate. By even/odd symmetry the projected orbitals are orthogonal, as are their inaccessible complements. Splitting each orbital into these two parts gives precisely the loss channel of 1707 A, tensored with vacuum on other accessible modes. In particular a detector storing all window modes has no extra parameter-dependent system.

Replace the coherent pair component by an equal classical mixture of its two occupation words, leaving the other components unchanged. This is a mixture of Slater states already at the source. The accessible states agree except for the coherence between bb and dd. Purify the subnormalized surviving pair by attaching one label to (t|bb⟩−r|dd⟩)/√6. For the rival keep that label on the dd term but assign an orthogonal label to bb. Use identical orthogonally labelled purifications for all common remainder terms. The total overlap is 1−t²/6.

For n copies and any accept effect the difference of acceptance probabilities is at most
    D_n=√[1−(1−t²/6)^(2n)].
Indeed the difference of the two pure product projections is traceless with rank at most two and squared trace norm in the Hilbert–Schmidt sense 2D_n², hence eigenvalues ±D_n on its nonzero support. Any accessible effect lifts to an effect on these purifications. This includes collective, adaptive and randomized downstream protocols. The two errors sum to at least 1−D_n, so requiring each ≤.01 needs D_n≥.98. No assumptions about basis choice or detector noise can improve this input comparison without changing the accessible experiment.

## AC1708B · NO-GO · Even 1.2 million windows do not suffice
Set f(y)=(y²−1)^(−2) for y≥4. By the spectral density in 1707 B,
    1−β ≤ (4/π²) ∫₄^∞ (1+cos πy) f(y) dy
          ≤ (4/π²)[(16/15)²/(3·4³)+32/(3375π²)] = H.
The first term uses f≤(16/15)²y^(−4). Integrating the oscillatory term twice kills the sine endpoint. Its magnitude is bounded by (|f′(4)|+∫|f″|)/π²=2|f′(4)|/π² since f is convex decreasing. Thus t≤H/(1−H)<.002802092. With π>3.14 and x the rational upper bound on t²/6 in the [check](checks/local.py), for the tabulated n divisible by 100 we have
    (1−t²/6)^(2n) ≥ (1−nx/100)^200
by Bernoulli's inequality with positive base. At n=100000 the squared overlap exceeds .769591, giving D_n<.49 and maximum error above .255. At n=1200000 it exceeds .042188, still greater than 1−.98². Monotonicity covers smaller budgets. The numbers are lower bounds on difficulty, not estimates of optimal error.

## AC1708C · PROVED · Matching sample exponent
The least number of iid original windows for both errors ≤.01 against an iid convex Gaussian null grows as Θ(L⁶) in this ideal gate family. For necessity repeat the absolute tail bound at L without cancellation, obtaining t=O(L^(−3)) uniformly from β≥15/16. By Bernoulli, D_n²≤nt²/3.

For sufficiency first show t≥c L^(−3) with c>0 independent of L. In dimensionless time x=u/T the normalized out-of-band tail √T times the out-of-band part of g evaluated at Tx equals
    (2√2/π) ∫_L^∞ cos(πy/2) cos(πyx)/(1−y²) dy
after demodulation, by Fourier inversion. At x=1/2 the absolute integral without prefactor is at least 1/(2L)−1/(2πL²): replace the denominator in magnitude by y² and integrate the oscillatory half once by parts, bounding the endpoint and derivative integral separately. Moving inward by at most 1/(100L) changes the integral by at most
    (16/15)[π log(8)/100 + 1/4]/L.
Indeed use the Lipschitz bound πy/(100L) up to 8L and the bound two beyond. Since log 8<2.1 the remaining magnitude exceeds .1/L. Integrating the squared amplitude on this strip gives the claim. Also r>.54 by 1707 B.

Use the normalized projected b,d modes and the three independent randomized settings of 1706 D. Let Y=3s_j 1_{D_j}−1_{N=2}, and set h=t/80. At the alternative E Y=tr(2r−1)/3≥h by 1707 A, and no full word occurs. Report non-Gaussian only when no full word occurred and the mean Y exceeds h/2. At a convex Gaussian null the weighted inequality of 1707 A gives E Y≤λ+Pr(N=4)/λ. If the full-word probability is below h²/64, choose λ=h/8 to get E Y≤h/4. The variance is at most nine by the range [−4,2], so Chebyshev gives false-positive probability at most 144/(nh²) and alternative miss probability at most 36/(nh²). Otherwise the probability of no full word is at most exp(−nh²/64) by independence. Taking n≥14400/h² suffices. This avoids paying the square of a diverging full-word penalty in the sample exponent. It assumes calibrated ideal mode resolution and no dark counts. Constants are not optimized.

## AC1708D · NUMERICAL · Certification
[Rational replay](experiments/local.txt) encloses tail, projection, squared overlap and strip constants. The loss of statistical power arises from the b orbital, even though d clears its convexity threshold. This result does not rule out changing the source, observing an auxiliary port or measuring outside the prescribed aperture. Next test a redesigned mode allocation within a finite control budget. All gates OPEN.
