# Separating thermal readout loss from coherent storage loss
## Record check
[Design](DESIGN.md), [sources](bibliography/), [1960 A–D](../phase-1960-factor-memory/LAW.md), [1828 curvature](../phase-1828-entropy-curvature/CURVATURE.md). Reopen the trace argument by comparing effective POVMs instead of commuting a density through products.

## TS1961A · PROVED · Common modular weight
Use the infinite spin factor of 1960 with normalized trace τ, m=2r+1 binary scores A_i and auxiliary Z. Every A_i anticommutes with Z. Fix 0≤b<1 and 0<c<√(1−b²). The baseline s and sign states have densities relative to τ

    S=I+bZ,    S±=S±u c A_i,    0<u≤1.

Here b=tanh(βE) for auxiliary Hamiltonian −E Z at inverse temperature β, with the infinite registers tracial. Positivity follows by squaring the traceless part. The centered direction h_i=c τ(A_i ·) is dominated by s and has symmetric logarithmic derivative c A_i since {S,A_i}=2A_i. The generated score factor is unchanged. For b>0 the modular automorphism S^(it) A_i S^(−it) rotates the two off-diagonal blocks with opposite angular frequencies log((1+b)/(1−b)). Thus none of these scores is in the centralizer. This is a bounded Gibbs perturbation in a finite factor, not a type III thermal chain.

Write j as in [1953](../phase-1953-finite-entropy/LAW.md) and R=√(b²+u²c²). The equal-sign input information in nats is

    J_b(u)=j(R)−j(b).

Indeed S± have eigenvalues 1±R with equal trace weights and the cross entropy averages to that of S. The input curvature K_b=lim 2J_b(u)/u² equals c² atanh(b)/b, continuously c² at zero. For b>0 the full information strictly exceeds j(uc) since j(√x) has strictly positive quadratic and higher coefficients and b²,u²c² are positive.

## TS1961B · PROVED · Optimal classical readout at every amplitude
Fix a question and any effective POVM, including one obtained via storage. Under its trace output law μ denote by x,z the densities of the signed output functionals τ(A_i ·), τ(Z ·). Then x²+z²≤1 by testing rational linear combinations and using anticommutation. Both have zero mean. Under baseline ν=(1+bz)μ the velocity score is c x/(1+bz). Set

    w=(z+b)/(1+bz),    γ=uc/√(1−b²),    t=uc x/(1+bz).

Then E_ν w=b and t²≤γ²(1−w²). For g(w)=j(γ√(1−w²)) and λ=1−2γ²/3≥1/3 one has g''≤−γ²λ. In detail, with v=γ√(1−w²) the negative second derivative divided by γ² is

    [atanh(v)/v − w²/(1−v²)]/(1−w²) ≥ γ²/3 + (1−γ²)/(1−v²) ≥ λ.

Use atanh(v)/v≥1+v²/3 by the positive series and 1−v²−w²=(1−w²)(1−γ²). Extend to endpoints by continuity. Therefore the output information H=E_ν j(t) satisfies

    j(uc)−H ≥ λγ² Var_ν(w)/2 + E_ν[γ²(1−w²)−t²]/2
              ≥ λ(uc)² [1−E_μ x²/(1+bz)]/2.

Here E_μ x²/(1+bz) denotes the integral of the whole quotient. The second term uses the slope of j(√x) at least 1/2. The optimum H*=j(uc) is attained by measuring A_i. Equality requires w=b and saturation of the disk, hence z=0 and |x|=1 almost surely, also sufficient. No input-independent measurement is assumed to work for different questions without storage.

## TS1961C · PROVED · Pointwise memory price
Use the 1960 resources including arbitrary standard Borel classical storage, finite coherent dimension d and no external side information. For the same effective decoder define trace Fisher deficit δ_i=1−E_μ x². The thermal fractional Fisher deficit obeys

    1−∫ x²/(1+bz) dμ
      = ∫ (1−x²−b²z²)/(1+bz) dμ ≥ (1−b)δ_i.

The identity uses the zero mean of z. Use z²≤1−x² for the bound. With H_d(u) the average sign information of any one strategy, 1960C applied to its trace posteriors yields

    j(uc)−H_d(u) ≥ λ(uc)²(1−b) d^(−2/r)/(4m·512²).

This applies even when the strategy was selected for that amplitude. In the other direction keep n=floor(log₂(d/2)/r) prefixes as in 1960D for d≥2. The two-outcome midpoint measurement has z=0 because it is off-diagonal on the auxiliary qubit apart from the identity part of its effects. Thus the sign laws are unchanged from trace and the score magnitude is at least c(1−2^(−2n)/6). For this single strategy at all amplitudes

    j(uc)−H_d(u) ≤ uc atanh(uc) 2^(−2n)/6.

Dividing by j(uc), which lies between (uc)²/2 and (uc)² log 2, gives matching powers uniformly in u including the normalized Fisher limit. The same exponent holds for the robust worst-amplitude fraction relative to the classical oracle with unrestricted input retention.

## TS1961D · PROVED · Two different limiting deficits
For each u the total loss to the input information is exactly

    J_b(u)−H_d(u) = [j(R)−j(b)−j(uc)] + [j(uc)−H_d(u)].

The first bracket remains strictly positive for b>0 even when d grows without bound. The second is of order d^(−2/r) for optimal readout at fixed positive u. At zero amplitude after multiplying by 2/u² the first tends to c²(atanh(b)/b−1), the difference between entropy curvature and the preparation variance of c A_i. The second tends for each fixed strategy to its classical Fisher deficit in absolute units by the bounded posterior series. Thus the thermal experiment links both terms to the same decision protocol. It does not equate either loss with a universal uncertainty constant.

For b→0 with c fixed the first term tends to zero by continuity. Taking b→1 at fixed c would violate domination. Along c=κ√(1−b²), 0<κ<1, both J_b and H* vanish by continuity, while the local accessible fraction b/atanh(b) tends to zero. The lower storage constant is not uniform in that limit.

## TS1961F · NO-GO · Rejected curvature constant
The initial scalar control failed on the proposed lower estimate 1−w²/(1−v²)≥1−w². The stronger claim −g″/γ²≥1 itself fails as well. Indeed at w²=1/2, v²=1/4, γ²=1/2 the series atanh(v)/v≤1+v²/(3(1−v²))=10/9 gives a ratio at most 2(10/9−2/3)=8/9. B uses the corrected margin. This change followed the failed check.

## TS1961E · NUMERICAL · Controls
[Checks](checks/control.py) use rational disk points and polynomial lower bounds on the curvature terms. These are diagnostics, not a numerical maximization.
