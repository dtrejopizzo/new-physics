# Free allocation within the exchange and tetrahedral menu
## Record check
[Design](DESIGN.md), [screen](bibliography/), [FT2169](../phase-2169-free-tensors/LAW.md), [SG2168](../phase-2168-separable-gap/LAW.md), [ES2167](../phase-2167-exchange-standard/LAW.md). Exploratory source tuning. No independent priority claim.

## MC2170A · CONDITIONAL · Quantifiers
Use N=40000 signal electrons in n=20000 independent pairs, the full radius R=.15 marginal ball and the FT2169A detector menu. On the comparison side take any one fixed real tensor T for which the equal-marginal family is physical and separable everywhere on that ball. T can be known. Allow arbitrary classical estimation and any allocation between the two specified instruments including using all pairs for tetrahedral readout. Allocation may depend on past data. Keep the fair conjugate coin, fixed axes, independent losses q=.99×.98 and erasure of incomplete pairs. Reveal the comparator occupations and fix p=.5, δ=0 for its easier lower-bound experiment. This does not grant rotations, additional instruments or a tensor encoding s.

On the constructive side use the ES2167 source with known interval .695≤κ≤.699, unknown p in [.47,.53] and |δ|≤.2. The interval differs from both earlier examples. Positivity follows from 2R=.30<1−.699 by ES2167B. Common ideal hardware and the positive-band embedding remain assumptions. Source preparation costs are outside the comparison.

## MC2170B · PROVED · Keep the matrix
Take the FT2169C radial prior of radius r=.12. Let d₁≤...≤d₄ denote matched denominators on the four antipodal lines. FT2169B gives prefix bounds .3,13/15,5/3,8/3 and each d≤2 by separability. For both matched patterns change variables from v to D₁v. The cube is permuted and the score numerator becomes 2D₁v, so the same matrix applies in both cases. Choose representatives with positive z and write their unnormalized sign vectors as u=(±1,±1,1). The denominator attached to u is 1+uᵀTu/3. Summing the two antipodes of vertex probability 3(d+g·s)/32 gives the prior-integrated information upper matrix

    (1/4) Σ_u j(d_u,1) u uᵀ,     j(d,f)=[1+y/9+y²/18]/d,   y=4r²f/d².

Indeed the numerator outer product is 4uuᵀ/3 and FT2169C bounds the reciprocal. For mixed occupations only the z score survives and its information is at most b, the FT2169C average of j(d,1/3) over .173, 2/3−.173, 1, 1. We need no common saturation of the two occupation bounds.

## MC2170C · PROVED · Matrix integration by parts
Let I=q²/2, P=14/(nr²). Including the prior once, the joint score covariance divided by n is bounded above in positive order by

    M=(1/4) Σ_u [P+I j(d_u,1)] u uᵀ + I b e_z e_zᵀ.

The prior term uses the tight frame identity Σ uuᵀ=4I₃. At each parameter, exchange has zero source score for fixed T, so even adaptive choices are bounded by all tetrahedral readout before prior integration. Scores from distinct steps are orthogonal by conditional centering. These statements also allow independent classical randomization. For error vector E and joint prior-data score S, integration by parts gives E_prior[E Sᵀ]=I₃ as in SG2168D. Expanding the positive second moment of E−M⁻¹S/n yields E_prior[E Eᵀ]≥M⁻¹/n. Thus the scaled worst risk is at least 2 tr M⁻¹. Project estimators first if necessary. Keeping the off-diagonal entries is essential for the certificate below.

## MC2170D · PROVED · Box test
For a coordinate box on the sorted d list replace each d by its lower endpoint, since j is decreasing. Round each coefficient P+I j upward at scale Q=10⁸ to integers x,y,z,w assigned in order to (++),(−−),(+−),(−+). Round I b upward to integer Z at the same scale. All replacements enlarge the matrix by positive terms and decrease the inverse trace by positive-order inversion (conjugate by the square root of the smaller matrix and invert eigenvalues). In the transverse sum and difference basis the rounded matrix times 4Q has diagonal

    A=2(x+y), B=2(z+w), F=x+y+z+w+4Z.

The transverse cross entry vanishes. The squared couplings to the last coordinate are C=2(x−y)² and D=2(z−w)². With L=FAB−CB−DA>0, block elimination gives the scaled risk floor

    8Q [(A+B)L + A²B² + CB² + DA²] / (ABL).

It depends only on the unordered partition into opposite horizontal pairs, so three assignments cover all permutations. No assumption on the actual eigenvectors of T enters.

## MC2170E · NUMERICAL · Exhaustive certificate
[Replay](checks/control.py), [output](experiments/control.txt). Coordinates are endpoints in units of 1/3000. Start from the continuous closed box [900,6000]⁴. Tighten upper endpoints by ordering from right to left, then lower endpoints by ordering and each required prefix minus earlier upper endpoints. Discard only contradictions. Accept only if all three integer cross-products certify a strict floor above 5.47. Otherwise split on the largest rounded coefficient variation, keeping the midpoint in both closed boxes. The width assertion would stop unresolved leaves. Exact rational and integer replay terminates after 631 visited boxes including internal and infeasible nodes. Thus the bound covers continuous tensors, not merely grid points.

## MC2170F · PROVED · Paid upper certificate
Use m=2500 exchange pairs and 17500 tetrahedral pairs. Use the clipped strength estimate of ES2167D. Its root mean square error multiplied by √m is at most 50(.699−.695)=.2 by the known interval alone. Replace c_κ by .2 there. Keep the FT2169E axial weight and denominator 1.0018. For clarity, with A from FT2169E and T₀,G,c_γ from ES2167D–F at the stated endpoints, the finite bound is

    2N(A+2T₀/G²)/[(N−2m)q²] + NR² c_γ²/(mG²) + NR²(.0018)².

The last term prices normalization bias. Calibration uses the same stream. At most 80000 electrons including spectators and 187500 unitary primitives are charged. The narrow strength envelope is prior information and is not verified by this risk calculation.

## MC2170G · NUMERICAL · Decision
The same replay rounds roots upward at 10⁻¹⁵ and gives an upper bound below 5.378351. Against the free-allocation floor above 5.47 this gives more than 1.6754 percent reduction of worst scaled risk. In particular the constructive allocation suffices without optimizing it. The earlier [.65,.68] source does not inherit this conclusion. The separation concerns two classes of input preparation under one measurement menu. It is neither a device-independent witness nor a universal advantage against classical records.

## MC2170H · OPEN · Next
Test whether strength information can be learned or relaxed while retaining a gap. Source-dependent correlation tensors, unequal marginals, using incomplete pairs, additional measurement axes, physical validation and independent priority remain open.
