# Filled capture separates entropy from minimax recovery
## Record check
[Design](DESIGN.md), [screen](bibliography/), [FP1586B](../phase-1586-filled-parity/FINAL-MEMO.md), [CR1599](../phase-1599-common-recovery/FINAL-MEMO.md), [AR1901](../phase-1901-aperture-recovery/LAW.md), [AX1902](../phase-1902-axis-budget/LAW.md). Reopen 1901-1 and 1902-4 with the same input disk and independent occupied complements. All results use one preparation. No conditioning on a successful detection without pricing its probability.

## FA1903A · PROVED · Fixed channel and two masses
Use the logical disk ρ_θ=(I+θ₁X+θ₂Y)/2 on disjoint m-electron determinants A,B, m≥2. Use 2m independent replicated chiral rows with the positive compact-band packet, finite gate, spectator replacement and linear capture of FP1586B. Before final readout each accessible mode has source amplitude √t (phases absorbed) and an independent gauge-invariant noise row of squared norm 1−t and occupied contribution h. Take known 0<t<1, 0<h<1−t. This is the full combined loading including the dot and detection channel. All auxiliaries used *after* capture are vacuum. Access is to these rows only. Write

    α=(t+h)(1−h),    β=(1−t−h)h,    c=t^m,
    p=α^m+β^m,       w=(α+β)^m.

Then c<p<w since α−β=t and β>0. On each incident word the outgoing diagonal law is a product with occupations t+h on its occupied rails and h on the others. This follows by expanding the occupations and using independent diagonal inputs. The off-diagonal logical matrix unit maps to c times the same matrix unit: its charge difference is nonzero on every rail, so independent rail phase covariance leaves only that output entry. The corresponding normally ordered product requires all 2m source amplitudes. Thus the accessible disk is the direct sum of pρ_{cθ/p} on the original words and a parameter-independent remainder of mass 1−p. The sector with exactly one click per matched pair has total mass w, since each pair contributes α+β. These masses concern different events.

## FA1903B · PROVED · Passive experiment bound
For any classical record write its probabilities as dμ(1+v·θ) where μ is the center probability and v a real two-vector. For unrestricted measurements set b=p. For passive number-conserving interferometers, vacuum extensions and occupation readout set b=w. In each case

    ||v||≤c/b almost surely,     ∫||v|| dμ≤c.                (1)

The integral bound follows from positivity: each effect E contributes c |⟨A|E|B⟩|, and summing is bounded by c by Schwarz on diagonal entries. For continuous records use partitions or matrix densities. The unrestricted pointwise bound follows from the logical block of mass p and the arithmetic-geometric mean inequality.

For passive readout refine to full occupation words and retain any classical network choice. Only m-click words can have contrast. Their effects on the captured rows are multiples of projectors onto Slater vectors because pulling back the output wedge through the one-body isometry gives the wedge of the pulled-back orbitals. Ignore zero vectors and normalize each wedge. Diagonalize the projection onto the A rails within its occupied m-plane, with eigenvalues z_j. The Gram matrices of the A and B projections are then diag(z_j) and diag(1−z_j). Thus its absolute overlap product with A,B is Π√(z_j(1−z_j)). Its center probability, before the effect weight, is

    [Π(α z_j+β(1−z_j)) + Π(β z_j+α(1−z_j))]/2.

Indeed in the m-particle sector each input word gives diagonal weight α^k β^(m−k) for k output particles on its occupied half. The wedge expectation of the tensor power of αP_A+βP_B is its compressed determinant. Average with the reversed assignment. The displayed mean dominates the geometric mean. Each paired factor product equals (α+β)² z_j(1−z_j)+αβ(2z_j−1)². This proves (1), also after classical coarsening by convexity. In particular every such disk record can be simulated by a flagged qubit of mass b and visibility c/b: allocate measure (b/c)||v||dμ to unit directions v/||v||, whose weighted mean is zero. Fill the remaining mass b with a proportional share of the unused measure as zero-vector effects and assign the balance to the fixed flag. This is one-way simulation on the disk.

Balanced mixing within each matched pair attains both inequalities on the informative part. In the one-per-pair sector each of the 2^m words has center weight w/2^m and overlap product 1/2^m. Its sign is the parity of the chosen output ports up to fixed ordering, and one rail phase sets the axis. All other words are blind. For unrestricted measurements use the logical projection followed by an equatorial axis. Both implementations give two informative signs of total probability b and visibility c/b.

## FA1903C · PROVED · Exact objectives on one experiment
At radius 0<r≤1 let H,J be the functions of AR1901. The full quantum entropy to the center is pH(cr/p). The best worst-direction classical entropy, maximum center Fisher trace, minimum worst recovery error through a classical record and minimum such error with the center Petz decoder of that record are respectively

    b J(cr/b),    c²/b,    r(1−c/2)/2,    r(1−c²/(2b))/2.     (2)

Indeed uniform angular averaging gives ∫J(r||v||) dμ, bounded by the first value by the convex chord from zero to c/b and (1). For Fisher trace use ∫||v||² dμ. For an arbitrary classical decoder to the input logical qubit, the equatorial output derivative has trace at most ∫||v|| dμ by the unit Bloch bound. For the center Petz decoder the posterior density is the pulled-back input effect normalized by trace, so its equatorial vector is v and the derivative trace is exactly the Fisher trace. The radial averaging argument of AR1901C gives both error lower bounds, including for biased reconstructions. On uniform axes, return the unit signed equatorial state for an informative sign and the center otherwise. This attains the arbitrary-decoder bound. The Petz decoder instead returns a signed vector of length c/b. Blind outcomes can be merged into one flag so its posterior is the center. The informative effects have equal logical diagonals by branch symmetry. Both output maps are isotropic. The corresponding error bounds also hold on the entire disk of radius r.

Full coherent access has optimal recovery error r(1−c)/2 by antipodal contraction and decoding the logical block unchanged, returning the center otherwise. Thus passive and unrestricted classical encoders tie on optimally decoded recovery, but passive entropy and Fisher information are strictly smaller and Petz error is strictly larger. Strictness follows from w>p and strict convexity of J. The Petz decoder is itself strictly suboptimal for trace-distance reconstruction when b>c. This comparison concerns the center reference and the full input-to-record channel.

## FA1903D · PROVED · Loss of the pure endpoint rate
For the axis protocols of B with N settings, AX1902 applies with mass b and radius cr/b. Even pure incident states have effective radius below one. The optimal shortfall within this design class is of order b q^(2N)/N² for fixed positive r and fixed channel, with q=(cr/b)/(1+√(1−(cr/b)²)). Two equally weighted perpendicular axes already attain both recovery optima within their respective decoder classes. As h tends to zero, b tends to c and the mixed-radius constants are not uniform. At h=0 the inverse cubic pure-input law returns. This is not a setting-count converse for arbitrary multiport networks.

## FA1903E · NUMERICAL · Four-rail control
Take m=2, t=9/10 and combined h=1/20 from the independent loading point of CR1599 with zero occupation perturbation. The incident disk here has only two words. The [exact check](checks/control.py) verifies the masses and recovery separation and tests the determinant inequality on rational angles. [Output](experiments/control.txt). This is an ideal calibrated receiver model, not experimental validation or a proof of strict nonclassicality.
