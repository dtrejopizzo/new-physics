# Energy and distinguishability of pilot radiation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PL](../phase-2362-pilot-leakage/LAW.md). Research, context and routes checked for pilot isolation, vacuum overlap and coherent leakage. Unlike PL, constrain the field feeding its accessible algebra. Numerical brackets chosen after design.

## FI2363A · CONDITIONAL · Boundary
At every pre-coin history let the only flag-dependent input to the decision circuit be normal radiation states S,P on bosonic Fock space over positive angular frequencies with arbitrary channel multiplicity. Permit arbitrary common processing with independent memory (pull effects back through the unital positive adjoint). Assume PL independence, no feedback into science and trusted masks once set. Bounds concern the entire available emission, including tails. H=dΓ(ℏω) and N=dΓ(1) are positive self-adjoint multiplication operators on each sector by the respective sums, on the maximal direct-sum square-integrability domains. Use quadratic-form expectations. Energy is above vacuum, not a difference between conditional mean energies.

## FI2363B · PROVED · Testing budget
Write a=.038·.96, b=.04·.962, d=.00001. For pure inputs with squared overlap 1−z, aS−bP has trace a−b and determinant −abz on their two-dimensional span (extend by zero for collinear inputs). Its positive eigenvalue or zero is the maximum over effects by diagonalization. Thus full access meets PL exactly when
    z ≤ Z = d(d+b−a)/(ab).
This remains sufficient for restricted access and for any purifications with that overlap by lifting effects. For coherent amplitudes f,g, summing the normalized exponential vector inner product gives squared overlap exp(−‖f−g‖²). Thus the exact full-access squared displacement cap is −log(1−Z), between Z and Z/(1−Z) by integration.

## FI2363C · PROVED · Sharp uniform photon cap
If both mean photon numbers are at most n≤1/2, each nonvacuum weight is at most n by sector decomposition. Purify both states on a common ancillary space, rotating their vacuum ancillary vectors into the same direction. Their overlap modulus is at least 1−n−n by the reverse triangle inequality. Hence z≤4n(1−n). Equality for the worst testing defect is attained with full access by the two pure vectors √(1−n)|vac⟩ ± √n |1_f⟩ for any normalized wave packet f. Their overlap is 1−2n. This uses phase-sensitive access, with no photon superselection restriction. The largest sufficient uniform n is (1−√(1−Z))/2, between 3.57 and 3.59 parts per million. Equal mean power alone cannot distinguish this pair from identical emissions.

## FI2363D · PROVED · Energy frontier
For spectral support above ω₀>0 the form inequality H≥ℏω₀ N gives the sharp uniform energy cap ℏω₀ times C's threshold when the continuum extends down to ω₀. Indeed for any larger budget choose n slightly above threshold and a normalized packet in a sufficiently narrow interval just above ω₀ in C. Sharpness refers to all effects before PL's separate availability restriction.

## FI2363E · PROVED · Effective duration
Even without a gap suppose each finite-mean radiation state has at least fraction c>0 of its expected photon count in a time interval of length T. Define the profile by decomposing the positive trace-class one-body density into normalized packets weighted by occupations and summing their time intensities (unitary Fourier transform after zero extension). Equivalently integrate the time projection compressed to positive frequencies against that density. For each packet and cutoff W, the low-frequency part has time-window norm ≤√(TW/(2π)) by Cauchy–Schwarz. The high part has full norm at most √(energy/(ℏW)). Apply the triangle inequality also across occupation-weighted packets to get
    √(c ⟨N⟩) ≤ √(TW ⟨N⟩/(2π)) + √(⟨H⟩/(ℏW)).
Taking W=πc/(2T) gives ⟨N⟩≤8T⟨H⟩/(πℏ c²). Consequently T⟨H⟩/ℏ ≤ 3.57·10⁻⁶ π c²/8 suffices on both flags. This is a sufficient condition only. It does not assume compact time support or follow from a finite detector gate.

## FI2363F · NO-GO · Soft radiation
With neither duration nor gap, take pilot vacuum and science one photon uniform in frequency on (ε,2ε). The nonvacuum effect gives defect a and zero faulty pilots if used to disable science. Energy is 3ℏε/2, arbitrarily small. Thus even PL availability cannot rescue energy-only certification with unrestricted packet access. A detector forced to decide before the packet is available may lack this effect. No finite-latency impossibility follows.

## FI2363G · NUMERICAL · Scope
[Checks](checks/control.py) certify threshold brackets. PL's forced risk follows only with its remaining hypotheses, including availability. No measured radiation envelope, independent priority verdict or device claim.
