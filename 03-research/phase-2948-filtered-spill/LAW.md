# Finite monitoring of a continuum spill channel
## Record check
[Design](DESIGN.md), [screen](bibliography/), [diversion](../phase-2947-diverted-spill/LAW.md). Reopen 2947-7 with a source-independent filter tail. Constants selected analytically before data.

## FS2948A · CONDITIONAL · Port
Use DS2947A with a trusted common passive filter before routing on every attempt. On the one-particle input space its isometry sends x to (Tx,(I−T* T)^(1/2)x) for a contraction T. Lift by exterior powers and discard the second output permanently. This is vacuum loss on auxiliary excitation modes only. No filled drain or inaccessible output may feed the reader. Assume normal Fock inputs conditional on history, arbitrary correlations with the signal for validation, and retain DS2947D label-only product conditions for estimation. On diversion require F≥η times the event of any occupation in a finite monitored projection P, tensored with identity on the rest. Put Q=I−P.

## FS2948B · PROVED · Uniform blind probability
For L=QT Hilbert–Schmidt let μ_j be the eigenvalues of L*L including multiplicities. The supremum over all input states of any blind occupation is

    δ* = 1−∏_j(1−μ_j) ≤ τ = Tr L*L.

Indeed no blind particle projects each output factor onto the complement of the blind port, including the discarded drain. Pulling back on each n-particle sector gives the nth exterior power of I−L*L. Its eigenvalues are products over distinct occupied indices in an eigenbasis completed by the kernel. The infimum over sectors is the infinite product, approached by filling successive eigenmodes. Off-diagonal coherences do not change this diagonal expectation. The union bound proves the inequality. Partial tracing allows arbitrary spectators. Even without compactness, if the trace is infinite choose finite input spans with compression traces diverging. Filling a span gives the determinant of the compressed complement by the wedge inner product, at most exp(−compression trace), hence supremum one.

## FS2948C · PROVED · Causal example
Normalize the aperture to [0,1] by unitary time rescaling. Take (Tx)(t)=∫₀ᵗ x(s)ds, a causal contraction by squared Hilbert–Schmidt norm 1/2. Monitor normalized constant pulses on M equal disjoint cells. For fixed s the kernel step has projection residual only in its cell, squared norm u(1−u)/M for fractional cell position u. Integrating over s gives τ=1/(6M). This describes the transmission kernel. A timely physical dilation and calibrated pulse sorter remain assumptions.

## FS2948D · PROVED · Validation
The commuting events of monitored and blind presence cover nonvacuum. Thus at every history E[C|past]≥rη(p−τ) for total filtered nonvacuum weight p. Apply DS2947B with monitored weight lower bounded by (p−τ) positive part. Since p≤τ+max(p−τ,0), replacing b by b+(1−r)kτ absorbs all uncovered gain. DS2947C applies with this increased denominator under the same honest click bound. No independence of the two sectors is used.

## FS2948E · PROVED · Estimation
For n targets and prior expected total alarms A, sum of expected p is ≤nτ+A/(rη). Cauchy–Schwarz then bounds the sum of expected square roots by n√τ+√(nA/(rη)). Hence in DS2947D increase D by ns(1−r)(4B+2B²)√τ, leaving K and transfer costs unchanged. This yields a priced bound under the inherited signal law, without assuming independent occupations within the auxiliary port.

## FS2948F · NUMERICAL · Sufficient design
[Rational replay](checks/control.py), [output](experiments/control.txt). Take M=256 and bound √τ by .026. Under DS2947 parameters and costs, size <.010009, miss <.006360, immediate priced risk >.000717 and stored <.000665. There are 72500 attempts and one aggregate binary monitor result per diversion. No price for constructing the 256-mode selector is included.

## FS2948G · NO-GO · Per-mode limits
For any 0<α<1 transmit amplitude α on infinitely many blind modes only. Fill n modes in one of two disjoint banks according to sign. A forwarded reader identifies the bank whenever any particle survives, probability 1−(1−α²)^n by B. With silent monitored vacuum and abstention otherwise the mean score approaches .03, exceeding the example compensated b (<.026). Thus arbitrarily small operator norm alone cannot replace tail control. A thermal auxiliary port or bypass also needs a separate certificate.
