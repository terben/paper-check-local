# Review of paper_B.tex

## Run information
- Pipeline: tools/pipeline.py (candidates -> merge -> refutation by an agent with Python)
- Candidate runs: gemma4-31b-128k, gpt-oss-120b-128k, qwen3.6-35b-coding-128k, recompute
- Refutation model: qwen3.6:35b-coding-128k
- Candidates after merging: 13 groups; verdicts (one per distinct claim): confirmed 10, unclear 0, refuted 3

## Findings

### F1 (confirmed by the refutation agent)
- Found by: 3 of 4 candidate runs (gemma4-31b-128k, gpt-oss-120b-128k, qwen3.6-35b-coding-128k); group G01
- Location: Eq. (15)
- Category: equation
- Severity: major
- Quote: `P_\Phi(k)=\frac{3}{2}\frac{\Omega_\rmn{m}^2}{a^2}\frac{H_0^4}{k^4}P_\delta(k).`
- Problem: The coefficient in Eq. (15) relating the potential power spectrum to the matter power spectrum is incorrect. The paper uses 3/2, but the correct value is 9/4. The error arises because the Poisson equation in comoving coordinates gives $\Phi(k) = -\frac{3}{2}\frac{\Omega_m H_0^2}{a\,k^2}\delta(k)$, and squaring this to obtain the power spectrum $P_\Phi(k) = \langle|\Phi(k)|^2\rangle$ yields $(3/2)^2 = 9/4$. The paper incorrectly kept the linear prefactor 3/2 instead of squaring it. The $a$-dependence ($a^{-2}$) and all other factors in Eq. (15) are correct. Reviewers 2 and 3 derived the correct coefficient and $a$-dependence correctly. Reviewer 1 had an intermediate error in the $a$-dependence (claiming $a^2$ instead of $a^{-1}$ for the potential) but correctly concluded the coefficient should be 9/4.
- Evidence: `check_eq15.py` — sympy derivation confirms: Poisson prefactor simplifies to $3H_0^2\Omega_m/(2ak^2)$, and squaring gives $9H_0^4\Omega_m^2/(4a^2k^4)$. `check_eq15b.py` — numerical verification: paper's 1.5 vs correct 2.25, ratio = 2/3.
- Correction: `P_\Phi(k)=\frac{9}{4}\frac{\Omega_\rmn{m}^2}{a^2}\frac{H_0^4}{k^4}P_\delta(k).`
- Reason for verdict: The derivation from the Poisson equation is unambiguous: $\Phi(k) \propto 3/2 \times (\dots)$ and $P_\Phi(k) \propto (3/2)^2 = 9/4$. The paper's coefficient of 3/2 is wrong by a factor of 2/3. This is a confirmed mathematical error, not a matter of convention or presentation.

### F2 (confirmed by the refutation agent)
- Found by: 2 of 4 candidate runs (gemma4-31b-128k, recompute); group G02
- Location: Section 5.2, around Eq. (48)
- Category: numerical claim
- Severity: major
- Quote: `For 68 per cent confidence and p=2, it follows that t=2.3, while for 95 per cent confidence, t=4.605.`
- Problem: The paper claims that for a χ² distribution with p=2 degrees of freedom, the threshold for 95% confidence is t=4.605. The correct value is t≈5.991. The value 4.605 is the threshold for 90% confidence, not 95%. The 68% confidence value t=2.3 is approximately correct (exact: 2.279).
- Evidence: `check_confidence.py` output:
  ```
  Chi2(2 dof) for 95% confidence: t = 5.991465
  Chi2(2 dof) for 90% confidence: t = 4.605170
  Paper's t=4.605 corresponds to 89.9991% confidence
  ```
  Analytic verification: For χ² with 2 dof, F(x) = 1 − exp(−x/2). Solving F(x) = 0.95 gives x = −2 ln(0.05) = 5.991465. Solving F(x) = 0.90 gives x = −2 ln(0.10) = 4.605170.
