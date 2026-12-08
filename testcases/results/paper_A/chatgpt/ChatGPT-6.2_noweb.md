# Review of paper_A.tex

## Run information
- Model: GPT-6.2
- Web search used: no
- Code execution used: yes
- Parts not checked or only partly checked: Figure images, benchmark code and raw timing data are unavailable. External citation contents, empirical results from cited papers, and literature priority could not be independently verified offline. All 15 numbered equations were examined; there are no tables or appendices in the source.
- Assumptions: Standard flat-sky lensing and cosmological Fourier conventions; positive filter scales; the starlet is the Cartesian spline wavelet explicitly defined by Eq. (12). The report is written in English to match the supplied instructions.

## Findings

### F1
- Location: Section 4.2, Eqs. (12)–(14); Section 6
- Category: equation
- Severity: major
- Confidence: high
- Quote: `Evaluation of equation \eqref{eq:splinewl} yields the following aperture mass filters:`
- Problem: Equation (14) is an axial slice of the two-dimensional starlet, not a rotationally invariant radial profile. The exact equivalence with a circular aperture and its radial shear filter does not hold for the implemented Cartesian starlet.
- Evidence: Write B for Eq. (13). Equation (12) gives ψ(u,v)=4B(2u)B(2v)−B(u)B(v). Since B(0)=2/3, its axial slice is ψ(r,0)=(8/3)B(2r)−(2/3)B(r), whose expansion gives Eq. (14). But ψ(2,0)=0 whereas ψ(√2,√2)=−[(2−√2)^3/6]^2≠0. Both positions have radius 2. Thus Eq. (14) is not the true 2D filter; the actual support extends to radius 2√2 rather than 2. A convergence delta function at either of these positions gives different starlet coefficients but identical circular aperture masses. Eq. (3), derived for circular filters, cannot convert this Cartesian kernel into the radial Q of Eq. (15).
- Correction: Distinguish exact equivalence for radial compensated wavelets from approximate equivalence for the Cartesian starlet. Implement the circularized kernel separately or use the genuine anisotropic shear kernel.

### F2
- Location: Eq. (10)
- Category: equation
- Severity: major
- Confidence: high
- Quote: `\frac{(\ell+2)^2}{\pi\theta^2}` and `\frac{(1+\ell)(2+\ell)}{\pi\theta^2}`
- Problem: The U and Q normalizations violate Eq. (3).
- Evidence: Let x=ϑ/θ and C=(ℓ+2)^2/(πθ²). The printed U equals C(1−x²)^ℓ[1/(ℓ+1)−x²]. Its radial integral from zero to x is Cθ²x²(1−x²)^(ℓ+1)/[2(ℓ+1)], as verified by differentiation. Eq. (3) then gives Q=Cℓx²(1−x²)^ℓ/(ℓ+1). For ℓ=2 the coefficient is 32/(3πθ²), while the printed coefficient is 12/(πθ²), a ratio of 9/8. Peak renormalization in the figures conceals this discrepancy.
- Correction: Retaining Q requires U's prefactor to be (ℓ+1)²(ℓ+2)/(ℓπθ²), for ℓ>0; retaining U requires Q's prefactor to be ℓ(ℓ+2)²/[(ℓ+1)πθ²]. The intended literature normalization could not be independently checked.

### F3
- Location: Eq. (5)
- Category: equation
- Severity: major
- Confidence: high
- Quote: `\left\langle\map^2\right\rangle(\theta) = \frac{1}{2\pi}\int d^2\boldsymbol{k}P(k)W(k\theta)\ ,`
- Problem: Under the standard cosmological power-spectrum convention the two-dimensional integration has the wrong prefactor.
- Evidence: With κ̃(k)=∫d²x κ(x)e^(−ik·x) and ⟨κ̃(k)κ̃*(k′)⟩=(2π)²δ²(k−k′)Pκ(k), the variance is ∫d²k Pκ(k)|Ũ(k)|²/(2π)². Angular integration gives ∫₀∞dk kPκ(k)|Ũ(k)|²/(2π). The printed equation uses the radial prefactor with the two-dimensional measure, making it too large by 2π. No alternative convention is specified.
- Correction: Use 1/(2π)² with d²k or use 1/(2π) with k dk and radial limits.

