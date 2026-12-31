# CLOSED · Charge as a terminal correction
## Record check
[Screen](bibliography/). Reopen [1696 E](../phase-1696-parity-feedback/FINAL-MEMO.md) with destructive final charge available. The multi-use error bound was added during analysis. Priority OPEN.

## TP1697A · PROVED · Equality of instruments
Use [1695 A,C](../phase-1695-capacitive-score/FINAL-MEMO.md), with one electron on partner E and one on memory m. Write N for S charge, P=(−1)^N and D=exp(−iπ N n_E1). Suppress charge-only phases. The controlled module C_T(a)=exp(−ia Z_m X_T) preserves N. Since D X_E D=P X_E and the resulting generators commute, the ideal score unitary factors as
    U = D C_E(−2θ/5) D C_E(−3θ/5) C_S(4θ/5).
Implement W=DU, deleting the leftmost D. For a joint projection F onto N,Y_S,Y_E with labels n,s,y, D F D has labels n,s,(−1)^n y. Report that sign correction on raw output. For every corrected label the raw projection is D F D. Partial trace over S,E of (D F D) W ρ W* equals that of F U ρ U* by cyclicity on discarded factors. This holds with arbitrary spectators, hence for off-diagonal memory blocks, coarse grainings and successive adaptive uses by induction. No feedback before the end of this arrival is needed. Keeping the departing quantum state would invalidate the partial-trace argument.

Moreover the final exp(−iπY_T/4) of each target's last module commutes with its Y analysis projection. For S it also passes through D by charge conservation. Delete both rotations, keeping the X rotations for Y analysis. The same deletion applies to each active target of the early meter.

## TP1697B · CONDITIONAL · Matched parity errors
Assume both remaining parity contacts have identical area π+δ and either E rail is equally addressable. Choose a common fair independent rail per arrival and discard the coin. At fixed N=n the ideal rail swap adds only (−1)^n. After removing a scalar the error immediately at D is exp(±i nδ Z_E/2). Averaging cancels cross terms and inserts Z_E conjugation with probability sin²(nδ/2), identity otherwise. No small-angle approximation enters. Thus the half trace distance of the complete classical and memory output from ideal is at most the charge-weighted probability by convexity and contractivity. For the central Bell weights this is
    3 sin²(δ/2)/4 + sin²(δ)/8 ≤ 5δ²/16.
For k fresh central loads the bound is capped at one and multiplied by k before capping, by telescoping with ideal prefixes. This bounds bounded-loss changes, not Fisher derivatives. Unequal offsets can leave a phase depending on S occupation inside n=1. Random rail selection alone does not justify this bound then.

## TP1697C · NUMERICAL · Synthetic serial comparison
Under 1695 D–E, reserve 10 ps overhead and three 30 ps contacts (bath plus two parity phases) in both designs. Each remaining rotation costs √200 ps. Late uses six rotations and two contacts of duration √(40j) ps per j=4,3,2. Early odd uses six rotations including meter preparation and analysis with j=4,1. Early even uses four with j=5. [Integer bounds](experiments/local.txt) give late 249.948474–249.948486 ps versus worst early 222.800140–222.800150 ps plus latency. Late wins above 27.148346 ps extra latency and loses below 27.148324 ps. These are sufficient schedules, not speed limits. Random addressing overhead is excluded.

Next require a continuum loading and calibration budget before inferring a physical advantage. All gates OPEN.