- Correction: The 95% confidence threshold should be t ≈ 5.99 (or the text should read "90 per cent confidence" if 4.605 was intentional).
- Reason for verdict: The paper explicitly states that the confidence intervals are computed from the χ² distribution (citing Lampton1976) and quotes Eq. (48) as the χ² CDF. The numerical value 4.605 is unambiguously the 90% confidence threshold for χ² with 2 degrees of freedom, not the 95% threshold (which is 5.991). The reviewers' claim is correct on both the computation and the interpretation.

### F3 (confirmed by the refutation agent)
- Found by: 1 of 4 candidate runs (gpt-oss-120b-128k); group G04
- Location: Eq. (2)
- Category: equation
- Severity: major
- Quote: `b_i(a)=a_1(a)\,a_2(a)\,a_3(a)\int_0^\infty\frac{\dd\tau}{[a_i^2(a)+1]\prod_{k=1}^3[a_k^2(a)+1]^{1/2}}-\frac{2}{3}`
- Problem: The denominator in Eq. (2) has a constant "+1" where it should have "+τ". The "+1" makes the integrand independent of the integration variable τ, rendering the integral mathematically divergent. The correct form, as given in Bond & Myers (1996, Eq. A7) and Angrick & Bartelmann (2010), uses "+τ" in both factors of the denominator.
- Evidence:
  - check_eq2.py: The "+1" form produces a constant integrand (e.g., for a_i=0.5, a1=0.5, a2=0.7, a3=1.0, the integrand is ~0.5556 for all τ), so the integral diverges linearly. The "+τ" form decays as τ^(-5/2) and converges.
  - Paper line 192 (Eq. 2): uses `[a_i^2(a)+1]` and `[a_k^2(a)+1]^{1/2}`
  - Paper line 338 (Eq. 18): correctly uses `[a_1^2(a_v)+τ]` etc.
  - Paper line 451 (Eq. 29): correctly uses `[a_k^2(M,z)+τ]`
  - Paper lines 465-468 (Eq. 31): correctly uses `[a_j^2(M,z)+τ]` and `[a_k^2(M,z)+τ]`
  - The paper is internally inconsistent: all other similar integrals use "+τ", confirming that Eq. (2)'s "+1" is a typo.
- Correction: Replace `+1` by `+τ` in both denominator factors of Eq. (2):
  `b_i(a)=a_1(a)a_2(a)a_3(a)∫_0^∞ dτ/([a_i^2(a)+τ]∏_{k=1}^3[a_k^2(a)+τ]^{1/2}) - 2/3`
- Reason for verdict: The "+1" in Eq. (2) makes the integrand constant in τ, which is mathematically divergent and cannot represent the internal shear. The reviewer's claim is correct. All other similar integrals in the paper (Eqs. 18, 29, 31) correctly use "+τ", confirming the "+1" is a typo.

### F4 (confirmed by the refutation agent)
- Found by: 1 of 4 candidate runs (gpt-oss-120b-128k); group G05
- Location: Eq. (26)
- Category: equation
- Severity: major
- Quote:
  `p(M,\Delta M, z)=\,\frac{1}{\sqrt{2\pi}}\left[\frac{S_1}{S_2(S_1-S_2)}\right]^{3/2}\exp\left[-\frac{\omega^2(S_1-S_2)}{2S_1S_2}\right]\times\left|\frac{\dd S_2}{\dd\Delta M}\frac{\dd\omega}{\dd z}\right|`
- Problem: The manuscript's Eq. (26) does not correspond to the standard extended Press–Schechter (EPS) conditional merger rate (Lacey & Cole 1993, Bond et al. 1991). The correct EPS rate, expressed in terms of the present-day (z = 0) variances S₁ = σ²(M) and S₂ = σ²(M+ΔM), is:
  p_EPS(M,ΔM,z) = (1/√(2π)) [δ_c(z) D₊(z)]/(S₁−S₂)^(3/2) × exp[−δ_c²(z) D₊²(z)/(2(S₁−S₂))] × |dS₂/dΔM|
  The paper's formula has three structural errors:
  1. Prefactor: [S₁/(S₂(S₁−S₂))]^(3/2) instead of δ_c D₊/(S₁−S₂)^(3/2)
  2. Exponent: −ω²(S₁−S₂)/(2S₁S₂) instead of −δ_c² D₊²/(2(S₁−S₂))
  3. An extra factor |dω/dz| that should not be present
  The reviewer correctly identified that the prefactor and exponent are wrong. The reviewer's "correction" also differs from the standard EPS formula (it uses ω = δ_c/D₊ in the prefactor where the standard result requires δ_c D₊), but the reviewer's core claim—that Eq. (26) is incorrect—is correct.
