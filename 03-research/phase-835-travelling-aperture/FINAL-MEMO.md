# CLOSED · Paying for low peak with aperture length

## Record check

[834](../phase-834-calibrated-pulse-pair/FINAL-MEMO.md) CPP2 supplies the calibration rule and CPP3 the projected benchmark. Here the energy width Δ specifies preparation only. The allowed spatial region changes. [Search limits](bibliography/). Independent priority open.

## TRA1 · PROVED · Positive-energy dynamics and control budget

Use energy in units Δ, time in ℏ/Δ and length in ℏv/Δ. In L² of the real energy line use position transform with kernel exp(iEx)/sqrt(2π). The physical space is P=1_{E≥0}, with free generator multiplication by E on its maximal square-integrable domain (self-adjoint by real multiplication). Write position in a frame centered on the freely moving packet, absorbing the known launch delay in the spatial origin. The two normalized envelopes f₀,f₁ are sqrt(2) on adjacent intervals [127.5,128] and [128,128.5] respectively and zero elsewhere. Input is (f₀+exp(iθ)f₁)/sqrt(2) and a +Z pointer.

Use the two settings φ=0,π/2. Define

    mφ(x)=χ(x) cos(x/2+φ),   a=π/4,
    w(t)=sin²(πt/2) for 0≤t≤2 and zero otherwise.

The cutoff χ is one through |x|≤256, decreases as cos²(π(|x|−256)/8) through 260 and is zero farther out. Its derivative norm is at most π/8. In the lab use the positive-energy compression of the multiplication coupling a w(t)mφ(x−t) tensor X. This has support before compression within a fixed interval [−260,262], peak at most πΔ/4 and lab time derivative bounded by

    (Δ²/ℏ) a (π/2 + 1/2 + π/8).

This follows by product differentiation and contractive compression. The total generator at each time is self-adjoint on the free domain by bounded self-adjoint perturbation. Free translation and P commute, so in the interaction picture the compressed generator is a w(t) P mφ P tensor X. The integral of w is one. The exact interaction propagator is therefore exp(−ia P mφ P tensor X). The pointer readout is −Y. No projection back onto the prepared band occurs.

## TRA2 · PROVED · Comparison against an auxiliary periodic multiplier

First omit both P and the cutoff. The sign mean is the position expectation of sin(2a cos(x/2+φ)). Its Fourier series is absolutely convergent by expansion in powers of cosine (the absolute coefficient sums are bounded by the hyperbolic sine series). Even harmonics vanish by half-period antisymmetry. Multiplication by the kth harmonic translates energy by k/2. Only ±1 contribute, since larger shifts miss both packets up to endpoints. The means are c cos(θ−φ), where

    c = average over z of cos z sin((π/2) cos z)
      ≥ π/4 − (π/2)³/16 > 0.54.

Use sin u≥u−u³/6 for u≥0, odd symmetry and cosine moments 1/2 and 3/8. Thus ideal response rows are orthogonal.

Restoring χ on the full line changes each mean by at most 2p where p is the input probability outside |x|≤256. Each half-band wave function has modulus ≤2/(sqrt(π)|x|) by integrating its exponential, hence p≤16/(256π)<0.02 uniformly in θ.

For the positive compression let ψ_s=exp(−is mφ tensor X)ψ for the ready input ψ and 0≤s≤a. The product rule on the first Sobolev domain gives

    ||(E−128)ψ_s|| ≤ 1/2 + a(1/2+π/8) < 1.21.

Indeed E=−i∂_x and the multiplier derivative has norm at most s||mφ'||. Thus ||(I−P)ψ_s||≤1.21/128<0.01. The equation for Pψ_s differs from compressed evolution only by the forcing P(mφ tensor X)(I−P)ψ_s. Variation of constants bounds the final vector difference within P by a/100. The discarded sector contributes at most 1/10000 to the sign expectation because the pointer effect commutes with P. The total sign error versus the periodic ideal is less than

    0.04 + 2a/100 + 1/10000 < 0.056.

Every actual mean remains affine in (cos θ,sin θ) by linearity in the input density. Antipodal subtraction bounds each row perturbation by 0.056, so the least singular value exceeds 0.54−sqrt(2)·0.056>0.46.

## TRA3 · PROVED · Calibration and real sidebands

Use CPP2 with threshold 1/4 (its h=1), m=3125 and the same trusted cardinal phases. Entry errors at most 1/20 imply fitted least singular value above 0.36. The unconditional squared residual and fallback estimates therefore give

    worst expected disk loss ≤ 16/3125 + 8 exp(−9375/400) < 0.0053.

There are 75000 references and 25000 unknown electrons. All pointer outcomes count. At fixed Δ the peak bound falls by a factor 512 relative to CPP3, but the spatial span is now 522 ℏv/Δ versus the old πℏv/(16Δ). The carrier is also fixed high above threshold. This is not a matched-resource improvement.

Leakage is unavoidable for this explicit setting. In the periodic full-line auxiliary solution the flipped pointer component is −i sin(a cos(x/2+φ)) times the wave function. Its first Fourier coefficient in modulus is at least a/2−a³/16>0.36 by the same argument. The outward shifts of the two packets occupy [127,127.5] and [128.5,129]. No other odd harmonic contributes there. Their combined projected norm is at least 0.36. Restoring χ changes the whole vector by at most 2 sqrt(p)<0.284, and comparison after projection to those positive sidebands costs at most a/100<0.008 more. Hence their probability, summing all pointer outcomes, exceeds (0.36−0.284−0.008)²>0.004. This lower bound is not a leakage tolerance guarantee.

## Scope and next dependency

The auxiliary sign can be simulated by measuring the incoming position density and randomly reporting a sign with that conditional mean, including with the finite cutoff. The positive-compression comparison limits the sign mean deviation from the finite-cutoff simulation to 2a/100+1/10000. No advantage over ideal marginal timing is established. The model assumes a synchronized spatially distributed coupling to one pointer, a linear dispersion, a trusted source, and no Fermi background or losses. Compression is nonlocal even when the precompression interaction has finite support. OPEN · Price the causal distribution of the pointer or derive a local timing benchmark with the same aperture and noise before inferring a physical advantage.
