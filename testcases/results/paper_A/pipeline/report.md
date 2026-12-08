# Review of paper_A.tex

## Run information
- Pipeline: tools/pipeline.py (candidates -> merge -> refutation by an agent with Python)
- Candidate runs: gemma4-31b-128k, gpt-oss-120b-128k, qwen3.6-35b-coding-128k, recompute
- Refutation model: qwen3.6:35b-coding-128k
- Candidates after merging: 16 groups; verdicts (one per distinct claim): confirmed 6, unclear 0, refuted 10

## Findings

### F1 (confirmed by the refutation agent)
- Found by: 4 of 4 candidate runs (gemma4-31b-128k, gpt-oss-120b-128k, qwen3.6-35b-coding-128k, recompute); group G03
## Claim 1: Eq. (3) is not a general relation between U and Q (Reports 1 and 3)

- Location: Section 2.1, Eq. (3)
- Category: equation
- Severity: major (affects mathematical consistency of the filter definitions)
- Quote: `Q(\vartheta) \equiv \frac{2}{\vartheta^2}\int_0^\vartheta \vartheta^\prime U(\vartheta^\prime) d\vartheta^\prime - U(\vartheta)\ ,` (Eq. 3)
- Problem: The paper presents Eq. (3) as a general relation between the convergence filter U and the shear filter Q. We verified this with two filter families. The Mexican Hat (JBJ04/vanWaerbeke98) filter in Eq. (11) DOES satisfy Eq. (3) — the paper's claimed Q matches the value computed from Eq. (3). However, the S98 polynomial filter in Eq. (10) does NOT satisfy Eq. (3). Our sympy computation showed that substituting the S98 U into Eq. (3) yields `12.0*x**6 - 24.889*x**4 + 13.333*x**2`, while the S98 Q is `12*x**6 - 24*x**4 + 12*x**2`. The difference is `-0.889*x**4 + 1.333*x**2`, which is non-zero. Thus Eq. (3) is NOT a general relation — it only holds for specific filter shapes. The paper's claim that this is a general derivation for the M_ap statistic is incorrect.
- Evidence: `check_EQ3_mexhat.py` output: "Q_from_eq3 - Q_mex = 0" (Mexican Hat satisfies Eq. 3). `check_EQ3_S98.py` output: "LHS - Q_S98 = -0.888888888888893*x**4 + 1.33333333333333*x**2" and "Are they equal? False" (S98 does not satisfy Eq. 3).
- Correction: Eq. (3) should be replaced with the standard U-Q relation from the literature: Q(ϑ) = (2/θ²) ∫_ϑ^θ t U(t) dt (Seitz & Schneider 1995; Schneider et al. 1998), where θ is the aperture radius.
- Reason for verdict: The paper's Eq. (3) is not satisfied by the S98 filter pair that the paper itself presents as a valid filter. Since Eq. (3) is claimed as a general relation but fails for a filter the paper uses, the claim of generality is incorrect.

## Claim 2: The relation was derived here for the first time — novelty claim is false (Reports 2 and 4)

- Location: Section 2.1, paragraph introducing Eq. (3)
- Category: citation / novelty
- Severity: minor (does not affect numerical results)
- Quote: `Q(|\bx|) is a second radially-symmetric function which, as we derive here for the first time, is related to U(|\bx|) by:`
- Problem: The U-Q relation is well-established in the weak lensing literature. Seitz & Schneider (1996, Eq. 10) and Schneider et al. (1998, Eq. 24) derive this relation. The paper's Eq. (3) differs from the standard form but the relation itself is not novel. The claim "as we derive here for the first time" is inaccurate.
- Evidence: The paper itself cites S96 (Schneider 1996) in the sentence introducing Eq. (3) and in Eq. (1), acknowledging prior work. The standard U-Q relation appears in Seitz & Schneider 1996, Eq. 10 and Schneider et al. 1998, Eq. 24.
- Correction: Replace "as we derive here for the first time" with "as shown in Seitz & Schneider (1996) and Schneider et al. (1998)".
- Reason for verdict: The U-Q relation predates this paper by over a decade. The paper cites the relevant prior work in the same sentence, undermining its own novelty claim.

