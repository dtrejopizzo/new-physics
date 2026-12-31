# CLOSED · A finite decision separation at 4.13 apertures

## Record check

[352-1](../phase-352-multiple-waveforms/FINAL-MEMO.md) reopens with quantitative signaling geometry. [Search](bibliography/). Priority OPEN. Keep the same physical and audit assumptions. Duration was selected after scanning deterministic enclosures. No measured records. The switch construction replaces the infinitesimal perturbation argument by a finite code.

## TRW1 · PROVED · Exact decoding for the fixed partition

Keep the three setting groups of MWF1. Let p,q,s be the normalized observation densities for the positive, negative and tie groups respectively, with one waveform per group. The maximum reward density in the same integer units is

    22(p+q)+44s+58 max(p,q)+28 max(p,q,s) + 22 max(0,min(p,q)−s).

Indeed for p≥s≥q use table i, and for s≥p≥q use k. Exchange signs for the other two orders. To verify optimality sort the densities and expand into nonnegative differences between successive levels. The [check](checks/triangle.py) inherited from MWF1 bounds each endpoint coefficient by 108, the tie coefficient by 72, each endpoint plus tie by 152 and total by 174. For the two endpoints jointly the maximum is 152. For p≥q≥s the available row (108,44,22) attains all relevant partial sums, with (44,108,22) for the reverse endpoint order. The initial four-table conjecture omitted the last positive-part term by assuming a two-endpoint maximum of 130. Exhaustive verification falsified that assumption. The four-table expression remains attainable. These partial sums are attained by the listed tables in each ordering. This argument compares all 256 tables, including nonsaturating choices.

For Gaussian shifts with means at triangle vertices v₁,v₂,v₃, remove the common translation and project onto the two-dimensional difference span. The complement has common law. Write d₁₂ for the endpoint distance, V(d)=2Φ(d/2)−1, and M for the integral of the maximum of the three densities. Integration gives

    16000 reward = 174 + 58 V(d₁₂) + 22 [V(d₁₃)+V(d₂₃)] + 6 (M−1).

Here max(0,min(p,q)−s)=max(p,s)+max(q,s)−max(p,q,s)−s.

## TRW2 · PROVED · A planar integral with an explicit remainder

For a nondegenerate triangle of area Δ and circumradius R, put its circumcenter at zero. For each edge of length d let h be the signed distance from the edge line to the center, positive on the side containing the opposite vertex. Then, summing over edges,

    M−1 = Σ d ∫₀¹ φ(td/2) Φ(th) dt,
    |M−1 − Σ V(d)/2 − Δ/(2π)| ≤ (Σ d) R³/(12π).

Here φ is the standard normal density. To prove the integral, scale all vertices by t. The regions maximizing the densities are the fixed cones maximizing the dot product with each vertex for t>0. Differentiate the integral on each cone, justified by an integrable polynomial times a shifted Gaussian tail uniformly on the compact scale interval. The derivative of a density is minus its spatial gradient dotted with the vertex. Integration by parts on truncated cones has vanishing outer boundary flux in the limit. The two adjacent fluxes on each shared ray sum to the edge length times the common density there, since the normal is parallel to the vertex difference. The ray points away from the opposing vertex. The normal distance from either scaled endpoint is td/2 and its signed projection along the ray is th. Integrating the tangent coordinate from zero to infinity therefore gives Φ(th). At zero scale M=1 by continuity.

The constant half of Φ contributes V(d)/2 before summation. The linear term with φ(td/2) replaced by φ(0) contributes d h/(4π), summing to Δ/(2π) by signed areas. The errors obey |Φ(x)−1/2−xφ(0)|≤φ(0)|x|³/6 and |φ(x)−φ(0)|≤φ(0)x²/2 by 1−exp(−u)≤u. Using d/2≤R and |h|≤R gives the displayed bound after integrating t³. No assumption of an acute triangle is needed.

## TRW3 · CONDITIONAL · A physically constrained counterexample to the line certificate

Take D=4.13, fastest allowed cascade, zero initial command, and the two extreme clipped ramps ±min(.09,.16t). For the tie group follow the positive ramp to its plateau, start descending at t=1.5 with slope −.16, then hold −.09 from t=2.625 onward. The command is continuous and satisfies both bounds. All three waveforms use the same history and duration. Denote the positive and tie responses by g and f after removal of the common inherited term. The three lengths are 2||g||, ||g−f|| and ||g+f||.

The [receipt](experiments/triangle.txt) bounds reward at this duration:

| Quantity | Bound |
|---|---:|
| All collinear encoders, optimal reward | < .011571502 |
| Explicit triangle with optimal decoding | (.011633097, .011633166) |
| All waveform encoders, DRL1 upper | < .011854071 |

Thus the gain over the best line exceeds .000061 in expected reward. The unrestricted one-step optimum exceeds the .01161 normalization already at 4.00 (the same switch gives reward above .011617100 there), improving the previous obstruction at 4.506. The unrestricted sufficient duration remains 2.67. This is a counterexample to the conditional mean inequality for the fixed factor. It is not a violation of the final test size or a hardware result. For longer observations a decoder can ignore later data. The global optimizer is unknown.

**Certificate.** The program extends the DRL3 normal and exponential enclosures. It represents each drive by slope changes at 0, .5625, 1.5 and 2.625 and sums shifted CWN3 ramp responses. Integrating the squared affine-plus-two-exponential expression on each segment gives the three squared lengths. The exponential errors are below 10⁻¹⁷ each. For the two combined drives the affine coefficients have modulus below 4, slopes below 1, and each exponential coefficient has modulus below 1 since the absolute slope jumps sum to at most .96 and max(a²,b²)/|a−b|<.38 for a=.04,b=1/3. Thus coefficient errors are below 10⁻¹⁷. In the integral formula each of four cross terms and four paired exponential terms per segment has at most three perturbed factors with product error below 10⁻¹⁵ including scalar multipliers (length below five and decay constants below one). Four segments give error below 10⁻¹¹, also covering the scaled endpoint integral. Directed square roots and the polynomial area identity 16Δ²=2Σ_{i<j}d_i²d_j²−Σ d_i⁴ yield a positive lower area and R<.2 using R=d₁d₂d₃/(4Δ). The last two output rows each give duration, switch, triangle lower and upper, line upper and universal upper in billionths.

## OPEN

Can one optimize the partition itself or derive a universal upper using more than independent decision tails?
