# CLOSED · Complete visibility curve for one-way qubit storage

## Record check

Reopen [1166-2](../phase-1166-dephased-optimal-allocation/FINAL-MEMO.md) in exactly its model and notation. [1153](../phase-1153-calibrated-disk-aperture/FINAL-MEMO.md) concerns another receiver. [Checks](checks/) and [screen](bibliography/). The target is the central Fisher trace for the unsigned disk in vacuum attenuation, normalized by 4p²t². Bob waits without encoding, with independent flagged survival s and dephasing visibility v. Alice finishes first and sends classical information. No shared entangled resource.

## FD1167A · PROVED · Generalized eigenvalue penalty

For 1/10≤v≤1 put k=(1+2v)/12. For a nonzero row with d,e>0 normalize W and r from 1166A by dividing both by e, and write J here for the old J divided by e. Then Tr W=1, Wr=0 and ||r||²=4l₁l₂ for the two possibly nonzero eigenvalues. Write w=W₃₃, h=1−w. Since r is twice the cross product of the real and imaginary parts of the normalized tail, |r₃|≤h by the planar area bound. Put C=diag(v,v,1), E=w+h v², q=be/(ad+be) in (0,1).

The Rayleigh maximum J is the largest eigenvalue of

    K = √W C (I−q² C r rᵀ C)⁻¹ C √W.

Indeed whiten the positive denominator and exchange a matrix product with its transpose product. Direct multiplication of the rank-one inverse gives

    Tr K = E + q² (1−v²)² w r₃² / (1−q² ||Cr||²),

because √W C²r=(1−v²)r₃√W e₃. Since K≥v²W, its second eigenvalue is at least v² l₂ ≥ v² ||r||²/4. Therefore

    J−E ≤ r₃² [w q²(1−v²)²/(1−q²) − v²/4].                 (1)

## FD1167B · PROVED · Uniform tangent bound

We need J≤k²/q + [w(1−k)²+h(v−k)²]/(1−q). The right side minus E is exactly

    S = [w(q−k)²+h(vq−k)²]/[q(1−q)]
      ≥ wh(1−v)² q/(1−q)

by weighted variance. If h=0 then r₃=0 and (1) suffices. Otherwise use r₃²≤h². With A=(1+v)² q/(1+q), (1) gives

    J−E−S ≤ r₃² [(w/h)(1−v)² q/(1−q) (Ah−1) − v²/4].       (2)

This suffices when A≤1. For A>1 consider two regimes.

* If q≤3/4 then A≤12/7 and A>1 implies v>1/2. By AM–GM, (1−h)(Ah−1)/h ≤ (√A−1)². For v≤3/5, A≤192/175<(21/20)², so the positive term in brackets in (2) is at most 3/400 < v²/4. For v≥3/5, A≤12/7<(4/3)², so the term is at most (1−v)²/3 ≤4v²/27 < v²/4.
* If q>3/4 then A>1 implies v>2/5 since q/(1+q)<1/2. Here (1−k/q)²≥4/9 because k≤1/4, while (1−v²)² q/(1+q)≤(21/25)²/2<4/9. Multiply by wq/(1−q). The first summand of S alone covers the positive term in (1) since r₃²≤1.

This proves the bound for all complex rows. Multiplying by de/(ad+be) gives precisely the 1166B majorant, also valid for zero d or e by nonnegativity. Its sum is k²/b + [2(v−k)²+(1−k)²]/(3a).

## FD1167C · PROVED · Optimum, plateau and comparison

At a=3/4,b=1/4 the [1166C allocation](../phase-1166-dephased-optimal-allocation/FINAL-MEMO.md) attains that sum with three forward symbols. For v below 1/10 any measurement can be simulated at visibility 1/10 by adding dephasing of visibility 10v before Bob's readout, a mixture of identity and Pauli Z conjugation. Thus the upper bound at 1/10 still applies. Giving the full head amplitude budget to Z attains it, ignoring unused transverse tail outcomes. Restore survival to obtain

    F_max / (4p²t²) = s [ 2/5 + (20/27) max(v−1/10,0)² ].

The optimal trace can be divided equally between coordinates by the same four-phase cycling. This plateau concerns the optimum, not uniqueness of optimal measurements. Known visibility is assumed. The proof does not extend automatically to unknown drift, protected storage or joint quantum processing.

For s=1 the explicit [1161 fixed network](../phase-1161-crossed-passive-disk/FINAL-MEMO.md) at D=2 achieves 16/39. Equating gives v_cross=1/10+√(9/650) since 16/39−2/5=2/195. Below v_cross that fixed design strictly beats **every** delayed one-way receiver in the model. Above it the optimized one-way scheme beats that particular design only. With v=exp(−τ/T₂) the crossing is τ/T₂=−log v_cross. This sharpens the sufficient long-delay comparison in [1165](../phase-1165-slater-variance-latency/FINAL-MEMO.md), without assuming a device lifetime.

## Next decision · OPEN

Can visibility be learned from the same record without compromising the optimum, especially at the allocation threshold? Distinguish unknown signal amplitude from memory attenuation and account for calibration trials. Priority and device validation remain open.
