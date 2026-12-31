# Random routing under driven thermal balance
## Record check
[Design](DESIGN.md), [screen](bibliography/), [thermal contact](../phase-2072-thermal-contact/LAW.md), [pointer](../phase-2071-parity-preview/LAW.md), [adaptive budget](../phase-2070-adaptive-access/LAW.md). Reopen 2072-1,3,4,7 with unequal lifetimes and a branch-resolving bath. Exposure budgets and examples selected after analysis. No independent priority claim.

## BC2073A · CONDITIONAL · Robust access
Keep the continuous AR2068A packet law, unknown sign-specific input calibration and 100000 trials. Assume faithful random routing before storage, the generator B common across signs, and the controls and delay convention of TC2072. For each rail j let the total exchange rate λ_j(u) be independent of the pointer bit. Require
    ∫λ_j ≤ z=.0005,  ∫max_b β_jb ≤ Q=.0001,  ∫γ ≤ .0004
over the whole time t. Allow .04 radians area error and independent report flips up to .0005. The .024126 risk guarantee with 22000 full requests survives. This is a sufficient region, without any lower bound on the ratio of the two lifetimes. Routing and pointer must together cost below .01263 extra full-request units per trial to inherit PV2071F's sufficient total-price comparison.

## BC2073B · PROVED · Frozen balance and its limitation
Let b=± denote pointer Z (distinct from input background). At time u take gaps relative to chemical potential
    E_jb=E_j+b ℏΩ_j(u)/2,  β_jb=λ_j/(1+exp(E_jb/kT)),  α_jb=λ_j−β_jb
at positive temperature. Use the Hamiltonian with these conditional energies, a common bare gap E₁=E₂ for the contrast calculation and the dephasing of TC2072B. Use separate Lindblad jumps √α_jb P_b a_j and √β_jb P_b a_j† with pointer projections P_b. Keep the pointer through the delay before X measurement, Ω=0 there. The reservoir can distinguish branches even during this delay. All energy and rate functions are prescribed independently of signal and sign.
Each frozen edge satisfies β_jb/α_jb=exp(−E_jb/kT) for nonzero λ_j. The diagonal grand canonical weights proportional to exp(−Σ n_j E_jb/kT) therefore balance pairwise, and are stationary since the Hamiltonian and pinching preserve them. This asserts neither uniqueness nor tracking of the changing Gibbs state. A branch-independent nonzero rate pair cannot satisfy both ratios where Ω_j differs from zero at finite temperature. This is a chosen driven Markov model, not a microscopic derivation.

## BC2073C · PROVED · Random interchange
Choose an independent fair bit before loading. On heads interchange the two endpoint modes and reverse the reported imaginary-axis sign i. Leave total n and remote bit c unchanged. This is a real permutation on singles with an irrelevant fermionic sign on doubles. The unknown input coherence ρ₁₂ is conjugated on interchange. The dynamics maps ρ₁₂ to Kρ₁₂ on the reported-odd branch since jump gains vanish on this block and the Hamiltonian is diagonal. Averaging the signed measurement gives
    [Im(Kρ₁₂)−Im(K conjugate(ρ₁₂))]/2 = Re(K) Im(ρ₁₂).
The same identity holds conditional on each remote label. For number moments the initial diagonal occupations instead average to equal shares of their sum. Ignoring the routing bit without reversing the sign would cancel the desired term. The routing is at loading, without extra storage noise assumed. A lossy active switch requires a separate model.

## BC2073D · PROVED · Branch-sensitive attenuation
For initial single j and opposite rail k write
    R_jb=∫(α_jb+β_kb),  h_jb=exp(−R_jb/2).
Only histories with no exchange and no pinching retain off-diagonal information. Their non-Hermitian amplitude on branch b acquires h_jb and the phase exp(−ib(π+δ_j)/2) after removing the common bare phase. Put m_j=(h_j+ + h_j−)/2, d_j=(h_j+ − h_j−)/2 and x_j=δ_j/2. Projection on odd and even pointer outcomes gives respectively
    O_j=−d_j sin x_j−i m_j cos x_j,  V_j=−m_j sin x_j−i d_j cos x_j.
