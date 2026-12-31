# CLOSED · Random orientation and fabrication tolerance
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1520-3. The route splitter position, numerical boxes and count weights are post-design. Keep [1520](../phase-1520-traced-resonance/FINAL-MEMO.md) flight time, labels, collection, ideal frame inversion and detected quadratures. Errors are unknown, fixed independently of the private coins. They may vary by occupied lead and control sector, preserving the occupation-diagonal form. All reported risks concern the incoming complex harmonic.

## RT1521A · PROVED · An exact real multiplier
Use one common nonpointer route of probability .30 and split it equally into B and C only AFTER scattering. Measure total B parity as in [1518](../phase-1518-local-accumulator/FINAL-MEMO.md). The splitter must act identically on the full outgoing spatial mode, including reflected components (or use a conserved path label copied through the same potential). Every history containing a nonpointer carrier contributes zero to the signed harmonic because of the independent fair parity factor. The retained weight at count K is exactly a^K with a=.70. No postselection or count knowledge is required.

Independently, in half the trials in probability, permute the two complementary signal words before scattering by exchanging their orbital pairs, undo the permutation after scattering and conjugate the phase correction. A fermionic orbital permutation can exchange the two determinants with the same sign by mapping their ordered orbital lists into one another. This conjugates the disk coordinate on this family, preserves the four equal cross weights and requires no antiunitary. The diagonal scattering has a complex multiplier independent of z. More explicitly, conditional on a pointer outcome the off-diagonal element is multiplied by the corresponding matrix element between the two controlled environment vectors. Swapping the words interchanges these vectors, conjugating the matrix element because the effect is Hermitian. Conjugating the correction therefore replaces the full multiplier by its conjugate. The fair mean is real. The protocol assumes ideal orbital swaps and coin privacy, with one input and one output permutation on the swapped branch.

For fixed all-A routes and adjacent pointer indices, let the two normalized conditional output vectors per carrier differ from their ideal phased free packets by at most e in norm. The nominal phases on opposite sides of this matrix element cancel: the signal occupation difference is one and the selected pointer difference is minus one, by the Fourier correction of 1517 B. Strip these phases. The two K-fold vectors are each within Ke of the same free product. Their real overlap therefore lies in [1−2K²e²,1] by the squared distance identity. Adjacent seed weights are positive and sum to v=cos(π/17). After division by the ideal gain v E a^K the absolute bias is at most

    2e² E[K² a^K]/E[a^K].

This quadratic estimate does not require zero mean phase errors. The count is K=min(Poisson(3.2),15). The ratio is below 7.258 by finite summation through 14, a geometric tail with ratio 3.2/16 and denominator at least exp(−.96).

## RT1521B · PROVED · Joint perturbation bound
Shift the center of the 1520 cosine taper from k=8π to k+Δ with |Δ|≤.002 and unchanged half-width .015. Replace each conditional two-cell potential V by any real bounded profile Ṽ on the same two cells with 0≤Ṽ≤141 and ∫|Ṽ−V|≤A=.02. This permits sharp boundary displacement. For instance changing a single width by .00014 within its cell at height ≤140 costs ≤.0196. The budget is summed over both cells for each conditional profile. For two height errors alone, each ≤.01, the budget also holds. These are dimensionless sufficient tolerances.

Write x=p−k, |x|≤.017. The bounds in 1520 A apply on this slightly wider interval since p>24 and 2V/p²<.5. In particular the unperturbed full transfer differs from its central value in operator norm by at most (6.75+23·.017)|x|. In the (ψ,ψ'/p) coordinates the generator perturbation has integrated norm ≤A/12. Every unperturbed partial transfer has norm at most 9/4. Expanding the perturbed transfer in ordered integrals therefore costs at most

    r=(9/4)[exp((9/4)A/12)−1] < .011

in additional operator norm, since the term of order j contains j+1 partial transfers. Bounded measurable profiles suffice by the integral equation. The change of basis to traveling amplitudes is unitary. For the perturbed amplitudes r_p,t_p use the bottom row (c,d) of the perturbed transfer. Since r_p=−c/d, t_p=exp(−2ip)/d, |d|≥1 and the nominal central row is (0,d0) with |d0|=1,

    sqrt(|r_p|²+|t_p−t0|²) ≤ r+9.2|x|.

Indeed the row difference has norm bounded by the transfer difference and the extra numerator phase variation costs ≤2|x|. Conservation of flux gives |r_p|²+|t_p|²=1, so the squared left side equals 2−2 Re(conjugate(t0)t_p).

Apply the finite-time projection of 1520 B with potential norm 141 replacing 140 in J. The proof uses only p>24, the fixed support and taper derivative norms, unaffected by translation. The stationary solution remains differentiable in p by the transfer series. Thus the squared distance to the phased free packet is bounded by

    e² ≤ (r+9.2 sqrt(Δ²+2w²/(10π²)))² + 4J,   w=.015.

This follows from the real projection identity, integration against the momentum density and Minkowski. It gives e²<.001493. The packet tail term is an additive floor, so the quadratic error claim refers to vector deviations, not a claim that every mixed derivative of finite-time risk vanishes.

## RT1521C · PROVED · Matched comparison and failure controls
At 100000 independent trials the corrected projected estimate has worst disk risk at most

    112 exp(1.92)/(100000 v²) + (2e²·7.258)² < .008378.

The last numerical enclosure uses the unrounded count and distance upper bounds in the check. The second moment follows from the unchanged populations and the 1471 disk channel. For the timing-only benchmark the fair 0,π label average has modulus ≤2e per hit by the vector triangle inequality. The 1519 D bound with 4e² replacing 4ε² gives risk >.010016. This is a comparison with label-independent timing and no scattered-waveform access. The two rows in the certificate use (|Δ|,A)=(.001,.01) and (.002,.02).

If B and C instead scatter differently before parity randomization, a K=1 example has their signed contribution .15 w(exp(iδ)−1) for a relative B phase error δ. With w=i the real part is −.15 sin δ, linear even after orientation averaging. Likewise a private-coin-dependent phase can reverse sign between orientations, defeating conjugate cancellation. These are channel counterexamples to dropping the stated symmetries. The protocol does not certify splitter mismatch, swap infidelity, or material tolerances.

## Decision
A shared inactive path and a private swap protect phase reconstruction under bounded profile errors. Next test whether the same robustness can survive imperfect orbital controls without assuming a trusted noiseless swap. Hardware, priority and all gates remain open.
