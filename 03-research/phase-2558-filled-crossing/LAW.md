# A local count in a filled chiral band
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2557](../phase-2557-chiral-crossing/LAW.md), [2556](../phase-2556-sea-mask/LAW.md), [2555](../phase-2555-direct-control/LAW.md). Replace finite excess orbitals by stationary projectors on the whole line. The certificate resets the angular tolerance after frequency enumeration to avoid variable shadowing.

## FC2558A · CONDITIONAL · Source and receiver
Keep SC2557's positive-band marked signal paths, common coupling per species across four rails, separate standards and kinematics with 0<u<v. For each species in each group take M=40 independent spectator channels, all in a gauge-invariant quasifree state with Fourier projector on [−π/w,0] in wave number, w>0. Replicate the experiment independently across bundles. These bands are stationary under free translations. They are finite-depth fillings on a linear branch, not ground states of an unbounded linear Hamiltonian. The signal leads still use excess particles on empty paths.

The reference interaction multiplies by exp(−iΣ γ_i K_i N_i), where N_i counts all 40 channels in one comoving interval I of width w and |γ_i−π/2|≤.01 is unknown but matched between roles. The joint receiver counts each outgoing interval with independent .998 thinning and uses only the total per species, saturating at 64. Charge 160 channel windows per bundle, 16 million over the run, plus DC2555 costs. No access to the earlier state or purifying leads. Signal-only estimators have the same input and unrestricted collective access to the signal and standards. No dark counts, timing cost or common inter-bundle sea memory are modeled.

## FC2558B · PROVED · Count law and static implementation
For a bounded region J the compression of the band projector is the square of a restricted Fourier map in the sense A* A. The map has Hilbert–Schmidt norm squared |J|/(2w) by the Fourier kernel. Hence the compression is trace class, with eigenvalues p_j in [0,1]. On its eigenmodes occupation products have expectations given by diagonal minors, so finite collections are independent Bernoulli and the total count is finite almost surely by summability. Equivalently the local density matrix is the diagonal mixture over these finite occupation subsets, since the same determinant rule kills unequal normal monomials. For J=I the mean is 1/2 and variance Σp_j(1−p_j)≥1/4 since Σp_j²≤1/4. The reference interaction and the window projection commute, so the same count law applies to readout.

A smooth static potential in angular units for a marked coordinate x and spectator y is
    V_i(x,y)=v γ_i f(x) h(y−ux/v).
Here f is smooth nonnegative of integral one supported in [−L,L]. Take h smooth in [0,1], equal to the interval indicator except within distance b of the two edges. Center I at zero. The support implies bounded separation ≤(1−u/v)L+w/2+b. For incoming comoving coordinates ξ,ζ, if |ξ|≤R and vT>L+R the integral over [−T,T] along characteristics is γ_i h(ζ−uξ/v). This agrees with the reference except within b+uR/v of an edge. The entire interaction uses spectator coordinates in a bounded comoving interval enlarged by the finite propagation distance. On its local Fock representation use the finite-particle characteristic propagators of SC2557B sector by sector, then their unitary direct sum. This avoids a global finite-number assumption on the sea. All multiplication phases commute. No scalar self-energy subtraction is needed at finite depth.

Let D bound the sum of incident signal and standard orbital position second moments as in SC2557B. In one bundle the bad-set probability is at most
    P=D/R²+320(b+uR/v)/w
by Markov and the expected count in the edge strips of 160 channels. The actual and reference unitaries coincide outside this set. Hence their purified outputs differ in norm by ≤2√P even with a reference. Over n=100000 independent copies the trace distance is ≤2√(nP). Use D/R²≤10^(−6)/(8n) and w≥2560 n·10^6 (b+uR/v). This gives ≤.001 for every test or estimate. These sufficient scales can be extremely large. No useful chip length is inferred.

## FC2558C · PROVED · Signal-only contraction
For harmonic t the count characteristic modulus per channel is
    ∏ |1−p_j+p_j exp(it)| ≤ exp(−(1−cos t) Σp_j(1−p_j))
by squaring and using 1−x≤exp(−x). For harmonics of orders 0,1,2 the exponent magnitudes are at least E₀=0, E₁=.99/4, E₂=(1−.01²)/2 by B and cosine bounds. Let B₀ sum exp(−40(E_|a|+E_|b|)) over the ten nonconstant lines of SM2556B. The same coefficient trace norm and packing argument as SC2557C gives worst-case success at radius .09 at most 1/289+nB₀/2+.001. This bound is for the entire received signal, not just its counting statistics.

## FC2558D · NUMERICAL · Joint reconstruction
For each occupied eigenmode the mean residual phase factor after nominal count correction is l as in SC2557D with the empty and occupied weights there replaced by zero and one respectively, namely
    l=.998 exp(−i(γ_i−π/2))+.002 exp(−iγ_i).
The full factor per mode is 1−p_j+p_j l. Its modulus is ≥1−p_j c, c=.998·.01²/2+.002·1.01. The product for both species is ≥1−40c=.917204 by the total mean, including conjugation of the second line for contrast. Its argument cancels across matched roles. Before saturation the DC2555 bound therefore applies with this multiplier. For any species total N, E[3^N]≤exp(40) by multiplying Bernoulli factors. The saturation risk over four totals per bundle is ≤4n exp(40−64·1.09) since log 3>1.09. Charge even equality as failure. The [certificate](experiments/control.txt) gives joint failure ≤.033408 versus signal-only worst success ≤.005377, including finite-region cost and the previous control budget. Input access, not a Bell witness, is being compared.

## FC2558E · NO-GO · Deep sea limit
At fixed w let the lower band edge tend to minus infinity. The mean count in I diverges and its variance is at most its mean. Chebyshev forces the probability of any fixed finite count range to vanish, also under fixed positive independent thinning. Thus the raw count protocol cannot pass unchanged to the full half-line. A renormalized charge instrument needs a separate argument. The finite-depth ideal window model also admits a classical count simulation on the reported observables. This calculation gives no nonclassicality certificate.

## FC2558F · NUMERICAL · Replay
[Script](checks/control.py) checks rational concentration and exponential bounds. [Output](experiments/control.txt) rounds risks upward. Geometry is a sufficient analytic condition. Physical validation and priority are open.