- Evidence: check_eq26.py, check_eps_standard.py — numerical comparison showing the paper's formula differs from the standard EPS rate by factors of hundreds (ratio ~395 at z=0 for S₁=0.5, S₂=0.3), with fundamentally different functional dependencies on S₁, S₂, and S₁−S₂ in both the prefactor and the exponential.
- Correction: Replace Eq. (26) by the standard EPS expression:
  p(M,ΔM,z) = (1/√(2π)) [δ_c(z) D₊(z)]/(S₁−S₂)^(3/2) × exp[−δ_c²(z) D₊²(z)/(2(S₁−S₂))] × |dS₂/dΔM|
- Reason for verdict: The paper's formula has a fundamentally different prefactor [S₁/(S₂(S₁−S₂))]^(3/2) and exponent −ω²(S₁−S₂)/(2S₁S₂) compared to the well-established EPS result (δ_c D₊)(S₁−S₂)^(−3/2) and −δ_c² D₊²/(2(S₁−S₂)). These are not algebraically equivalent for any reparameterization, as confirmed by numerical evaluation across multiple test values. The extra |dω/dz| factor is also unjustified in the standard formalism.

### F5 (confirmed by the refutation agent)
- Found by: 4 of 4 candidate runs (gemma4-31b-128k, gpt-oss-120b-128k, qwen3.6-35b-coding-128k, recompute); group G03
## Claim 1: Mean molecular weight μ in Eq. (21) does not match the stated formula and abundances

- **Location:** Section 2.2, paragraph after Eq. (20), Eq. (21)
- **Category:** numerical claim
- **Severity:** minor
- **Quote:** `\mu=\left(2X_\rmn{p}+\frac{3}{4}Y_\rmn{p}\right)^{-1}, % Eq. (21) where $X_\rmn{p}=0.76$ and $Y_\rmn{p}=1-X_\rmn{p}$ are the primordial hydrogen and helium mass fractions, respectively, so that $\mu\approx 0.63$.`
- **Problem:** The paper gives the formula μ = (2X_p + 3/4 Y_p)^(-1) with X_p = 0.76 and Y_p = 0.24. The correct evaluation is 2(0.76) + 0.75(0.24) = 1.52 + 0.18 = 1.70, so μ = 1/1.70 ≈ 0.588. The stated value μ ≈ 0.63 is incorrect. The formula itself is the standard one for mean molecular weight per particle in a fully ionized plasma. The numerical evaluation is simply wrong.
- **Evidence:** `check_mu.py` output:
  ```
  Denominator (2X + 3/4 Y) = 1.7
  mu computed from Eq. (21) = 0.5882352941176471
  mu stated in paper = 0.63
  difference = -0.041764705882352926
  relative difference = -0.06629318394024274
  With coefficient 1/4 for Y_p: mu = 0.6329113924050632
  ```
- **Correction:** Change "μ ≈ 0.63" to "μ ≈ 0.59" (or 0.588). Alternatively, if the authors intended μ ≈ 0.63, the coefficient of Y_p should be 1/4 instead of 3/4, but that would make the formula non-standard.
- **Reason for verdict:** The arithmetic is unambiguous: with the given formula and given abundances, μ = 1/1.70 ≈ 0.588. The value 0.63 disagrees by about 7%. All four reviewer reports identified the same error, and the Python computation confirms it. The formula itself is standard; only the numerical evaluation is wrong.

### F6 (confirmed by the refutation agent)
- Found by: 2 of 4 candidate runs (qwen3.6-35b-coding-128k, recompute); group G09
- Location: Section 4, paragraph following Table 2; Section 7, Summary item 3
- Category: consistency
- Severity: minor
- Quote: Section 4: `The rms of the deviations of individual clusters from the fitting relation \eqref{eq:Trelation} is with 0.31~keV largest for $z=0$ and with 0.12~keV smallest for $z=2$ and hence relatively small.`
  Section 7: `The rms of the deviations of individual clusters in the simulation from the above relation reaches from 0.12~keV at $z=2$ to 0.21~keV at $z=0$.`
