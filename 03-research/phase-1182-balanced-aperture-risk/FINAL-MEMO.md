# CLOSED · Lossy finite-aperture disk reconstruction

## Record check

Reopen [1181-3](../phase-1181-fixed-array-risk/FINAL-MEMO.md) with losses and nonempty Slater supplies. Change the preparation for all arms. Equal logical populations remove the curvature surcharge in 1181B. The [screen](bibliography/) is preliminary. Prior radii and comparison budgets were chosen after inspecting analytic bounds. The [check](checks/balanced.py) certifies the selected inequalities without simulated data.

## BAR1182A · PROVED · Model and result

Use [1160A](../phase-1160-traceless-disk-source/FINAL-MEMO.md) with D=2, three Pauli tails and **a=b=t=1/2**, replacing the previous 3:1 mixture. The logical block has eigenvalues (1±|x|)/2. All |x|≤1 are allowed and either bank alone has constant state by the same tracelessness argument. The unknown quantity is complex two-electron coherence. This is a designed continuous family, with a specified preparation and common phase convention.

Use the same six collected modes for every strategy, N=100000 independent copies, p=1/2 per bank and P=p². Normalize worst squared complex error by NP/4=6250. Allow classical adaptation between copies throughout. For the sharp sea aperture below the minimax risks satisfy

* One forward message with unknown stationary visibility v in [0.999,1] and independent flagged Bob survival 1999/2000 has risk <0.984856.
* Instantaneous fixed global passive arrays with arbitrary vacuum ports and conditional mean at most two additional occupied Slater orbitals per shot have risk >0.985201.
* Instantaneous independent local measurements with arbitrary local resources and shared randomness, without shared entanglement or within-shot messages, have risk >1.611349. Both records may be combined after measurement.

The last comparison guarantees over one third reduction in worst risk. It does not apply to global mixing. No inter-copy quantum storage or access to uncollected modes is allowed. Controls except for the stated channels are ideal.

## BAR1182B · PROVED · Converse

First replace the residual sea ports by vacuum. Disclose the transmission flags. Only double arrivals carry information. Conditional on both, the normalized central Fisher trace deficit is at least

    d_global = 1/[36(r+3)],     d_local = 1/2.

Indeed the head and tail variance factors in 1181A now average to (2+4)/2=3. The register obstruction in [1164A](../phase-1164-fixed-array-fisher-gap/FINAL-MEMO.md) is independent of the weights. The variance proof of [1165A](../phase-1165-slater-variance-latency/FINAL-MEMO.md) gives ab/[(D²−1)²(r+3)] with the updated numerator ab=1/4. Jensen permits conditional mean r. For local measurements [1163A](../phase-1163-message-basis-law/FINAL-MEMO.md) uses only positive a,b summing to one. Its frame bound with one setting message gives trace fraction at most (1/3)/(1/2+1/6)=1/2.

For a radius R<1 take B=I−xxᵀ/2. For each induced qubit effect write its conditional probability w(1+l), l=u·x. Positivity gives |u|≤1 and E_w u=0. Then

    (|u|²−l²)/(1+l) = 1−l−(1−|u|²)/(1+l).

Since E_w(1−|u|²)≥d, the weighted Fisher trace after averaging flags is at most P times

    1−d/(1+R)+|x|⁴/[4(1−R)].

This direct identity allows the endpoint coefficient even though 1181B used a strict inequality. Conditional scores add over histories. Using the prior proportional to (1−|x|²/R²)^m on the disk of radius R, apply the integration by parts in 1181C with β=k=1 and likelihood information multiplied by P. With q=R²/(m+2), s=2qR²/(m+3) the normalized lower bound is

    (1−q/4)² / [1−d/(1+R)+s/(4(1−R))
       + (4m(m+1)/(R²(m−1))+6+9q/4)/(NP)].

Use (R,m)=(1/2,14) for global r=2 and (1/4,4) for local.

## BAR1182C · PROVED · Achievability and continuum transfer

Use n=N/2 copies per quadrature. For a selected phase ξ=1 or −i use Alice rows h/√6 ± ξ z_j/√2 on head and tail coordinates. The six rows resolve identity. Send j for Bob to measure Pauli j. On double arrivals and storage survival the logical rows have ratio ±ξλ with λ Bob's eigenvalue, by the common tail factor 1/√3. Dephasing multiplies the product bit mean by v for X,Y and by one for Z. Each j has probability 1/3 since the opposite signs cancel cross terms. Thus after ignoring j the bit mean is g x_i with g=(1+2v)/3. No estimate of v is used.

For K successful trials divide the bit sum by g₀(K+√K), g₀=1499/1500, returning zero for K=0. Project to the disk. With η=P·1999/2000, K has binomial law (n,η). The bias check n(1−g₀)²≤(1+g₀)² and [1175B](../phase-1175-finite-shot-curvature/FINAL-MEMO.md) give the unnormalized upper bound

    2/g₀² [1/((n+1)η)−2/(nη+1)^(3/2)+12/((n+1)(n+2)η²)].

Finally use [1108B](../phase-1108-shared-collector-separation/FINAL-MEMO.md) with K_modes=6, smoothing index 48, carrier 576 and band [384,768] in cycles per aperture, as in [1161](../phase-1161-crossed-passive-disk/FINAL-MEMO.md). The band eigenvalues exceed 1/2 so its filler construction works at p=1/2. The six residual modes have nonvacuum probability at most 12·4^(−48) per copy independently of x. The common experiment agrees with vacuum on the all-empty component, including adaptive histories. Extend the receiver arbitrarily on invalid patterns and project all estimators to the disk without increasing loss. Both risk bounds therefore change by at most 6250·4N·12·4^(−48) in normalized units. The [receipt](experiments/balanced.txt) includes this correction in each direction.

## Limits and next decision · OPEN

The source, collection and phase reference are trusted. The finite signal band does not price switching bandwidth. No claim of feasible delay, preparation fidelity, temperature tolerance or advantage over unrestricted global supplies follows. The proof loses the global deficit as r grows. Seek a supply-independent constraint on the complete count statistics or an explicit approaching sequence. Audit priority independently before publication.