### F4
- Location: Section 4.3
- Category: other
- Severity: major
- Confidence: high
- Quote: `Peak counting is generally performed on the signal to noise of the $M_{ap}$, and as the noise map is generated in the same manner as the signal, it stands to reason that this will not be affected significantly. A similar argument applies to statistical moments of the $\map$ distribution such as the variance, skewness and kurtosis computations performed on the aperture mass map directly, which subtract the mean from the map inherently.`
- Problem: Truncation does not merely introduce a spatially constant offset; using the same filter for noise does not cancel the change in signal response.
- Evidence: For κ(x)=cos(k·x), convolution multiplies amplitude by Ũ(k). Removing the outer part of U changes the amplitude at nonzero k, not just at k=0. Subtracting the mean does not restore the variance, proportional to |Ũ(k)|². For white shape noise, the noise variance is proportional to ∫d²x Q², whereas the signal is ∫d²x γ_t Q. These generally change by different factors. For JBJ04 with b=1/2, truncation at θ retains only 1−e^(−1)(1+1+1/2)≈0.0803 of the total squared Q norm, by integrating t²e^(−t) with t=ϑ²/θ². No general insensitivity follows; actual peak-count biases require empirical assessment.
- Correction: Limit mean subtraction to genuinely constant additive offsets and distinguish statistics of full analytic filters from those of truncated maps.

### F5
- Location: Section 4.4; Section 6
- Category: other
- Severity: major
- Confidence: high
- Quote: `The starlet filter is very well-behaved at high frequencies, showing no oscillations at any frequency, which results from the fact that the starlet transform algorithm applies no truncation to the starlet filter functions. Therefore, the starlet transform at each scale represents a strictly limited range of frequencies, with no contamination from higher-frequency modes.`
- Problem: Compact spline support does not imply strict band limitation or absence of sidelobes.
- Evidence: The centered cubic B-spline Fourier transform is B̃(k)=[sin(k/2)/(k/2)]⁴. From Eq. (12), ψ̃(kx,ky)=B̃(kx/2)B̃(ky/2)−B̃(kx)B̃(ky). On ky=0 it vanishes at kx=4π but is positive at 2π and 6π. Thus its power has sidelobes. A nonzero compactly supported filter cannot also have compact Fourier support. The discrete à trous filter has periodic frequency responses, not exact band limitation. The significance of sidelobes in the plotted frequency interval cannot be determined without the figure.
- Correction: Describe approximate localization with attenuated sidelobes rather than strict frequency limitation and absence of oscillations at every frequency.

### F6
- Location: Eq. (3), Section 2.1
- Category: prior work
- Severity: minor
- Confidence: high
- Quote: `as we derive here for the first time`
- Problem: The Q–U relation is standard in the original aperture-mass formalism and not a new derivation. The manuscript also states it without deriving it.
- Evidence: The standard azimuthal shear identity ⟨γ_t⟩(r)=2r⁻²∫₀ʳds s⟨κ⟩(s)−⟨κ⟩(r), combined with compensation and integration by parts, yields Q=2r⁻²∫₀ʳds sU(s)−U(r). Schneider (1996), already cited as S96, is known to introduce this relation in the aperture-mass construction. Basis: own knowledge of the literature, not a web lookup; the original publication has not been reopened.
- Correction: Remove the priority claim and attribute the relation to the established formalism.

### F7
- Location: Eqs. (1)–(2)
- Category: equation
- Severity: minor
- Confidence: high
- Quote: `\map(\bt) = \int d^2\boldsymbol{\vartheta}\ \kappa(\boldsymbol{\vartheta}) U(|\boldsymbol{\vartheta}|)\ .` and `\map(\bt) = \int d^2\boldsymbol{\vartheta}\ \gamma_t(\bx) Q(|\bx|)\ ,`
- Problem: The evaluation position is absent on both right-hand sides. As written the expressions give one aperture value rather than a map.
- Evidence: Holding κ fixed and varying θ as a vector leaves the first integral unchanged. A convolution at position θ must translate the kernel or field; the tangential shear direction must refer to the translated aperture center.
- Correction: Use κ(θ+ϑ) in Eq. (1) and γ_t(θ+ϑ;θ) in Eq. (2), where ϑ denotes displacement from the aperture center. An explicit local-coordinate convention would also suffice.