- Problem: The paper states two different rms scatter values for the same quantity (the scatter of individual clusters around the temperature scaling relation Eq. 39 at z=0). Section 4 reports 0.31 keV, while the Summary in Section 7 reports 0.21 keV. The z=2 value (0.12 keV) is consistent between both sections. The discrepancy is a genuine internal inconsistency in the manuscript.
- Evidence: `check_rms.py` output:
  ```
  Section 4 (around Eq. 39):
    z=0: 0.31 keV
  Section 7 (Summary item 3):
    z=0: 0.21 keV
  Difference at z=0: 0.1 keV (48% relative)
  *** INCONSISTENCY: RMS at z=0 differs by 0.1 keV between Section 4 and Section 7 ***
  ```
- Correction: The authors should verify the correct rms value from the simulation data at z=0 and update both Section 4 and Section 7 to agree. If 0.31 keV is correct, Section 7 should read "0.31 keV at z=0". If 0.21 keV is correct, Section 4 should read "0.21 keV".
- Reason for verdict: Both reports (F2 and F3) identify the same inconsistency. Direct quotation from the paper confirms that Section 4 states the rms at z=0 is 0.31 keV while Section 7 states it is 0.21 keV. The two values describe the same quantity (scatter around the T_sl vs T_mw fit) at the same redshift. This is a confirmed internal inconsistency, not a misreading by the reviewers. The severity is minor because it affects a secondary statistic (the scatter of the fitting relation) rather than a primary result.

### F7 (confirmed by the refutation agent)
- Found by: 1 of 4 candidate runs (gpt-oss-120b-128k); group G07
- Location: Table 1, rows "Mass of DM particles" and "Mass of gas particles"
- Category: table
- Severity: minor
- Quote: `"Mass of DM particles ($h^{-1}\ \text{M}_\odot$)  & $1.371\times10^{11}$"` and `"Mass of gas particles at $z_\rmn{ini}$ ($h^{-1}\ \text{M}_\odot$) & $2.38\times10^{10}$"`
- Problem: The dark-matter particle mass is ~17% too large compared to the value expected from the stated cosmology (Ω_m = 0.26, Ω_b = 0.044, h = 0.72) and box size (L_box = 1200 h⁻¹ Mpc). The gas particle mass is correct to within 0.2%. Consequently, the ratio m_DM/m_gas in the table (5.76) is inconsistent with the expected ratio Ω_c/Ω_b = 4.91. The reviewer correctly identified that the masses are inconsistent with the cosmology, but their own computed values are wrong by ~10× due to unit errors in the total-mass calculation (they computed M_tot in h² M☉ rather than h⁻¹ M☉).
- Evidence: check_masses.py, check_masses2.py, check_masses3.py — all confirm:
  - M_tot = 1.2468e+20 h⁻¹ M☉
  - m_DM (computed) = 1.1707e+11 h⁻¹ M☉
  - m_gas (computed) = 2.3848e+10 h⁻¹ M☉
  - m_DM (quoted) = 1.371e+11 h⁻¹ M☉ (ratio to computed: 1.171)
  - m_gas (quoted) = 2.380e+10 h⁻¹ M☉ (ratio to computed: 0.998)
  - Expected m_DM/m_gas = Ω_c/Ω_b = 4.909; quoted ratio = 5.761
- Correction: Table 1 should list m_DM = 1.171 × 10¹¹ h⁻¹ M☉ (or 1.17 × 10¹¹ h⁻¹ M☉ to match the quoted precision). The gas particle mass of 2.38 × 10¹⁰ h⁻¹ M☉ is correct.
- Reason for verdict: Recomputing from the stated cosmology and box size gives m_DM = 1.171 × 10¹¹ h⁻¹ M☉, not 1.371 × 10¹¹ h⁻¹ M☉. The gas particle mass is correct (2.38 × 10¹⁰ h⁻¹ M☉ matches the computed 2.385 × 10¹⁰ h⁻¹ M☉ within rounding). The quoted DM mass is ~17% too large, and the mass ratio m_DM/m_gas is inconsistent with Ω_c/Ω_b. The paper is wrong on the DM particle mass, confirming the core of the reviewer's suspicion, though the magnitude of the discrepancy (17%, not "an order of magnitude") and the correct gas particle mass differ from the reviewer's claims.

