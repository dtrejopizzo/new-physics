# The price of choosing the third mode too early
## Record check
[Design](DESIGN.md), [screen](bibliography/), [fixed frontier](../phase-2918-single-pair-frontier/LAW.md), [finite experiment](../phase-2919-finite-pair-risk/LAW.md). Reopen 2919-7. The final calibration variant was selected after discovering the fixed bound was too strong for sequential receivers.

## AT2920A · CONDITIONAL · Contract
Use the emitted SF2918 pair after uniform transmission η. Inside its four-dimensional one-particle span count one orbital destructively. Conditional on the bit, retain any two-plane of the remaining three and allow an arbitrary POVM on that plane. This includes three successive destructive counts in orthogonal orbitals chosen from that span with feedforward, as proved below. No taps, extra vacuum modes in the first count, active operations, recovery of loss flags or collective measurements across trials. Parameter is the two-dimensional transverse disk.

## AT2920B · PROVED · First count and branch reduction
Write the first orbital as √t a₁+√(1−t)b₁ and its complement h as in SF2918C. Set z=1−2t and v²=1−z². After transmission, the two-particle part has weight η², the singleton part is η(1−η) I₄/2, and the rest vacuum. First click and a remaining electron give an informative qubit on a₂,b₂ of weight η²/2 with transverse radius v. Reading both these modes separates that sector from a lone first click. Thus the click contribution is at most η²v²/2 and is attainable. If first empty, the informative part has weight w=η²/2 and is a qubit on h wedge span(a₂,b₂) with Bloch vector (v x,v y,z) up to transverse signs. The singleton background in the remaining three modes is b I₃ with b=η(1−η)/2. The other component is vacuum.

For three sequential counts, after two empty outcomes the two-electron sector must fill both remaining orbitals if present. The singleton sector is isotropic there. The last count therefore has identical probabilities for any choice on this branch. Use the orbital that would have been selected after the second click. After the first click the bound already grants all remaining modes. This proves the announced coverage.

## AT2920C · PROVED · No-click optimum bound
In the first-empty branch projection to a retained plane gives one possible double event. Its induced qubit effect is rank at most one, of norm at most one. For the other informative outcomes, one electron is retained and one discarded. Refine the output measurement by particle number and then by rank one, since the blocks are incoherent. Each refined singleton effect with trace α pulls back to a rank-at-most-one qubit effect of trace s≤α: wedging with the one discarded orbital is an isometry before restriction to the code. Its singleton background mass is bα≥bs. The induced qubit effects sum to identity, since a pair cannot fit in one discarded mode.

For each nonzero effect write it as s(I+n·σ)/2, |n|=1, u=n_z. Set k=w/(w+2b)=η/(2−η). Divide trace contributions by w. With mass noise bs each contribution is at most

    (s/2) v² k (1−u²)/(1+kzu) ≤ (s/2) v² k (1−kzu).

Summing this baseline, including fictitious noise for the double, gives v² k. Removing that noise on the double adds

    (s/2)(1−k) v²(1−u²)/[(1+zu)(1+kzu)] ≤ (1−k)/2.

Indeed both denominator factors are at least 1−|zu| and (1−|zu|)²≥(1−z²)(1−u²). Endpoints of zero slope follow directly. This argument overestimates the real singleton contributions, as needed.

## AT2920D · PROVED · Sharp law
At t=1/2 use the transverse analyzer on a₂,b₂ following a first click. Following an empty first mode retain h and just the positive transverse eigenmode. The informative qubit contributes one noiseless double and one h-only outcome with added singleton mass b. At the center each has signal weight w/2 and opposite slopes of magnitude w/2. Together with the click branch the optimum trace is

    η²(3+η/(2−η))/4.

This exceeds the fixed triple by η²(1−η)/(2(2−η)) for 0<η<1. The four-mode excess over the adaptive triple is exactly the same amount. Changing the transverse analyzer gives the other quadrature. Neither a lossless gap nor a gain from feedback at η=1 is claimed.

## AT2920E · CONDITIONAL · A finite test with tighter phase control
At η=.5 the earlier fixed triple trace 1/6 becomes 5/24. Repeating FR2919E's prior argument gives lower risk above .000185309, too low to compare with its earlier upper .000221109. The unrestricted unknown-angle comparison against this adaptive receiver remains undecided.

Change the phase contract explicitly to a common unknown polarity times an angle within .01 radians of zero. This tolerance is an assumption. Keep all other physical ranges of FR2919. Charge 1000 +X calibration attempts to estimate polarity by sign of the sum of the products of count differences, returning zero for unsuccessful attempts. The correct signed expectation is at least a k₀(1−.01²/2), with a=.225 and k₀ the visibility lower bound of FR2919D. Use Hoeffding with range two. Allocate 49500 targets per axis with the retained-count means. Conditional on nonempty counts and correct polarity the squared systematic error is ≤R²[(1−k₀)²+.01²] by the chord identity. Use the same conditional variance and TV corrections as FR2919. This modification restores a strict finite bound under the stated tighter control.

## AT2920F · NUMERICAL · Reproduction
[Rational replay](checks/control.py) gives [upper risk](experiments/control.txt) below .000181281 versus the oracle lower above .000185309. It tests branch sums and the angular inequalities on a grid. The proofs are analytic. This does not transfer the unrestricted angle result to adaptive triples.

## AT2920G · OPEN · Limits
A weak first tap using an additional vacuum mode would change the branch structure. More importantly the unknown phase and quantitative source realizability remain open. Next seek a reference-free or phase-calibrated finite risk decision without assuming .01 radian alignment.
