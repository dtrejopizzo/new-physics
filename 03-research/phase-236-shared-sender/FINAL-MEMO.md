# CLOSED · Cross allocation of scalar terms

## Record check

[235-1](../phase-235-block-phases/FINAL-MEMO.md) reopens by constraining a shared sender across the common flip and each rotation. Keep its trial, notation, phase freedom and score normalization. Use [IBR1](../phase-234-second-rotation/FINAL-MEMO.md) only after removing scalar phases from a remainder. [Search](bibliography/). Priority OPEN.

## SSA1 · PROVED · Angular exclusion with a shared sender

Write a=|n × q|² and choose 0≤t≤min(k,m). Set P=p−t, h=k−t and r=P²−h²≥0 since p−k=(1/2−k)². Strict advantage requires

    h⁴ a > (Pm+r)r.

**Proof.** Denote an off-diagonal operator by its ordered pair of blocks. Write U=xI+i√(1−x²)N and V=yI+i√(1−y²)R. Split the pass operator exactly into

    t(AU,I) + t(I,DV) + (m−t)(I,I)
    + (A(PxI+i h√(1−x²)N), D(PyI+i h√(1−y²)R)).

For the same sender, each of the first two unscaled pairs contributes at most one by BPH1, since both entries are unitaries diagonal in a common reference basis within that pair. This prices each rotation jointly with the opposite scalar term. The third unscaled pair also costs one. We still relax the sender between pairs by subadditivity. The last pair admits phase removal as in BPH2. Order x≥y by symmetry and put d=1−x, e=1−y. By IBR1 the normalized score is at most

    p+mx+m+t+√λmax,
    λmax = largest eigenvalue of [[L,H],[H,G]],
    L=P²−rd(2−d), G=P²−re(2−e),
    H=h²√(ad(2−d)e(2−e)).

The required squared target is J=(P+md)². For d=0 the bound is exactly one. Otherwise

    J−L=(Pm+r)d(2−d)+(Pm+m²)d²,
    J−G≥re(2−e).

As both entries are nonnegative, gain requires H²>(J−L)(J−G). Cancellation proves the claim, including the exclusion for commuting axes. Conversely if the strict condition holds, setting d=e² and sending e down to zero makes the normalized product (J−L)(J−G)/(d(2−d)e(2−e)) tend to (Pm+r)r. Thus the condition is exact for this relaxation only.

## SSA2 · PROVED · Best split and uniform boundary

P>0 throughout. Divide by P⁴ and put z=h/P. Gain requires

    z⁴ a > (m/P+1−z²)(1−z²).

Increasing t decreases z weakly and increases m/P weakly. Thus the strongest exclusion uses t=min(k,m). For k≤m the left side vanishes. For m<k<1/2 use P=2k² and z=(k²+k−1/4)/(2k²), strictly increasing with derivative (1/2−k)/(2k³), while m/P strictly decreases. At k=1/2 we have z=1 and m=0. Consequently for perpendicular axes the unique crossing lies in (0.392023,0.392024) by the [rational check](checks/shared.py). Smaller a can only strengthen exclusion. The former BPH2 bound stopped below 0.348522. An initial check rejected an expansion of r missing −m². The corrected independent identity is r=m(2k−2P−m) at t=m.

## OPEN

The free-phase switch lies between this exclusion root and the IBR2 construction. Determine whether the two commuting pieces can be near saturation on the same outer columns as the remainder. No unrestricted decoder or hardware conclusion follows.