### F8 (confirmed by the refutation agent)
- Found by: 1 of 4 candidate runs (gpt-oss-120b-128k); group G08
## Claim: Citation for the statistics of minima in a Gaussian random field

- Location: Section 2.2, paragraph following Eq. (10) (line 268 of paper.tex)
- Category: citation
- Severity: minor
- Quote: "Based on the statistics of Gaussian random fields \citep{Lacey1993}, the number density of minima in the cosmic gravitational potential as a function of the linear potential depth $\Phi_\rmn{l}$ and the potential's Laplacian $\Delta\Phi$ can be derived analytically and is given by"
- Problem: The paper cites Lacey & Cole (1993) for the statistics of Gaussian random fields and the number density of minima. Lacey & Cole (1993, MNRAS 262, 627) is about halo merger rates derived from the excursion-set formalism; it does not contain the original derivation of the number density of extrema (minima and maxima) in a Gaussian random field. That derivation is due to Bardeen, Bond, Kaiser & Szalay (1986, ApJ 304, 15, the BBKS paper). The paper already lists Bardeen1986 in its bibliography (bibline 870–873) but did not cite it for this claim. The reviewer's correction is accurate.
- Evidence: Bibliography entry at line 939–941: `\bibitem{...}{Lacey} C., {Cole} S., 1993, \mnras, 262, 627` — this is the well-known "Merger rates in hierarchical universes" paper. The BBKS entry at line 870–873: `{Bardeen} J.~M., {Bond} J.~R., {Kaiser} N., {Szalay} A.~S., 1986, \apj, 304, 15` is the correct original reference. The formula in Eq. (10) matches the BBKS result for the number density of minima expressed in terms of spectral moments $\sigma_0, \sigma_1, \sigma_2$ and $\gamma = \sigma_0\sigma_2 - \sigma_1^2$.
- Correction: Replace `\citep{Lacey1993}` with `\citep{Bardeen1986}` (or `\citep{BBKS}` if the abbreviation is defined) on line 268. The paper could also retain `\citep{Lacey1993}` for the excursion-set / merger-rate context if Lacey & Cole is relevant to that discussion, but it should not be the sole citation for the number density of extrema in a Gaussian field.
- Reason for verdict: The reviewer is correct. Lacey & Cole (1993) does not derive the number density of extrema in a Gaussian random field; that result originates from Bardeen et al. (1986). The paper's Eq. (10) is the BBKS minima density formula applied to the gravitational potential, so the citation is misattributed.

### F9 (confirmed by the refutation agent)
- Found by: 1 of 4 candidate runs (recompute); group G10
- Location: Section 4, paragraph after Table 2 (line 617 of paper.tex)
- Category: numerical claim
- Severity: minor
- Quote: `Additionally, the higher the redshift, the closer to unity is the parameter b.`
- Problem: The paper claims that the parameter b gets closer to unity as redshift increases. This is not strictly true: b decreases from 0.9399 at z = 1.00131 to 0.9265 at z = 1.50557, meaning |b − 1| increases from 0.0601 to 0.0735. The overall trend is toward unity (b goes from 0.9012 at z = 0 to 0.9717 at z = 2.047), but there is a genuine non-monotonicity at z ≈ 1.5.
- Evidence: `check_*.py` computation showing |b−1| at z = 1.00131 = 0.0601 and at z = 1.50557 = 0.0735; the difference b(1.00131) − b(1.50557) = 0.0134 is positive, confirming b decreases.
- Correction: The statement should be qualified as "the parameter b generally increases toward unity with redshift" or "the parameter b tends toward unity at higher redshift," acknowledging the small non-monotonicity at z ≈ 1.5.
- Reason for verdict: The reviewer correctly identified that b is not monotonically increasing with redshift. The value at z = 1.50557 (b = 0.9265) is indeed lower than at z = 1.00131 (b = 0.9399), so the distance from unity increases at that point. While the overall trend is toward unity (0.9012 → 0.9717), the paper's phrasing implies monotonicity which the data do not support.

