# CLOSED · Reversal with unequal exchange pulses

## Record check

[660-1](../phase-660-coherent-memory-response/FINAL-MEMO.md) assumed equal magnitudes. [Search limits](bibliography/README.md). The private B flip, control ranges, gain criterion and allocation were chosen during analysis. [Checks](checks/reversal.py) and [receipt](experiments/reversal.txt) certify scalar bounds only.

## RCL1 · PROVED · False response and cancellation

Use independent fresh four-rail one-electron densities σ and arbitrary conditional memory as in CMR1. For each traceless Pauli C choose anticommuting A and B=iAC. After spectator averaging let x,y,z be memory expectations of A,B,C. For first Lüders sign a of strength λ on A the signed memory is Ω=λ(A+xI)/4 by cancellation of off-diagonal A blocks. Draw fair b after committing a. Exchange by exp(−ibθ_b F) with F the register swap, then read sign c on B with strength ν. Magnitudes depend only on b. Writing u=cos θ_b and v=sin θ_b, partial tracing gives u²Ω+v² tr(Ω)σ+ibuv[Ω,σ]. Since tr(BΩ)=0 and i[B,A]=2C,

    E[bac | past,C]/(λν)
      = (sin(2θ₊)+sin(2θ₋)) tr(Cσ)/8
        + x (sin²θ₊−sin²θ₋) tr(Bσ)/2.

Even a stochastic swap with probabilities v² leaves the second term. Take x=1 and σ=(I+B)/4 for a false response whenever probabilities differ. Before the first read also conjugate privately by B with probability half. This reverses A,C and preserves B, leaving (I+yB)/4 on average. Linearity now kills the nuisance for every history, retaining the coherent term and yielding zero for stochastic swaps. The randomization erases two logical components. Sign-aware classical simulators remain possible.

## RCL2 · CONDITIONAL · Explicit clock under independent rail controls

Assume switchable unit-norm generators on fixed charge sectors with dimensionless amplitude ≤1, slew ≤4, zero endpoints and ideal storage. Integrating the smaller of the peak and the two endpoint ramps yields minimum time D(a)=√a through area 1/4 and a+1/4 thereafter, attained by that envelope. Each combined random Pauli takes D(π/2) up to global phase, padding identity. Prepare both dual-rail one-electron pointers from zero to +X by Y pulses of area π/4 in parallel with this step.

Apply exp(iα A⊗Y) to the first pointer. For eigenvalue j=±1 its zero amplitude is cos(π/4−jα), the other sine of the same angle. On 0≤α≤π/4 these are positive or zero and give the Lüders instrument with λ=sin(2α). Repeat with B,β after exchange. These charge-preserving products require controlled interactions. Reverse each coupling independently at random and undo its sign on reporting to swap the outcome labels physically.

For each serialized read assume a separate empty Markov output rail with level survival amplitude h satisfying h'=−q²h/2, h(0)=1. Release the zero level over one unit with f(t)=√2 sin(πt), η=.96 and q=√η f/√(1−η∫₀ᵗ f²). Substitution gives emitted amplitude qh=√η f. Peak ≤√48 and absolute slew ≤π√48+343/2<194 follow by differentiation. These continuum coupler limits are separate from generator limits. Discard residual rails. Orthogonal residual states make failure a classical missed count. Independent electronics with true click reporting ≥.95 and false report ≤.005 give slope ≥.96·.945>.90. Physical random reversal cancels offsets and multiplies the ideal product mean by the two slopes. Assume fixed slopes and pulse errors across settings and standards.

Allow one further unit total for supplies, switching and handling. For nominal θ in the same quarter-pi range and nonnegative magnitudes within .05 radians, reserve D(θ+.05), scaling its envelope down for smaller areas. Total time is

    T=3+D(π/2)+D(α)+D(β)+D(θ+.05).

## RCL3 · PROVED · Rate optimum within RCL2

Maximize worst squared response slope per time. Below θ=.05 both actual angles can vanish. Above it the lower endpoint minimizes sine of twice the angle by reflection about π/4. Thus apart from constants maximize

    sin²(2α) sin²(2β) sin²(2θ−.1)/T.

The exchange log numerator derivative is at least 4 tan(.1)>.4 while D'/T≤1.582/4.8. Hence θ=π/4. Each pointer derivative 4 cot(2a) exceeds D'/T on the triangular branch by cos(2a)≥.875 and sin(2a)≤2a. At π/4 the objective decreases with a. Both optima therefore satisfy 4 cot(2a)=1/T and coincide at w. With T=4.05+3π/4+2w the root of 4T cos(2w)−sin(2w) is unique since its derivative 6 cos(2w)−8T sin(2w) is negative from .25 onward. Alternating Taylor bounds with 3.14159<π<3.14160 bracket w between .769 and .770. The optimum is nearly projective. This criterion does not optimize full Fisher information.

At .769 for both pointers the common slope exceeds .90² sin²(1.538) cos(.1)/4>.20. Spend 2000 trials on a known +C eigenstate, clip its score average to the interval from .20 to one, then divide each of fifteen 700-trial averages by that estimate. Conditional centered scores are martingale differences of variance ≤1, so unknown average errors are orthogonal to calibration errors. Bounding the squared denominator below before taking expectations, using Σ tr(Cσ)²≤3 by purity and Pauli orthogonality, then projecting the linear inverse onto density matrices gives

    E||σhat−σ||²_HS ≤ (15/700+3/2000)/(4·.20²)=321/2240.

The 12500 collisions require 25000 reads and at most 99302.5 dimensionless time units.

## OPEN

Test frame-dependent drift with interleaved standards. Empty output rails, controlled interactions and handling times require physical validation. No absolute detector speed, general many-body reconstruction or priority claim follows.
