# Recomputation review of paper.tex

## Run information
- Model: qwen3.6:35b-coding-128k
- Scripts written:
  - `check_mu.py` — verifies mean molecular weight from Eq. (21)
  - `check_confidence.py` — verifies confidence interval thresholds from Eq. (48)
  - `check_rms.py` — checks RMS discrepancy between Section 4 and Section 7
  - `check_cosmology.py` — checks Table 1 particle masses against cosmology
  - `check_table2.py` — checks Table 2 fitting parameters for internal consistency
  - `check_baryon.py` — checks baryon fraction consistency
- Parts not checked:
  - The complex integrals in the theoretical model (Eqs. 1–31): these require solving coupled ODEs and numerical integrations that would need the authors' code to reproduce.
  - The merger model integrals (Eqs. 23–31): same reason.
  - The Vikhlinin2009 sample data: not available in the paper.
  - The C-statistic minimization results (best-fitting Ω_m and σ_8): require the full fitting code.
  - Figure data points: figures are not available to re-extract.
- Assumptions:
  - Standard cosmological constants used: ρ_crit,0 = 2.775 × 10^11 h^2 M_sun/Mpc^3, G = 6.674 × 10^−11 m^3 kg^−1 s^−2.
  - The χ² distribution with p = 2 degrees of freedom has CDF F(t) = 1 − exp(−t/2).
  - The "h^{-1} M_⊙" notation in Table 1 means the numerical value is the mass in units of h^−1 M_⊙.

## Findings

### F1
- Location: Section 2.2, paragraph after Eq. (20)
- Category: equation
- Severity: major
- Confidence: high
- Quote: `μ = (2X_p + 3/4 Y_p)^{-1}, where X_p = 0.76 and Y_p = 1 - X_p are the primordial hydrogen and helium mass fractions, respectively, so that μ ≈ 0.63.`
- Problem: The stated formula with the stated abundances gives μ = 0.5882, not 0.63. The paper explicitly gives X_p = 0.76, Y_p = 0.24, and the formula μ = (2X_p + 3/4 Y_p)^{-1}. Computing: 2(0.76) + 3/4(0.24) = 1.52 + 0.18 = 1.70, so μ = 1/1.70 = 0.5882. The value 0.63 disagrees by 6.6% (absolute difference 0.042). If the intended value is 0.63, the coefficient of Y_p should be approximately 0.28 (close to 1/4) rather than 3/4.
- Evidence: `check_mu.py` output:
  ```
  2*X_p + 3/4*Y_p = 1.7
  mu computed from Eq. (21) = 0.588235
  mu stated in paper        = 0.63
  difference                 = -0.041765
  relative difference        = -6.63%
  With coefficient 1/4: mu = 0.6329
  ```
- Correction: Either the formula should be μ = (2X_p + 1/4 Y_p)^{-1} (giving μ ≈ 0.633 ≈ 0.63), or the stated value should be μ ≈ 0.59.

### F2
- Location: Section 5.2, around Eq. (48)
- Category: equation
- Severity: major
- Confidence: high
- Quote: `For 68 per cent confidence and p=2, it follows that t=2.3, while for 95 per cent confidence, t=4.605.`
- Problem: For a χ² distribution with p = 2 degrees of freedom, the threshold for 95% confidence is t = 5.991, not 4.605. The value 4.605 corresponds to 90% confidence (F(4.605) = 0.9000). The 68% confidence value t = 2.3 is approximately correct (exact: 2.279).
- Evidence: `check_confidence.py` output:
  ```
  Confidence level 95%: t = 5.9915
  Paper's t=4.605 corresponds to 90.00% confidence (should be 95%)
  Correct t for 95% confidence (p=2): 5.9915
  Paper says: 4.605
  Discrepancy: 1.3865
  For comparison, t for 90% confidence (p=2): 4.6052
  ```
- Correction: t should be 5.991 for 95% confidence (or the text should say "90 per cent confidence" if 4.605 was intentional).

### F3
- Location: Section 4 (around Eq. 39) and Section 7 (Summary point 3)
- Category: consistency
- Severity: minor
- Confidence: high
- Quote: Section 4: `The rms of the deviations of individual clusters from the fitting relation (39) is with 0.31 keV largest for z=0`
  Section 7: `The rms of the deviations of individual clusters in the simulation from the above relation reaches from 0.12 keV at z=2 to 0.21 keV at z=0.`
- Problem: The rms of the deviations from the temperature relation fit at z = 0 is stated as 0.31 keV in Section 4 but as 0.21 keV in Section 7. Both describe the same quantity (the scatter of individual clusters around the T_sl vs T_mw fit at z ≈ 0). The difference is 0.1 keV (32% relative), which is significant compared to the quoted precision (3 decimal places in Table 2).
- Evidence: `check_rms.py` output:
  ```
  z=0: Section 4 says 0.31 keV, Section 7 says 0.21 keV
  Difference at z=0: 0.1 keV (32% relative)
  *** INCONSISTENCY: RMS at z=0 differs by 0.1 keV between Section 4 and Section 7 ***
  ```
- Correction: One of the two values (0.31 or 0.21 keV at z=0) is incorrect.

### F4
- Location: Section 4, paragraph after Table 2
- Category: numerical claim
- Severity: minor
- Confidence: medium
- Quote: `Additionally, the higher the redshift, the closer to unity is the parameter b.`
- Problem: The parameter b is not strictly monotonically increasing with redshift. At z = 1.50557, b = 0.9265, which is lower than at z = 1.00131 (b = 0.9399). The overall trend is increasing, but the claim of monotonicity is not satisfied.
- Evidence: `check_table2.py` output:
  ```
  b(1.50557) = 0.9265 < b(1.00131) = 0.9399 (DECREASED!)
  ```
- Correction: The claim should be qualified as "generally increasing" or the text should note the non-monotonicity at z ≈ 1.5.

## Checked and found correct
- Table 1: Ω_m + Ω_Λ = 1.000 (flat universe) — `check_cosmology.py`
- Table 1: z_ini = 60 is a valid initial redshift for IC generation — no issue
- Table 1: N_part = 2 × 960³ = 1.769 × 10⁹ — arithmetic is correct
- Table 2: All T_0 values for z > 0 are within ~3% of 3 keV, consistent with the claim "very close to 3 keV" — `check_table2.py`
- Table 2: Parameter errors increase with redshift, consistent with expectations — `check_table2.py`
- Eq. (41): C statistic definition C = 2(N − Σ ln n_i) — standard form, no issue
- Eq. (27): Sound-crossing time integral form — correct in structure
- Table 1: Box length L_box = 1200 h⁻¹ Mpc, consistent with 1.2 h⁻¹ Gpc stated in text — `check_cosmology.py`
- The 68% confidence threshold t = 2.3 is approximately correct (exact: 2.279) — `check_confidence.py`
- The baryon fraction f_b = Ω_b/Ω_m = 0.1692 is consistent with the stated cosmology — `check_baryon.py`