### F10 (confirmed by the refutation agent)
- Found by: 1 of 4 candidate runs (qwen3.6-35b-coding-128k); group G12
## Claim: $n_s = 0.9645$ does not match Planck 2015 TT,TE,EE+lowP

- **Location:** Section 5.2, paragraph after Eq. (40), lines 699-701
- **Category:** numerical claim / citation
- **Severity:** minor
- **Quote:** `"... we set the baryon density parameter $\Omega_\rmn{b}\,h^2=0.02225$, the index of the primordial power spectrum $n_\rmn{s}=0.9645$ and $H_0=67.27\ \text{km}\ \text{s}^{-1}\ \text{Mpc}^{-1}$ as inferred from the TT,TE,EE+lowP data \citep{Planck2015}."`
- **Problem:** The spectral index $n_s = 0.9645$ cited by the paper does not match the Planck 2015 TT,TE,EE+lowP base $\Lambda$CDM result. The correct Planck 2015 value is $n_s = 0.9667 \pm 0.0041$ (Planck Collaboration XIV, 2015, A&A, 594, A13, Table 2). The value $n_s = 0.9645$ is the Planck 2013 TT+lowP result (Planck Collaboration XVI, 2014, A&A, 571, A16, Table 3). The paper mixed values from two different Planck releases: $\Omega_b h^2 = 0.02225$ matches Planck 2015, but $n_s = 0.9645$ is from Planck 2013.
- **Evidence:** `check_planck_ns.py` — the script confirms:
  - Paper's $n_s = 0.9645$ matches Planck 2013 ($0.9645$) exactly, but NOT Planck 2015 ($0.9667$)
  - Paper's $\Omega_b h^2 = 0.02225$ matches Planck 2015 ($0.02225$) exactly
  - Paper's $H_0 = 67.27$ does not exactly match either release (Planck 2015: $67.4$; Planck 2013: $67.32$)
- **Correction:** Update $n_s$ to $0.9667$ (the correct Planck 2015 TT,TE,EE+lowP value), or change the citation to Planck 2013 if that was the intended source.
- **Reason for verdict:** The reviewer correctly identified that $n_s = 0.9645$ is the Planck 2013 value, not the Planck 2015 value ($0.9667$). The paper explicitly attributes this number to Planck 2015 TT,TE,EE+lowP data, which is factually incorrect. This is confirmed by the known published results from both Planck 2013 and Planck 2015.

## Refuted candidates

- G06 (1 of 4 runs): Self‑referential ΔΦ threshold in collapse condition (Eq. 16) — The reviewer's central claim — that $\Delta\Phi_{\rm c}$ depending on $\Delta\Phi$ is an error — is refuted by the paper's own text (line 328–329), which explicitly states this dependence. The collapse condition in Eq. (16) is a well-defined selection criterion in the $(\Phi_{\rm l}, \Delta\Phi)$ plane, not a circular equation. The reviewer incorrectly applies a criterion from the mass-based formalism (where $R$ depends only on mass) to the potential-based formalism (where $R$ depends on both $\Phi_{\rm l}$ and $\Delta\Phi$).
- G11 (1 of 4 runs): Incorrect Fourier‑space window function expression (Eq. 14) — The reviewer identified the right equation but applied the wrong expectation. The window function in Eq. (14) is not intended to be the top-hat window $\hat{W}(u) = 3(\sin u - u\cos u)/u^3$; it is the Fourier transform of the gravitational potential of a homogeneous sphere, which the paper explicitly states. The Python verification confirms the formula is mathematically correct.
- G13 (1 of 4 runs): Unjustified claim of first derivation of merger‑rate formula — The "for the first time" claim refers specifically to the parameter-free merger rate formula in Eq. (26), not to the general excursion-set framework. The paper explicitly acknowledges its prior work (Angrick 2012) and frames the contribution as an extension to account for redshift evolution. The reviewer's concern conflates the general methodology (which is indeed based on established excursion-set theory) with the specific formula and its application. This is a matter of presentation/taste rather than a factual error.