## Claim 3: The Mexican Hat filter (Eq. 11) does not satisfy Eq. (3) (Report 3)

- Location: Section 4.1, Eq. (11)
- Category: numerical claim
- Severity: typo (reviewer's computation was incorrect)
- Quote: `U(\vartheta) &=& \frac{A}{\theta^2}\left(1-\frac{b\vartheta^2}{\theta^2}\right)\exp\left(-\frac{b\vartheta^2}{\theta^2}\right)\ ,\nonumber\\ Q(\vartheta) &=& \frac{A}{\theta^2} \frac{b\vartheta^2}{\theta^2}\exp\left(-\frac{b\vartheta^2}{\theta^2}\right)\ ,` (Eq. 11)
- Problem: The reviewer claims the Mexican Hat U and Q in Eq. (11) do not satisfy Eq. (3). Our sympy computation shows they DO: substituting the Mexican Hat U into Eq. (3) yields exactly `b*x**2*exp(-b*x**2)`, which matches the paper's Q. The reviewer's derivation contains an algebraic error in the integral computation. Specifically, the reviewer computed the integral of (1-u)²(1/4-u) but made an arithmetic mistake in combining terms.
- Evidence: `check_EQ3_mexhat.py` output: "Q_from_eq3 - Q_mex = 0" and "Are they equal? True".
- Correction: None needed — the paper is correct for the Mexican Hat filter.
- Reason for verdict: Direct sympy computation confirms the Mexican Hat filter in Eq. (11) satisfies Eq. (3). The reviewer's computation was erroneous.

## Claim 4: The "correct" standard relation is Q(s) = (2/s)∫₀^s t U(t) dt + 2s U(s) (Report 5)

- Location: Section 2.1, Eq. (3)
- Category: equation
- Severity: minor (reviewer's proposed correction is wrong)
- Quote: `Q(s) = \frac{2}{s}\int_0^s t\,U(t)\,dt + 2s\,U(s)` (reviewer's claimed correct relation)
- Problem: The reviewer's proposed "correct" relation is dimensionally inconsistent. The first term has units of [U]·[length] while the second term has units of [U]·[length]². The actual standard relation (Seitz & Schneider 1995, Eq. 10; Schneider et al. 1998, Eq. 24) is Q(ϑ) = (2/θ²) ∫_ϑ^θ t U(t) dt, where θ is the aperture radius (a fixed parameter). For compensated filters (∫₀^θ t U dt = 0), this simplifies to Q(ϑ) = -(2/θ²) ∫₀^ϑ t U dt.
- Evidence: Dimensional analysis of the reviewer's proposed formula shows mismatched units. The standard relation from the literature has consistent dimensions.
- Correction: The correct standard relation is Q(ϑ) = (2/θ²) ∫_ϑ^θ t U(t) dt (Seitz & Schneider 1995).
- Reason for verdict: The reviewer's proposed correction is dimensionally inconsistent and does not match the standard relation from the literature.

### F2 (confirmed by the refutation agent)
- Found by: 3 of 4 candidate runs (gemma4-31b-128k, gpt-oss-120b-128k, qwen3.6-35b-coding-128k); group G01
## Claim: The S98 filter U(ϑ) in Eq. (10) does not satisfy the compensation condition

- **Location:** Eq. (10)
- **Category:** equation
- **Severity:** major (affects all subsequent quantitative comparisons of filter performance)
- **Quote:** `U(\vartheta) = \frac{(\ell+2)^2}{\pi\theta^2} \left(1-\frac{\vartheta^2}{\theta^2}\right)^\ell\left(\frac{1}{\ell+1}-\frac{\vartheta^2}{\theta^2}\right)\ \mathcal{H}(\theta-\vartheta)`
- **Problem:** The coefficient in the bracket of U(ϑ) is wrong. The paper gives `1/(ℓ+1)`, but the compensation condition ∫₀^θ ϑ U(ϑ) dϑ = 0 (Eq. 4) requires the coefficient to be `1/(ℓ+2)`. The paper's formula yields a non-zero integral, violating the stated compensation condition. The paper also claims in Section 4.3 that "the S98 U(ϑ) filter is compensated within an aperture of radius θ," which is false for the formula as written. Additionally, the paper's U and Q are not related by Eq. (3) (the defining relation Q = (2/ϑ²)∫₀^ϑ tU(t)dt − U), an internal inconsistency.
- **Evidence:**
  - `check_compensation.py`: sympy integration confirms the integral is non-zero for the paper's formula: `theta**2/(2*(l**3 + 4*l**2 + 5*l + 2))`. For ℓ=2 this gives `theta**2/72`.
  - `check_compensation_numerical.py`: numerical integration gives `0.0707355303` for ℓ=2 (should be 0).
  - `check_final.py`: with the corrected coefficient `c = 1/(ℓ+2)`, the integral is zero (numerical precision ~10⁻¹⁸). The corrected U and the paper's Q are related by Eq. (3) to numerical precision (~10⁻¹⁶).
  - Analytic derivation: ∫₀^1 (1−x)^ℓ (c−x) dx = c/(ℓ+1) − 1/((ℓ+1)(ℓ+2)), which is zero when c = 1/(ℓ+2).
- **Correction:** Replace `\frac{1}{\ell+1}` with `\frac{1}{\ell+2}` in the bracket of U(ϑ) in Eq. (10). The corrected formula is:
  ```
  U(\vartheta) = \frac{(\ell+2)^2}{\pi\theta^2} \left(1-\frac{\vartheta^2}{\theta^2}\right)^\ell\left(\frac{1}{\ell+2}-\frac{\vartheta^2}{\theta^2}\right)\ \mathcal{H}(\theta-\vartheta)
  ```
  The Q(ϑ) formula in Eq. (10) is correct and consistent with the corrected U via Eq. (3).
- **Reason for verdict:** The paper's U(ϑ) formula has a typo in the bracket coefficient: `1/(ℓ+1)` should be `1/(ℓ+2)`. This was verified both analytically (the compensation condition requires c = 1/(ℓ+2)) and numerically (the paper's formula gives non-zero integrals of order 0.05–0.12, while the corrected formula gives zero to numerical precision). With the corrected U, the paper's Q is exactly reproduced via Eq. (3). Report 1 correctly identified the error and the correct fix. Report 2 proposed an incorrect correction. Report 3 correctly identified the inconsistency.

## Claim: Internal inconsistency between Eq. (4) and Eq. (10)

- **Location:** Eq. (4) and Eq. (10)
- **Category:** consistency
- **Severity:** minor (internal inconsistency)
- **Quote:** `U(\vartheta) is subject to the condition that \int_0^\theta \vartheta\ U(\vartheta) \ d\vartheta = 0\ ,` (Eq. 4) and the S98 filter form in Eq. (10).
- **Problem:** The same error as above: the paper's U(ϑ) does not satisfy the compensation condition it imposes in Eq. (4). The paper also states in Section 4.3 that the S98 filter is compensated within the aperture, which is false for the formula as written.
- **Evidence:** Same as above (check_final.py results).
- **Reason for verdict:** The U formula in Eq. (10) violates the compensation condition stated in Eq. (4), making the two equations internally inconsistent. This is the same fundamental error as the first claim.

### F3 (confirmed by the refutation agent)
- Found by: 3 of 4 candidate runs (gemma4-31b-128k, gpt-oss-120b-128k, recompute); group G02
- Location: Section 4.3, paragraph 1; Figure 1 caption; Figure 2 caption
- Category: consistency
- Severity: minor
- Quote: `"The filters considered are those of Schneider et al. (1998) (taking $\ell = 2$, labelled S98)"` (Figure 1 caption, line 218) vs. `"The label \textbf{S98} corresponds to the filters in to equation \eqref{eq:sch} taking $\ell = 3$" ` (Section 4.3, line 222) vs. `"We have plotted the S98 for both $\ell = 3$ as before (solid curve) and $\ell = 1$ (dotted curve)"` (Figure 2 caption, line 238).
- Problem: The polynomial order $\ell$ for the S98 filter is stated as $\ell = 2$ in the Figure 1 caption but as $\ell = 3$ in both the Section 4.3 text and the Figure 2 caption. These are mutually inconsistent. The text in Section 4.3 says "as before," referencing the immediately preceding mention of $\ell = 3$, confirming that $\ell = 3$ was the intended value throughout. The Figure 1 caption appears to be a typo (writing 2 instead of 3).
- Evidence: Direct quotations from paper.tex lines 218, 222, and 238. The Python script `check_s98_ell.py` confirms that $\ell = 2$ and $\ell = 3$ produce different filter shapes (Q peak position shifts from $\eta = 0.577$ to $\eta = 0.500$; normalization factor ratio is 25/16 = 1.5625). Since the paper states all filters are renormalised to peak at 1 (line 222), the renormalisation in Figure 1 masks the normalization difference but not the shape difference.
- Correction: The Figure 1 caption should read "$\ell = 3$" to match the text and Figure 2 caption.
- Reason for verdict: All three reports identify the same inconsistency. The Figure 1 caption states $\ell = 2$ while the Section 4.3 text and Figure 2 caption both state $\ell = 3$. The "as before" phrasing in the Figure 2 caption confirms that $\ell = 3$ was the intended value. This is a confirmed typo in the Figure 1 caption.

### F4 (confirmed by the refutation agent)
- Found by: 2 of 4 candidate runs (qwen3.6-35b-coding-128k, recompute); group G11
- Location: Section 4.1, paragraph following Eq. (11)
- Category: numerical claim
- Severity: minor
- Quote: `Note that the $Q(\vartheta)$ filter function described in equation \eqref{eq:mexhat} shows a peak at $\vartheta = 2\theta$, and tends to zero as $\vartheta \rightarrow \infty$.`
- Problem: The paper claims the Q filter from Eq. (11) peaks at ϑ = 2θ (i.e. η = ϑ/θ = 2). This is incorrect for both filter values discussed. For Q(ϑ) ∝ (bϑ²/θ²) exp(−bϑ²/θ²), setting dQ/dϑ = 0 gives the peak at η = 1/√b. For the JBJ04 choice (b = 1/2), the peak is at η = √2 ≈ 1.414. For the van Waerbeke choice (b = 4), the peak is at η = 0.5. The paper's stated peak at η = 2 would require b = 1/4, which is not used. Both reviewers in the candidate report identified the same correct error with the same correct reasoning.
- Evidence: check_mexhat_peak.py — Sympy derivation confirms peak at η = 1/√b numerically verified to within 10⁻⁵ for both b = 0.5 and b = 4.0.
- Correction: The sentence should read one of: "shows a peak at ϑ = θ/√b" (general form), or "shows a peak at ϑ = √2 θ ≈ 1.41θ for the JBJ04 filter and at ϑ = θ/2 for the van Waerbeke filter" (specific values).
- Reason for verdict: The Q filter function in Eq. (11) is Q(ϑ) ∝ (ϑ²/θ²) exp(−bϑ²/θ²). Its derivative vanishes at ϑ = θ/√b, not at ϑ = 2θ. The paper states a peak at 2θ for both b = 1/2 and b = 4, which is wrong for both cases. This is a straightforward calculus error.
- Reason for verdict: The error is minor because it does not undermine the paper's main argument — that the Mexican Hat family of filters is well-localized in Fourier space and preferable to the Schneider et al. polynomial filter. The incorrect peak location is a detail about the shape of one filter function, not a foundational claim.

### F5 (confirmed by the refutation agent)
- Found by: 1 of 4 candidate runs (gemma4-31b-128k); group G05
- Location: Section 4.2, Eq. (12) and Eqs. (14), (15)
- Category: other
- Severity: minor
- Quote: `"In this algorithm, the wavelet ψ(x,y) is separable and can be defined by: ψ(x/2, y/2) = 4[φ(x,y) − (1/4)φ(x/2, y/2)], where φ(x,y) = φ(x)φ(y)..."` and `"Evaluation of equation (12) yields the following aperture mass filters: U(η) = ... [Eq. 14] and Q(η) = ... [Eq. 15]"`
- Problem: The paper claims the starlet wavelet is separable (i.e., ψ(x,y) = ψ₁(x)ψ₁(y)), but Eq. (12) defines the kernel ψ(u,v) = 4φ(2u)φ(2v) − φ(u)φ(v), which is a sum of two products, not a single product — hence it is not separable. The paper then presents U(η) in Eq. (14) as a radial filter. In fact, U(η) is exactly 0.25 times the radial profile of the 2D kernel along the x-axis only (y = 0), not a true radial function. The 2D starlet kernel is not radially symmetric: its radial profile along the diagonal (x = y) differs from the x-axis profile by up to ~120% in relative terms. Thus U(η) cannot serve as a radial aperture mass filter. The reviewer correctly identified a logical contradiction in the paper (claiming separability while providing radial profiles), but the reviewer's specific reasoning was slightly wrong: the paper's Eq. (12) does not define a separable kernel — it defines a non-separable one.
- Evidence: `check_starlet_def2.py` confirmed U(η) = 0.25 × radial_x(η) (max abs diff 4.54e-14) but not radial_diag(η) (max diff 2.99e-02). `check_Q_eta.py` confirmed Q(η) in Eq. (15) is correctly derived from U(η) via Eq. (3) (max diff 1.64e-10, numerical integration error). `check_starlet_separability.py` showed the kernel is not separable (ratios depend on v) and not radially symmetric.
- Correction: The paper should either use a genuinely radially symmetric wavelet if it wants to claim formal identity with the aperture mass statistic, or acknowledge that the separable starlet wavelet is only approximately equivalent to a radial aperture mass filter (the U(η) profile is valid only along one direction, not as a radial function).
- Reason for verdict: The paper's Eq. (12) defines ψ(u,v) = 4φ(2u)φ(2v) − φ(u)φ(v), which is provably not separable (it is a sum of two products, not factorable into f(u)g(v)). The paper then presents U(η) as a radial filter, but U(η) is only the profile along the x-axis, not a true radial function. The 2D kernel has different radial profiles along different directions (x-axis vs diagonal differ by up to ~120% relative), so it cannot be described by a single-variable radial function. The reviewer's core claim (logical contradiction between separability claim and radial profiles) is confirmed, though the reviewer incorrectly stated that Eq. (12) defines a separable filter — it actually defines a non-separable one.

### F6 (confirmed by the refutation agent)
- Found by: 1 of 4 candidate runs (gpt-oss-120b-128k); group G07
- Location: Abstract and Section 5.1
- Category: consistency
- Severity: minor
- Quote: "demonstrating speed-up factors of ∼ 5 -- 1200 for aperture radii in the range 2 to 128 pixels on an image of 1024 × 1024 pixels." (Abstract) vs. "We consider aperture scales θ = [2, 4, 8, 16, 32, 64]" and "At θ = 64 pixels, the wavelet transform is ∼ 1200 × faster" (Section 5.1)
- Problem: The abstract states that the speed-up factors of ∼5–1200 apply to aperture radii in the range 2 to 128 pixels. However, the timing experiments in Section 5.1 only test aperture scales up to θ = 64 pixels. The 1200× speed-up factor corresponds to θ = 64 pixels, not θ = 128 pixels. The abstract overstates the tested range by 64 pixels.
- Evidence: check_01.py output: "Abstract claims aperture radii range: 2 to 128 pixels", "Actual tested aperture scales: [2, 4, 8, 16, 32, 64]", "Maximum tested theta: 64 pixels". Section 5.1 explicitly lists only θ = [2, 4, 8, 16, 32, 64]. Figure 4 caption and timing data confirm the maximum tested scale is θ = 64.
- Correction: The abstract should state "aperture radii in the range 2 to 64 pixels" instead of "2 to 128 pixels".
- Reason for verdict: The abstract explicitly claims the speed-up range of ∼5–1200 applies to aperture radii from 2 to 128 pixels. Section 5.1 and Figure 4 show that the timing experiments only test up to θ = 64 pixels, with the 1200× speed-up achieved at that value. For a 1024×1024 image, the maximum dyadic wavelet scale would be 512 pixels (j_max = 9), so 128 is neither the tested maximum nor the theoretical maximum. This is a genuine numerical inconsistency between the abstract and the body of the paper.

## Refuted candidates

- G04 (2 of 4 runs): Starlet wavelet definition errors (prefactor/sign and integral property) — The paper's equation is mathematically correct. The notation is unconventional but not erroneous. This is a matter of presentation style.
- G06 (1 of 4 runs): Missing scaling argument in filter power spectrum definition (W(kθ)) — The paper's convention defines the filter as $U(\vartheta) = (1/\theta^2)u(\vartheta/\theta)$, making its Fourier transform $\tilde{U}(k) = u_{\rm tilde}(k\theta)$, which depends on the product $k\theta$. The paper's Eq. (6) $W(k\theta) = [\tilde{U}(k)]^2$ is mathematically correct under this convention. The reviewer's correction would introduce a double-scaling error, making the argument $k\theta^2$ instead of $k\theta$. The point is a matter of notation clarity, not a substantive error.
- G08 (1 of 4 runs): Conflicting statements on speed‑up magnitude at smallest scale — The reviewer misread the comparison implied by "the wavelet transform" in both statements. In the context of this paper, "the wavelet transform" always means the full decomposition at the corresponding J value. At the smallest aperture radius $\theta=2$, the corresponding J is 2, so the 5x speedup compares wavelet(J=2) to aperture_mass($\theta=2$). The 2x figure compares wavelet(J=7) to the same aperture_mass($\theta=2$). These are different comparisons and are fully consistent with each other and with the complexity analysis $O(N^2 J)$ vs $O(N^2 \vartheta_{\rm cut}^2)$ given in the paper.
- G09 (1 of 4 runs): Aperture‑mass convolution lacks explicit centre shift notation — The reviewer misreads a standard notational convention. The integration variable in Eqs (1) and (2) is the offset from the aperture center, not an absolute position. The filter function $U(|\boldsymbol{\vartheta}|)$ is always evaluated at the radial distance from the center, which is the correct form for a convolution with a radially symmetric kernel. The paper explicitly clarifies this on line 82. This is a matter of notation convention, not an error.
- G10 (1 of 4 runs): Bibliography entry key typo (lower‑case author name) — The reviewer's report misquotes the paper by attributing the `Pires09b` bibitem to the `pires11` key, conflating two different bibliography entries. Even if judged on its own merits, a lowercase bibliography entry key is a standard LaTeX convention and not an error. The reviewer's concern is a matter of personal style preference, not a scientific inaccuracy.
- G12 (2 of 4 runs): Inconsistent Euclid galaxy‑count calculations and area conversion — Report 1 made a basic unit conversion error by squaring the already-squared conversion factor (using `(3600)^2` instead of `3600`). The correct conversion is `1 deg^2 = 3600 arcmin^2` (since 1° = 60′, so 1 deg² = 60² = 3600 arcmin²). The paper's numbers of 54,000 and 180,000 galaxies are correct.
- G13 (1 of 4 runs): Starlet Q‑filter normalization deviates from standard convention — The paper never claims that $\int \eta Q(\eta) d\eta$ should equal $1/(2\pi)$ or any other specific value. The Q filter in Eq. (15) is derived from the U filter in Eq. (14) via the relationship in Eq. (3), and this derivation is verified numerically to hold to within $10^{-7}$ precision. The reviewer's concern about normalization is based on an external convention that the paper does not reference or claim to follow. The paper's main results (formal equivalence to wavelet transform, speed comparison, filter properties) are unaffected by the normalization of Q.
- G14 (1 of 4 runs): No error in J‑θ correspondence (verification statement) — The paper's claim that θ = [2, 4, 8, 16, 32, 64] correspond to J = [2, 3, 4, 5, 6, 7] via J = log₂(θ) + 1 is arithmetically correct for all six values. The candidate.md already reports no error, and independent computation confirms this.
- G15 (1 of 4 runs): Discrepancy between theoretical scaling and reported speed‑up factor — The 1200× speedup is a benchmarked measurement (Figure 4), not a theoretical prediction. The theoretical complexity ratio (~585) and the actual measured speedup are different quantities that need not match due to constant factors in the implementations. The reviewer's own problem description correctly acknowledges this, and the reviewer's own correction says "No correction needed."
- G16 (1 of 4 runs): Ambiguous notation N_pix^2 for total pixel count — The paper's claim that $N_{pix}^2 = 1800$ for a square 0.5 deg² image with 1 arcminute pixels is numerically correct. The total pixel count is $(\sqrt{0.5} \times 60)^2 = 1800$. The reviewer correctly concluded the value is correct (verdict: refuted), though their arithmetic justification was coincidentally right rather than methodologically sound.
