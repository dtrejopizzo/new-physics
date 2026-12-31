# Combining derivative orders at one site

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [AP1827M](WEDGE.md) by combining the first and second substitutions before taking the norm. The allocation below was selected by screening rational ranks through denominator 24. Its verification uses exact fractions. Priority OPEN.

## AP1827O · PROVED · A three-variable certificate
Use the same disk center, efficiency and passive half budget as AP1827M. On an active site take input branches ab and ce. Suppose the missed projection R compresses there to

    x |u⟩⟨u| + y |v⟩⟨v|,    u=(a+c)/√2, v=(b+e)/√2,

with 0<x,y≤1. This permits unequal cross singular values. Independent local basis phases are allowed. Put r=1/x−1, s=1/y−1 and

    P = 5 + (86/25)r,    Q = 5 + (86/25)s,
    H = 25 + (142/5)(r+s) + 4(71/25)² rs,
    L = 1/P + 1/Q + 1/H.

For either unit direction, this site contributes at most 1/(1+L) to an additive upper bound for information in units η². Sum over active sites with possibly different parameters. Wholly omitted copies cost zero. This is a bound on the combined record, not an assumption of independent decoding.

### Substitution
Use the oriented nested derivative row of WEDGE with input ce, originally differentiating on a,b. In wedge notation replace a∧b by

    a∧b − w₁ Ra∧b − w₂ a∧Rb + q Ra∧Rb.

Each correction vanishes on even retained estimators since one derivative is missed and the graded derivatives anticommute. Use identical real coefficients on the reverse row with a,b exchanged for c,e and the opposite phase. Add the two real rows, each once, to represent the full tangent. Define X=w₁x/2, Y=w₂y/2, Z=qxy/4, A=X−Z and B=Y−Z. All A,B,Z are independently selectable.

Write Ra=(x/2)(a+c+f) and Rb=(y/2)(b+e+g). Here f,g are exterior to the site with squared norms 2r,2s and zero mutual inner product by idempotence and the diagonal pairing of the compression. Also Rc=Ra and Re=Rb since the corresponding differences have zero projection norm. The forward coefficients in the indicated wedge order are

| Wedge | Coefficient |
|---|---|
| a∧b | 1−A−B−Z |
| c∧b, f∧b | −A |
| a∧e, a∧g | −B |
| c∧e, c∧g, f∧e, f∧g | Z |

### Cost
Use units 2h=η² after summing both orientations. For the local rows [AP1827M](WEDGE.md) gives at most

    (1−A−B−Z)² + 5(A²+B²) + 25Z².

For one external index the terms multiplying −A or −B leave a single in the wrong branch of the donor. Project only these entries on Hermitian columns. They cost 43/25 per squared orbital coefficient by [PW1825A](../phase-1825-pooling-window/FINAL-MEMO.md), since the local remaining derivative has no right action on the input pair. No reverse can overlap any other row: restoring that pair from the wrong single is impossible by a simple spectator creation. A row with two external indices has a different charge pattern. Within each donor the two opposite input pairs distinguish the entries.

Keep the Z terms raw. Their single-external cost per squared coefficient is 5·71/25 by WEDGE since the remaining local index is in the input. Their two-external cost is at most (71/25)² per squared minor and ||f∧g||²=4rs. As in WEDGE, raw rows on distinct sites are orthogonal by their unique negative charge site or local centering. This avoids taking a Hermitian discount twice when ordinary hops can reverse. The resulting total bound is

    (1−A−B−Z)² + P A² + Q B² + H Z².

Completing squares gives the minimum 1/(1+L) at (A,B,Z)=(1/P,1/Q,1/H)/(1+L). Setting Z=0 recovers [AP1827I](PAIR-TRACES.md) since D=2/P+2/Q. The improvement is strict for finite r,s.

## AP1827P · PROVED · A ten-copy exclusion
Use seven active copies and three wholly omitted copies. On the seven u modes miss the first six columns of the unitary discrete Fourier matrix of order seven, and on the v modes miss its first two columns. Orthogonality follows from the geometric series and every squared entry is 1/7. The missed rank is 6+2+12=20. Each active site has x=6/7,y=2/7, hence no fully missed local mode. Substitution yields

    1/P+1/Q = 3595/14212 < 13/50,
    L = 13271085/50708416 > 13/50.

The earlier paired upper bound on J was 49742/89035, above 5/9. The scalar test cannot do better and W(20/7)>1. The combined certificate gives

    J ≤ (7/10)/(1+L) = 177479456/319897505 < 5/9.

This does not determine the achieved information. The example tests the certificate, not a conjectured experimental gain.

## AP1827Q · NO-GO · The optimized envelope is still insufficient
For x=1−y² as y decreases to zero, the required L for an active site to pay at most (4−x−y)5/18 is (5(x+y)−2)/(20−5(x+y)). Both expressions extend differentiably to zero by multiplying inverse denominators containing s by y. Both have value 1/5. Their right derivatives are respectively

    certificate: 25/86 + 5/142 < 2/5,
    required: 2/5.

The strict derivative gap gives failure throughout some punctured interval by the definition of derivative. For y=1/m and integer m≥2 use 2m² active copies, Fourier ranks 2(m²−1) and 2m, and choose the total copy count N=(4−x−y)m². This is integral, leaves nonnegative wholly omitted copies, and retains 2N modes. Both active eigenvalues are strictly fractional. Thus failure persists for realizable budgets. Only this quadratic majorant fails. Next test additional constraints coupling the donor with the recipient's nearly missed orbital instead of charging the recipient its unrestricted cost.
