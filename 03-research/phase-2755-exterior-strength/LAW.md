# A shot-resolvable ideal source with an extreme time-scale requirement
## Record check
[Screen](bibliography/). Resume [2754](../phase-2754-matched-holes/LAW.md) with quantitative exterior projections. Unlike its existence argument, rotate x rather than y and allow the first exterior test to be complex with balanced norms. Priority open.

## ES2755A · CONDITIONAL · Contract
Use MH2754A, n=1/2, ideal locked phase and the fixed feasible graph below. Both hypotheses and both receiver classes see the same prepared modes. Trials are independent, equal prior, with blind guesses scored against withheld labels. The null ceiling is computed from the exact unpaired normal kernels under these assumptions. No inferred hardware fidelity or fitted nuisance parameters.

## ES2755B · PROVED · Exterior projection
Let J extend by zero on the line, O=I−JJ*, P the positive-frequency projector, F the isometry of the two incident orthonormal profile orbitals (before taking their ±i combinations), U=J*F, A=J*(I−P)J. For the first normalized detector mode x project OPJx off ran OF. The residual is r=O(PJx−Fβ), where

    Q=I−U*U,  c=U*Ax,  β=Q⁻¹c,
    k=||r||²=〈x,(A−A²)x〉−c*β.

Indeed F*OPJx=c. Q is positive definite by band analyticity. For w=(I−A)x−Uβ, the negative-frequency norm squared of r is 〈w,Aw〉 since PJx−Fβ has positive spectrum. Also 〈Jx,Pr〉=k.

## ES2755C · NUMERICAL · Feasible graph
[Exact control](checks/control.py) uses the two resolvent graph construction of [2653](../phase-2653-quadratic-conversion/checks/control.py) at the displayed rational parameters in the script. No optimizer accuracy is assumed for this lower bound. The graph columns have projections e,v by the linear residue solve. Their Gram g and compressed contrast diag(1,−1) give the normalized generalized eigenvectors in the script. In the orthonormalized real profile basis the two input columns form the triangular matrix U. The sum of their projectors gives twice the normal midpoint increment.

To reproduce B use the same spectral moments as 2653 through order three in A. With L=1/(λ+p), R=1/(q−λ), expand λL=1−pL, λR=qR−1 and LR=(L+R)/(p+q). For example λ³LR=−λ+p−q+(q³R−p³L)/(p+q). The cubic expression is only needed for 〈w,Aw〉. [Output](experiments/control.txt) encloses k>0.0593 and the negative fraction strictly between .464 and .465. The original fixed-point parser scaled decimal inputs twice and tripped the log-domain guard. The corrected parser supplies both integer endpoints.

## ES2755D · PROVED · Balanced first pair
Approximate r/√k by normalized complex smooth exterior tests orthogonal to F. Density follows by correcting the two overlaps with fixed smooth exterior tests whose overlap matrix is invertible by Q>0. The positive fraction α is then within (.535,.536), with aperture overlap arbitrarily close to √k. Add an exterior correction to balance the norms. Specifically choose a smooth unit exterior vector v with ||Pv||²=γ arbitrarily small and orthogonal to F, both spectral components of the approximant and PJx. A fixed exterior bump modulated to increasingly negative frequencies has this limit and converges weakly to zero. Correct the finitely many constraints by fixed smooth exterior preimages of a basis of their attainable values. Add v times √((2α−1)/(1−2γ)). Both spectral norms squared now equal α+γ(2α−1)/(1−2γ), which can be made <.537. Normalize each projection by that common norm. Their restrictions are opposite and the electron restriction g₁ has |〈x,g₁〉|>.332 by C. Both modes have finite energy.

## ES2755E · PROVED · Second pair
Use a real unit exterior test just outside one edge. In distances s,t>0 inside and outside that edge, the magnitude of the cross kernel of P is 1/(2π(s+t)) with constant phase. In logarithmic coordinates, after multiplying by square roots of distance, twice this map has convolution kernel 1/(2π cosh(v/2)). Its integral is one by substitution exp(v/2), and its second moment is at most 32/π by the exponential envelope. Test both sides with the same unit sine arch on a log interval of length 50, zero outside. Its squared derivative norm is π²/50². Translation by v changes the function in norm by at most |v|π/50. Thus the overlap for twice the map is at least 1−16π/50²>1−51/50².

Slide both arches toward the edge until the inside one fits in the window. The outside vectors converge weakly to zero by shrinking support. Smooth approximation and finite real-linear overlap corrections as in D therefore preserve a strict bound ||g₂||>.690 after normalizing the positive projection by √2. Impose orthogonality of the two global electron modes, the two global sea modes, the second electron to F and g₂ to x,y,g₁ and ran U. The restriction g₂ is purely imaginary since the test is real and vanishes inside. Consequently z=g₂/||g₂|| has sea mean 1/2 by frequency symmetry, hence post-loss occupation .4. This trial spans a distance ratio exp(50) in its main arch even before further sliding. It is not a device prescription. An earlier .705 target failed its proposed edge estimate. The certified trial uses .690 instead.

## ES2755F · PROVED · Decision
By MH2754D align the common pair so 〈a_x* a_z*〉=H>.8·.332·.690 after loss. Keep y and rotate x to c a_x+s a_z* with s/c=.23, c,s positive. Guess plus on first occupied and second empty. The midpoint first mean becomes c²A_x+s²(1−.4)+2csH and its contrast becomes δt c². All normal and anomalous cross entries with y remain label independent. Hence by Wick the success is

    [1+δ{t(1−A_y)+u A_x+2uHcs−s²[t(1−A_y)+u(A_x−.6)]}]/2.

Here δ=.8d and t,−u are the two compressed contrast eigenvalues before multiplying by δ. Substitution of the lower H gives [success above .67388](experiments/control.txt), exceeding the global passive ceiling .668734212368631 by more than .00514. The .67388 threshold is conservative, not an optimum. Exact aperture normal cancellation holds. Finite excitation energy follows from smooth tests but the construction provides no realistic upper energy or slew budget.

## ES2755G · NUMERICAL · Shot test
For a preselected receiver reject the passive ceiling at 67125 or more correct guesses in 100000 trials. By uniform coupling the upper null tail increases with success and the lower alternative tail decreases. [Control](checks/control.py) evaluates both conservatively at .66874 and .67380 by summing all binomial masses relative to the mode with adjacent ratios and outward integer rounding at scale 10³². The upper bounds are .04611624 false positive and .04247827 missed detection. These trials exclude source verification, calibration, optimization and model checks. No claim of a budgeted Pillar IV demonstration follows. Next remove the extreme scale separation or prove a priced obstruction.
