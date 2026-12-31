# Exact support across the phase interval
## Record check
[Design](DESIGN.md), [screen](bibliography/), [local formula](../phase-2047-shared-quadrature/LAW.md), [dual](../phase-2040-coupled-support/LAW.md), [geometry](../phase-2039-parallel-relaxation/LAW.md). The rectangles, clock partition and unequal-slope test were chosen during analysis. Priority open.

## GS2048A · PROVED · Statement
In PA2039A on the PR2035A nuisance path write t for the fixed-port excess and v for its phase derivative along the path. For 0≤θ≤.8 let H represent σv−pt in endpoint coordinates, with diagonal x,y and off-diagonal −z+ih. Put
    Δ=(x−y)/2, R=√(Δ²+h²), λ=(x+y)/2+R.
Over arbitrary passive parallel delays and both clocks in [0,1], the maximum sum of these two identical objectives equals λ for
* σ=−1 and .003≤p≤.019,
* σ=+1 and .003≤p≤.027.
For negative phases reverse σ by conjugation. These are pointwise optima for every phase, not an oracle-free adaptive policy. The cost of calibration remains in the path. Off captures cannot improve a positive support.

## GS2048B · PROVED · Sufficient matrix region
The formula applies whenever λ,R>0, x+y≤0 and (d,r)=(Δ/(2R),z/λ) belongs to one of
    [−.30,0] × [0,.45], [−.30,.23] × [0,.28], [−.30,.24] × [0,.18].
As in SQ2047B choose a unit top eigenvector u of H+zX, X the swap. Its first mass is 1/2+d by the two by two spectral projector. Its components are in quadrature. Equal splitting at endpoint delays with endpoint clocks and orthogonal rows u* and (Xu)* gives λ. For f=(I−rX)u the matrix ff*−H/λ kills u and has positive trace, hence is positive. Its factor has squared moduli
    A=.5+d+(.5−d)r², B=.5−d+(.5+d)r²
and real cross product −r.

## GS2048C · PROVED · A correlation for each clock gap
For distance a_j to clock j write w_j=(α_j,β_j) in the real PA2039B coordinates, g_j=f*w_j. It suffices that a real |c|<1 depending on clocks but common to every delay satisfies
    |g₁|²+|g₂|²−2c Re(conj(g₁)g₂) ≤ 1−c².
Indeed use f in each block of CS2040B with correlation c and then integrate over the physical delay probability. The left side uses the real matrix with diagonal A,B and off-diagonal −r in its quadratic and bilinear terms.

## GS2048D · PROVED · Interpolation with shared correlation
At fixed r and c the scalar inequality is affine in d. For each extreme r divide the d interval as in H, checking a common c at both ends of each piece for every gap bin. This proves the bound throughout that edge. Independently optimizing c at the two ends would leave a gap. To interpolate r hold x,y,h fixed and vary z=rλ. Each physical objective is affine in r with unchanged λ, so its two endpoint upper bounds suffice even when the dual correlations differ. This proves B given H.

## GS2048E · PROVED · Finite enclosure of all clocks
Divide distances and gaps into N=100 equal intervals. For a distance in bin i set q=a², with endpoints l=i²/N² and h=(i+1)²/N². Select e=l if l+h<1 and h otherwise. Then q(1−q)≤T=e²+(1−2e)q by the square (q−e)². PA2039B implies
    1−q−T/4 ≤ α ≤ 1−q,   q ≤ β ≤ q+T/5
since 1/24+1/5<1/4. These affine bounds give a convex hull of eight endpoint corners. The left side of C is convex in both rows together by positivity of the inverse correlation matrix. For ordered bins i≤j a gap is the sum or absolute difference of distances on a line. Thus the possible open gap bins are i+j,i+j+1,j−i−1,j−i clipped to range. All boundary settings follow by continuity of the response inequality on each closed gap bin, taking limits of clocks and delays with generic distances. One correlation covers the entire bin, including both types of delay.

## GS2048F · PROVED · Unequal slopes and a strict gain
Take slopes p+s,p−s with center p in A. Write a,c for the diagonal of the excess matrix, A₀=.5+d, B₀=.5−d and K=2|h|√(A₀B₀). Keep the attaining rows of B and vary the first splitter probability to (1+q)/2. The effective columns have component factors √((1+q)/2),√((1−q)/2) multiplying u, exchanged in the second port. Thus the excess difference is qD with D=A₀a−B₀c, since the off-diagonal contributions cancel. The common objective drops by K(1−√(1−q²)). Maximizing over |q|≤1 gives the attainable lower bound
    λ+√(K²+s²D²)−K
by aligning (√(1−q²),q) with (K,−sD), taking q=0 for the zero vector. H verifies D>.01 for σ=−1 throughout A. Hence every nonzero split in slopes strictly improves on the equal-split endpoint receiver for this changed objective. This does not compare different statistical tasks at a common loss.

## GS2048G · PROVED · Unequal upper bounds
For any common slope p₀ in A the unequal support is at most
    λ(p₀)+Σ_j max(0,p₀−p_j) 1.017² max(a,c).
Indeed each single excess is at most max(a,c) times 1.017² by GS2029C and the triangle inequality. Subtract the two slope differences times their nonnegative excesses to obtain the claim. When both slopes belong to A, taking the smaller slope alone already bounds the result by its λ. For unequal nonnegative overall weights the common part at the smaller weight uses this bound and the residual single-row term uses PA2039B. Exact unequal support and the integrated risk ordering remain open.

## GS2048H · NUMERICAL · Reproduction
[Code](checks/control.py), [output](experiments/control.txt). Grid coordinates have scale 20N⁴ and real matrix entries scale 10⁹. For each pair of corners substitute c=k/1000 into C to obtain C₀k²−2uk+v≤0 with C₀ positive. Intersect the allowed integer intervals using floor square root of u²−C₀v, starting at [−999,999]. A convex quadratic already valid at both current limits requires no cut. The common-c check bisects d when necessary. At r=.28 break at −.035,.097 and at r=.18 break at −.03. Other edges require no split. A coarser 60-bin attempt at (.23,.27) failed to find a correlation. This does not disprove the support.
Use the SQ2047 endpoint intervals on 800 phase slabs and slope increments .001. The printed extrema are diagnostic floors in thousandths including zero, while assertions check unrounded enclosure membership, trace, positivity and the strict D bound. No sampled optimizer enters the certificate.