Thus K=exp(−∫γ) times (1−f)O₁ conjugate(O₂)+f V₁ conjugate(V₂), with the prefactor multiplying both terms and f the flip probability.
For r=z+Q we have R_jb≤r and |d_j|≤r/4. Moreover d_j≥0 for nonnegative controls and common λ across pointer branches at each rail only if the two contributions to R order suitably. We do not assume their signs. In fact R_j+−R_j−=(β_j−−β_j+) integrated minus the analogous term for k, so the d signs may oppose. Consequently Re(O₁ conjugate(O₂))≥(1−r)(1−.04²/8)²−(r·.04/8)² and Re(V₁ conjugate(V₂))≥−(.04/2)²−(r/4)². H uses a looser odd correction. This gives .998≤w=Re K≤1, the upper bound by contraction.

## BC2073E · PROVED · Charge offsets
Tracing the pointer selects an equal mixture of the two Z branches. Within each, the two occupation chains have final conditional means e_j n_j+q_jb, where
    e_j=exp(−∫λ_j), q_jb=∫₀ᵗ β_jb(u) exp(−∫ᵤᵗ λ_j) du.
This solves the scalar forward equation. Conditional on initial bits and Z, product evolution follows by separate generators. There is no need to factorize the unconditional output. With N,A,T,L₁ and background b now as in PV2071D, define e as the average of the two e_j and q the average of all four q_jb. Then
    E n=eN+2q, E cn=e(2bL₁+sb)+2qL₁,
    (1−z)² A ≤ E[n(n−1)]/2 ≤ A+QN+Q².
The inequalities follow by multiplying the conditional means using 0≤q_jb≤Q. Together with C and D these are precisely the bounds used in TC2072D. The common offset again cancels without knowledge of rates.

## BC2073F · PROVED · Certificate and example
TC2072E now applies verbatim to the moment envelope. For the tag, on each initial occupation the no-exchange pointer amplitudes may have unequal attenuation. To avoid assuming scalar attenuation, compare the no-jump pointer vector to the ideal one. Its norm difference is ≤z since each branch departure integral is ≤2z. On a double the odd amplitude is thus ≤.04+z and on vacuum ≤z. On singles use probability one. Any exchange has probability ≤2z. Hence the report rate is ≤T+(.04+z)²+.0005+2z<.202. This retains the overflow bound.
Take ℏ=kT=1 in chosen units, E_j=4, peak 4, slew 16, nominal π area, duration 1.04 and delay .25 as in TC2072F. All gaps are at least 2, so β_jb<λ_j/5 by exp(2)>4. Rates .00038 and .00011 with γ=.0003 satisfy A. The unequal lifetimes are illustrative and unmeasured.

## BC2073G · NO-GO · Asymmetric high-rate exclusion
Define p=exp(−∫γ) max_j [(exp(−R_j+)+exp(−R_j−))/2]. On initial singles the no-exchange and no-pinching subchannel has diagonal effect with entries bounded by p. A simulator choosing full input with probability p before receipt can realize that subchannel divided by p on singles. Complete the remaining probability on heads by measuring the endpoint, and use the endpoint on all tails. More explicitly for endpoint j with subchannel probability p_j the missing weights p−p_j and 1−p sum to 1−p_j. In both cases prepare the normalized complementary output on that endpoint, omitting zero weights. This reconstructs the channel since the complement kills every off-diagonal. Initial total can be measured for free, and other charges simulated exactly. This also handles a known random routing bit. Thus AA2070E excludes .0244 if p≤.24987 even with full output access after storage and finite quantum memory. With F's gaps and duration and λ₁=1.5, λ₂=2, both R_jb≥1.29·1.5·4/5. H confirms exclusion. This argument does not assume availability of the bath trajectory to the receiver.

## BC2073H · NUMERICAL · Replay
[Code](checks/control.py), [output](experiments/control.txt). TC2072H outward moment arithmetic with the corrected tag bound, branch attenuation, timing and thermal examples. No empirical data. The gap between sufficient and excluded regions is unresolved.
