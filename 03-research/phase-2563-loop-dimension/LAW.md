# Memory cost of current-loop data
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2562](../phase-2562-signed-loop/LAW.md), [current model](../phase-2560-current-loop/LAW.md). Reopen 2562-5 by varying both areas. This tests mediator memory, not statistics of an unknown incident packet.

## LD2563A · CONDITIONAL · Access
Use a known occupied control J=1 and balanced spectator on separate calibration runs. Let m≥2 and z=exp(−2πi/m). Choose a,b independently uniformly from 0 through m−1 after preparation. With fixed inverse-capable drives implement C=U^a V^b U^(−a) V^(−b). Read the equatorial Pauli with coefficients (cos θ,sin θ), θ=−2πab/m, scoring ±1. By the path coherence calculation of SL2562B its expectation is Re(z^(−ab) Tr ρC). No swap, direct path phases, intermediate reset or setting-dependent generator. The ideal central current loop gives score one by scaling one full π drive by 2/m and repeating each leg. This assumes the exact Weyl model, without carrying over finite ring tolerances.

## LD2563B · PROVED · Original minimum
In dimension three put U=diag(1,−i,i), V the forward cyclic shift and prepare basis vector zero. The loop at powers s,t=±1 returns zero's ray with phase (U_00/U_{−t,−t})^s=(−i)^(st) (indices cyclic). Doubling s yields −1. Thus even the outgoing controlled path coherence agrees with both ideal settings. SL2562B excludes two levels by the ideal swapped mean 1/2. Minimum three for these data with free preparation.

## LD2563C · PROVED · Arbitrary dimension
For pure input ψ write A_b(a)=V^(−b) U^(−a)ψ and B_b(a)=U^(−a)V^(−b)ψ in the space of vector sequences with uniform inner product in a. Both have norm one. The score averaged over a is Re〈z^(ab) A_b,B_b〉 (linear second slot). Let P project in the scalar sequence space onto the span of a↦λ^(−a) for distinct eigenvalues λ of U. Its rank k≤min(d,m) for dimension d. B_b belongs to the range of P tensor identity by spectral decomposition. The score is therefore bounded above by the norm of the projection of z^(ab) A_b. The constant unitary V^(−b) commutes with this projection and drops out of its norm. Averaging the squared norms over b removes every off-diagonal entry of P by root orthogonality, leaving
     
    (1/m) sum_a P_aa ||U^(−a)ψ||² = k/m.

Cauchy–Schwarz gives mean ≤√(k/m). Convexity covers mixed inputs and private-setting-independent random blocks, including conditional choices given the past with common dimension cap. Thus a positive mean h forces d≥m h². At d=m the clock U_jj=z^j and forward cyclic shift V satisfy UV=zVU, giving score one on every state. Exact minimum m, with no optimality claim for intermediate noisy scores.

## LD2563D · NUMERICAL · Statistical example
For m=4 and dimension at most three, allow .01 additive upward score bias including loss effects. Threshold .92 exceeds √(.75)+.01 by more than .043. For a current response ≥.96 after errors the opposite gap is ≥.04. For 10000 fresh trials, bounded conditional scores in [−1,1] give either one-sided error ≤exp(−10000·.04²/2)=exp(−8)<.00034 by conditional Hoeffding. Count losses as zero. These are separate prospective trials, with no duration or survival certificate.

## LD2563E · NO-GO · Attribution
Even the entire finite grid can be simulated by the m-clock above. More generally any finite integer power list at this same root is simulated exactly. Thus the grid cannot certify a continuum, Wick violation or a unique physical carrier. A setting-dependent direct phase would even allow dimension one outside A.

## LD2563F · NUMERICAL · Replay
[Control](checks/control.py) tests modular phase exponents, Fourier cancellation indices and rational margins. Analytic proof above covers arbitrary m.
