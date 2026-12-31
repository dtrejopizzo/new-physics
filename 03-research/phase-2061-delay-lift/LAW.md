# When a third delay lowers the price of two complex amplitudes
## Record check
[Design](DESIGN.md), [screen](bibliography/), [tail criterion](../phase-2060-weak-port/LAW.md), [moment hull](../phase-2026-span-frontier/LAW.md), [response](../phase-2024-passive-delay/LAW.md), [interpolation](../phase-2039-parallel-relaxation/LAW.md). The equality classification, symmetric design and cutoffs were developed after design. No priority claim.

## DL2061A · PROVED · Normalization
Fix two retained clocks h_i and two distinct original delays d₁,d₂. Let R have their two input-weighted complex rows, so each row multiplies the endpoint response functions before taking the modulus. Assume g=|(R*R)₁₂|>0. The fixed-column cost c=tr(R*R)+2g of WP2060D is positive. Divide R by √c for this section and B–D and recompute g. The normalized cost is one. Write D=diag(R*R)+gI, with diag retaining the diagonal as a matrix. There is a vector u=(1,ζ)ᵀ with |ζ|=1 such that (D−R*R)u=0. Then p=Ru has norm one. The normalized output Gram RD⁻¹R* has simple eigenvalue one at p and its other eigenvalue is strictly smaller, since D−R*R is positive of rank one and D is invertible.

For each i suppose the two columns k(|d_j−h_i|) of PD2024A are independent. Write l_i(d) for the real row of coordinates of k(|d−h_i|) in that pair, and f_i(d)=l_i(d)u. Both original columns are interpolation nodes. We minimize total splitter mass over arbitrary delays reproducing the two own-clock complex coefficient pairs exactly as in WP2060C. The result scales back by c. This cost preserves the whole packet family.

## DL2061B · PROVED · Exact obstruction
The normalized minimum is one if and only if the f_i with p_i nonzero agree everywhere on [0,1] and their common absolute value is at most one. Otherwise one extra delay suffices for strict improvement.
For sufficiency let f be the common function. Exact coefficient matching implies that applying each active recombiner row to the splitter column multiplied pointwise by f returns p_i. Thus by row contraction the total mass is at least Σ|p_i|²=1. This works on continuous arms and ignores zero components of p.

For necessity choose d and a complex unit vector v. Add a weighted column εv at d and subtract εA from R, with row A_i=v_i l_i(d). This preserves each amplitude. Give the original columns masses (1−δε)D and the added column mass γε with δ>γ>0. The output Gram after dividing columns by square roots of masses is
    (R−εA)D⁻¹(R−εA)*/(1−δε) + ε vv*/γ.
Its derivative at zero in direction p is
    δ−2 Re[p* diag(f_i(d))v]+|p*v|²/γ,
since D⁻¹R*p=u. If negative, the Gram is below identity for all sufficiently small positive ε. Indeed in the basis starting at p the slack in the first diagonal is positive linear to first order, the other stays bounded away from zero and the squared off-diagonal is O(ε²) by the displayed rational formula. Complete the contraction with background inputs. Total cost is 1−(δ−γ)ε.
If the active functions differ somewhere, the functional p*diag(f_i) is not proportional to p*. Choose v perpendicular to p with positive real functional value and take δ smaller than twice that value, γ=δ/2. Otherwise if |f|>1 somewhere choose v a phase multiple of p giving functional value |f|, γ=1 and 1<δ<2|f|−1. This proves necessity.

## DL2061C · PROVED · Distinct clocks
If both p_i are nonzero and h₁≠h₂, strict improvement always holds under A. Each f_i extends to an entire function even about its own clock by the compact frequency integral for k. On the real line it tends to zero at infinity by step-function approximation of the integrable density in L¹. Equality on the delay interval would give identical entire functions by the identity theorem. Composing the two reflections then gives a nonzero real period, impossible for a function tending to zero with f_i(d₁)=1. This is a strict existence theorem, with no uniform lower bound as the clocks approach one another.

For an explicit bound at a chosen d take the perpendicular choice in B. Write k=|p₁ p₂| |f₁(d)−f₂(d)|>0 for its positive functional value, λ for the smaller eigenvalue of RD⁻¹R*, and M=‖AD⁻¹ᐟ²‖. Then k≤M by Cauchy. Set δ=k, γ=k/2 and take
    ε=min(1/(2k), k/(2M²), (1−λ)/(2(k+3M+2/k)), k(1−λ)/(72M²)).