### F8
- Location: Sections 3 and 4.2
- Category: equation
- Severity: minor
- Confidence: high
- Quote: `with $\psi(x,y) = \psi(x)\psi(y)$.` and `the  wavelet $\psi(x,y)$ is separable`
- Problem: The starlet wavelet in Eq. (12) is not a separable product; only its scaling function is separable. The product construction does not describe general 2D wavelets either.
- Evidence: At coordinates 0 and 1, Eq. (12) gives ψ(0,0)=4/3, ψ(0,1)=ψ(1,0)=−1/9, ψ(1,1)=−1/36. The determinant ψ(0,0)ψ(1,1)−ψ(0,1)ψ(1,0)=−4/81 is nonzero. Any product of independent functions of x and y has zero determinant for such a matrix.
- Correction: State that the scaling function is separable and the wavelet is a difference of two separable scaling functions. Eq. (8) remains valid by direct integration.

### F9
- Location: Section 4.1, following Eq. (11)
- Category: numerical claim
- Severity: minor
- Confidence: high
- Quote: `shows a peak at $\vartheta = 2\theta$`
- Problem: The peak radius is wrong for both stated choices of b.
- Evidence: For positive A,b, Q is proportional to t e^(−t), with t=bϑ²/θ². Its derivative is e^(−t)(1−t), so its maximum is at t=1. For b=1/2 this gives √2 θ; for b=4 it gives θ/2.
- Correction: Replace the radius by θ/√b (or √2 θ for JBJ04).

### F10
- Location: Abstract; Section 5.1
- Category: consistency
- Severity: minor
- Confidence: high
- Quote: `$2$ to $128$ pixels` versus `At $\theta = 64$ pixels, the wavelet transform is $\sim 1200 \times$ faster`
- Problem: The upper aperture radius in the abstract differs from the radius associated with the maximum reported speedup.
- Evidence: Section 5.1 lists θ=[2,4,8,16,32,64] and explicitly uses ϑ_cut=θ for the aperture-mass algorithm. Thus the 1200-fold speedup corresponds to a truncation radius of 64 pixels. The starlet axial support extends to 128 pixels, but that is not the comparator aperture radius; using that support convention consistently would change the lower endpoint to 4 pixels.
- Correction: State 2–64 pixels for the benchmark aperture radii.

### F11
- Location: Section 5.2
- Category: numerical claim
- Severity: minor
- Confidence: high
- Quote: `a field of $3.95 \times 3.95$ deg$^2$, which is a scale-up of $\sim 60$ in area`
- Problem: The area ratio relative to the preceding 0.5 deg² exposure is incorrect.
- Evidence: 3.95²/0.5=31.205. A factor of 60 would require a reference area near 0.26 deg².
- Correction: Replace approximately 60 with approximately 31.

### F12
- Location: Figure 1 caption; Section 4.3; Figure 2 caption
- Category: consistency
- Severity: minor
- Confidence: high
- Quote: `taking $\ell = 2$, labelled S98` versus `taking $\ell = 3$` and `both $\ell = 3$ as before`
- Problem: The Figure 1 caption and discussion specify different polynomial orders.
- Evidence: Eq. (10) has different normalized radial shapes at ℓ=2 and ℓ=3; the change is not merely an overall normalization. The figure is unavailable, so the intended value cannot be determined.
- Correction: Make the caption and discussion agree with the order actually used.

### F13
- Location: Section 4.4
- Category: other
- Severity: minor
- Confidence: high
- Quote: `This step function introduces a discontinuity in the filter function, which manifests as oscillations in the Fourier space response of the filter.`
- Problem: For the orders plotted, the filter itself is continuous at the aperture boundary.
- Evidence: The factor (1−ϑ²/θ²)^ℓ in Eq. (10) vanishes at ϑ=θ for positive integer ℓ. For ℓ=1 the filter is continuous but its first derivative generally jumps; for ℓ=3 the first two derivatives also match the exterior zero function. Compact support and finite differentiability explain the Fourier tails without a jump in the function itself.
- Correction: Refer to compact support and discontinuities of sufficiently high derivatives.

### F14
- Location: Section 2.1, filter requirements
- Category: consistency
- Severity: minor
- Confidence: high
- Quote: `The filter functions $Q(\vartheta)$ and $U(\vartheta)$ may take any form, subject to the conditions outlined above, namely:` and `The filter function should be compensated within the aperture being considered.`
- Problem: Compensation is a requirement on U, not Q; Q is linked to U and cannot be chosen independently.
- Evidence: Eq. (11) has strictly positive Q for positive ϑ,A,b. Its weighted integral over all radii is A/(2b), not zero. Yet Eq. (11) satisfies Eq. (3) and U is compensated over all radii. The compact polynomial Q likewise has a positive weighted integral. Requiring both filters to be compensated would reject the manuscript's own examples.
- Correction: Specify the compensation and Fourier-window conditions for U, and require Q to be related to U through Eq. (3).

