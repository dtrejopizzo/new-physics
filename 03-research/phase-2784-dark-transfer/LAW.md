> **Correction 2027-01-01** · [Physical derivative audit](../phase-2791-priced-response/LAW.md). RETRACTED original control certificates in 2784D, 2784E, 2784F. Historical text below. Use the revised assumptions in PC2791B–C.

# Overlapping capture with an isolated output pair
## Record check
[Screen](bibliography/), [serial comparison](../phase-2783-guard-clock/LAW.md), [warp](../phase-2782-pole-tails/LAW.md), [passivity](../phase-2781-transfer-budget/LAW.md). Reopen 2783-7. Speed and tolerances selected during analysis.

## DT2784A · CONDITIONAL · Access
Use GC2783A with the same 100000 trials, comparator, pilots, gain box and read errors. Tighten the common pole tolerance to 10⁻⁶ around .02. Permit exact time-dependent complex hopping between two bright and two blank memory slots. Only the bright slots couple to the line. All times in T units, Hamiltonians in ℏ/T. No direct field access by memory, no reuse.

## DT2784B · PROVED · Schedule
Write g=.0005, L=1+g, r=L−t, k=100, a=π/(2k). Define α as the integral from 0 to r of a speed rising linearly from 0 to k on [0,g], constant to a, falling linearly to zero at a+g and zero thereafter. Its total is π/2. Put s=sin α, c=cos α. Use PT2782B's warped column C extended by zero. Set β=C/s on [0,1], zero elsewhere. With dots in forward time use

    D=(β,0)ᵀ (block stacking),  K=α̇ I−sc ββ*/2,
    iH=[[0,−K],[K,0]].

Thus H is Hermitian and vanishes after L even if the bright actuator rings.

## DT2784C · PROVED · Rows
Let W'=WCC*/2, W(L)=I, Y=[sI,cI]. Then V=WY has terminal value [0,I] and VD=WC. Indeed Y iH=K[cI,−sI] and
(CC*Y−C D*)/2=−sc ββ*[cI,−sI]/2.
Hence V'=V(DD*/2+iH), the terminal row equation of passive propagation. The resulting memory capture kernel is exactly the warped two-slot kernel. This equality concerns the field response with empty registers, not exchange of arbitrary stored inputs.

## DT2784D · PROVED · Controls
On the plateau within the pulse, s≥2k(r−g/2)/π>.015, |C|≤62(r−g), hence |β|<.975 and |β'|≤160/s. Integrating 1/s² there gives at most (π/(2k))²·2/g<1. Earlier c≤.025 and s≥.99, so |β'|≤72 using |β|≤3.51 initially. In fact |β|≤3.47 there: on the short ramp |C|≤62a<1 and before it s=1 and |C|≤√12. Thus ||β'||₂≤235 and peak derivative ≤11000. Since only the last a units change and there |β|≤1 (on the ramp use 62a/.99), ||β||₂²≤1.80017²+a<1.83².

By differentiation |H|≤106 and |H'|≤k/g+k·3.47²/2+3.47·62<201000 using scββ*=cot α CC* where C is active. PT2782C gives |C''|≤270000 a.e. Twice differentiating sβ=C bounds |β''| by (270000+2k·11000+(k²+k/g)3.47)/.015. Hence β+.02β' is continuous, zero at pulse endpoints, peak ≤224 and Lipschitz constant ≤4400000. The derivative matches across joins since α is C¹. This is a costly finite command.

## DT2784E · PROVED · Robustness
The unit-gain actual column differs from β by (.02−τ) times the normalized causal exponential convolved with β', hence L² error ≤.000235 by contraction. Its norm is below 1.831. Compare first to the exact warped memory map at fixed H, then to the original two-slot map using C−B. TB2781B with two projected rows gives pilot error ≤2.13(.000235+.00005·1.831+.00017)<.0011 and differential error ≤2.13·.00002·1.831<.0001. For any bright unit impulse after 1 the resulting memory norm is ≤106g by integrating its equation with contractive full propagation. Thus exterior row norm ≤106g·1.00007·.000235<.000026. PT2782E–F and GC2783C give risk below .002026 versus floor .002035 for their comparator class.

## DT2784F · NUMERICAL · Price
[Rational checks](checks/control.py) and [output](experiments/control.txt) certify the envelopes. At 100 ps the hopping norm divided by 2πℏ is below 169 GHz versus 10 THz serial triangular peak. This is a coupling scale, not the required electronics bandwidth. The pole tolerance is now 0.1 fs. The sufficient command slew cap rises from 6000 to 4400000. No optimality or hardware feasibility follows.

## DT2784G · OPEN · Joint cost
Can overlap retain the risk gap under the original command slew and pole box? A cheaper hopping peak alone does not settle this. Test a shaped end rotation with a directly bounded command and allow a quantified residual rather than exact row matching.