Multiply the Gram slack by 1−kε. In the p direction its diagonal is at least εk−ε²M²≥εk/2. The off-diagonal modulus is at most 2εM+ε²M²≤3εM since the added column is perpendicular. The other diagonal is at least 1−λ−ε(k+3M+2/k)≥(1−λ)/2. The determinant is positive by the last cutoff. The normalized saving is at least kε/2. In particular it has a positive uniform lower bound on compact parameter sets satisfying A and C with both p entries nonzero: choose d maximizing the function difference, bound M above by the maximum coordinate norm times ‖D⁻¹ᐟ²‖, and use continuity of the maxima on the fixed compact delay interval. No derivative with respect to clock setting is required.

## DL2061D · NO-GO · Common-clock and singular limits
For endpoint delays 0,1, common clock zero and ζ=−1, f=α−β with nonnegative interpolation coordinates of squared norm at most one by PD2024B. Hence |f|≤1 and even the unrestricted amplitude cost is one. Section E gives examples with this ζ. Keeping those same columns and moving the second clock toward zero shows why a uniform saving for all distinct clocks fails. Indeed the functions converge uniformly by continuity of the inverse coordinate matrices near clock zero. If their sup difference is τ, applying the first function to both rows recovers p with error at most τ times the square root of the mass by contraction of the second row. Thus mass is at least (1+τ)⁻². At a clock exactly halfway between the two delays the columns coincide. The coordinate test A is then undefined and WP2060C still applies. Zero overlap g is also outside this simple-eigenvalue argument.

## DL2061E · PROVED · An equatorial family with no original saving
Return to physical mass one. Take delays 0,1 and retained clocks 0,1 respectively. In input coordinates put u₊=(1,1)ᵀ/√2 and u₋=(1,−1)ᵀ/√2. Use the same numerical vectors p=u₊ and q=u₋ in the output space. For 0<m≤.08 take
    R=(p u₋* + i√(1−2m) q u₊*)/√2,
and a third weighted row √m u₊* with any allowed clock. The three-row Gram is I/2, so the splitter is balanced. Each row has equal entry moduli, the retained masses are (1−m)/2 and the third mass is m. The two retained off-diagonal products are conjugate with real part −m/4 and nonzero imaginary parts. Together with m/2 they form a noncollinear cancellation. The two-column completion for R alone costs one and ζ=−1. Removing the third detector without changing the delays releases no mass.

## DL2061F · PROVED · Constructive saving
Use the midpoint delay and v=q in B. With α,β at distance 1/2 put K=α−β, J=α+β. The reversed coordinates at clock one give
    A=(K p u₋* + J q u₊*)/√2.
By PA2039B, K≥267/640 using β≤1/4+3/80 and J≥1−(3/16)/24. Also K≤1 and J≤1.017. Choose ε=.55m, original masses (1−.44m)/2 each, and middle mass .21m. The Gram is diagonal in p,q with entries
    (1−εK)²/(1−.44m),
    (1−2m+ε²J²)/(1−.44m)+ε²/(.21m).
Both are below one by H, using 1−.44m≤1 in the last numerator after multiplication. Thus the required mass is at most 1−.23m. Normalizing implements both retained excesses amplified by 1/(1−.23m) with the same two retained clocks, aperture and delay cap. Only two counted ports are needed. The model admits extra passive arms and places no separate fabrication charge on them.

## DL2061G · NO-GO · When this pays for deletion
On IS2049C let t,w denote the excess and derivative of the third row. Its real positive combination gives .298≤t/m≤.486 by the real Gram estimates of WP2060E. That section with axial coordinate zero gives |w|/m≤.021. At either endpoint clock t/m=V+C and w/m=G in TC2059 notation, hence .381≤t/m≤.387 and |w|/m≤.0008. Apply WP2060B with a=.23m, ρ=.67 and L=.001278. For bounds t/m in [l,h], |w|/m≤s it suffices that
    m(s²/L+h²) < .23 bj ρ [1+ml/(b(ρ+ml/j))].
After division by m the right side decreases. H certifies the entire range up to .015 for arbitrary omitted clock and .08 for either endpoint omitted clock. Thus at each path phase a pair strictly beats the triple in these ranges, even though the original saving vanished. The comparator is the better of the lifted pair and TC2059B's endpoint pair. This is an information envelope, without an oracle phase estimator. WP2060G transfers the corresponding restricted direct risk converse. Neither the general triangle ordering nor the full bandwidth frontier follows.

## DL2061H · NUMERICAL · Certificate
[Code](checks/control.py), [output](experiments/control.txt). Exact fractions check the Gram margins and comparison inequalities using the inherited TC2059 enclosures. The two reported ratios are sufficient-test costs divided by available savings, not measured Fisher ratios. Next price the near-coincident clock limit against the conditional Fisher loss. Independent review open.