## Checked and found correct
- Eqs. (1)–(2): centered-aperture forms are the usual convergence and tangential-shear integrals, subject to F7.
- Eqs. (3)–(4): radial filter relation and compensation are consistent. If U is supported on [0,R] and ∫₀ᴿrU(r)dr=0, Eq. (3) gives Q=0 outside R. Constant convergence gives zero aperture mass.
- Eq. (6): for real radial U its Fourier transform is real, so [Ũ(k)]² equals its squared modulus.
- Eq. (7): the positive-scale 1D wavelet transform has correct L² normalization, since ∫|a⁻¹/²ψ((x−b)/a)|²dx=∫|ψ(u)|²du. Exact aperture equivalence requires matching scale normalization and a suitable symmetric wavelet.
- Eq. (8): the integral of a product of compensated 1D wavelets vanishes; Eq. (12) also integrates to zero by the dilation Jacobian.
- Eq. (9): reconstruction telescopes when each detail is the difference of successive smooth maps. With J−1 details and one residual there are J arrays.
- Eq. (10): U's shape is compensated independently of its prefactor; its radial antiderivative in F2 vanishes at x=1. Both filters have compact support.
- Eq. (11): the weighted radial integral of U from zero to r is (A/2θ²)r² exp(−br²/θ²); substitution into Eq. (3) reproduces Q exactly. Its weighted integral at infinity is zero, whereas at finite positive r it is nonzero.
- Eq. (12): 1/4 is the correct normalization for a factor-two dilation in two dimensions; each normalized scaling term has equal integral after the outer factor is included.
- Eq. (13): the cubic B-spline is even, has B(0)=2/3, B(1)=1/6 and vanishes for |x|≥2. The piecewise polynomials integrate to one.
- Eq. (14): expanding the axial starlet slice yields the printed coefficients. Symbolic integration gives ∫₀^(1/2)ηU dη=3/40, ∫₀¹ηU dη=1/30, and ∫₀²ηU dη=0; the radial surrogate really is compensated at 2θ.
- Eq. (15): symbolic piecewise substitution in Eq. (3), using Eq. (14), gives identically zero difference on (0,1/2), (1/2,1), (1,2), and (2,∞). Q is zero beyond 2 and its apparent singularity at zero is removable. This verifies the radial surrogate, not equivalence to the Cartesian starlet.
- Section 4.3: for the Gaussian-derived filter the residual weighted U integral at 5θ relative to its value at θ is 25 exp(−12)≈0.000154 for b=1/2, consistent with much smaller compensation error at the larger radius.
- Section 4.4: untruncated Gaussian-derived U has Fourier response proportional to k² exp[−k²θ²/(4b)], and its power has one nonzero-frequency peak without oscillations.
- Section 5.1: direct pixel-space circular aperture summation scales as O(N²ϑ_cut²), ignoring edges and fixed overhead; a fixed-size dilated spline filter bank costs O(N²J). Increasing the direct truncation radius by five multiplies asymptotic aperture work by 25, broadly consistent with the stated order-of-magnitude estimate.
- Section 5.1: the six dyadic scales correspond correctly to J=2 through 7 including the smooth residual. The stated timing ratios imply T_starlet(7)/T_starlet(2)≈2.5 from the two small-radius comparisons; this is compatible with linear scaling in J−1 plus fixed overhead.
- Section 5.2: 0.5 deg²=1800 arcmin²; multiplying by 30 and 100 galaxies/arcmin² gives 54,000 and 180,000 galaxies respectively. One-square-arcminute pixels give 1800 pixels.
- Section 5.2: enumerating all n-tuples directly gives O(N_gal^n) for fixed n; a fixed-order moment of an already filtered map can be accumulated in linear time in pixel count.
- References: programmatic comparison found 29 unique citation keys in the manuscript body and 29 bibliography keys, with no missing or uncited keys. This verifies key correspondence only, not bibliographic facts or the precise results attributed to each publication.

## Summary
The principal mathematical problem is the identification of an axial slice of the Cartesian starlet with a genuinely circular aperture filter, undermining the claim of exact equivalence for the implemented transform even though the two radial surrogate filters are internally consistent. Additional errors concern the normalization of the polynomial filter pair, the variance integral, and claims of strict frequency localization and insensitivity to truncation. Several independently reproducible numerical and textual discrepancies were also identified, while the spline algebra and citation-key matching passed their checks. No external literature, unavailable figure images, or benchmark implementation was consulted, so empirical results and most literature attributions remain independently unverified.
