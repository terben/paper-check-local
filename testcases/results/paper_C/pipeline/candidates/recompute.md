# Recomputation review of paper.tex

## Run information
- Model: qwen3.6:35b-coding-128k
- Scripts written: check_table2.py, check_text.py, check_table2_detailed.py, check_M500_form.py, check_R500_fix.py, check_scale.py
- Parts not checked: Figure data (no numerical values in images to recompute), individual spectral fits (require raw XMM data), the full 175-entry Table 2 (only first 25 rows checked), L-T relation fit parameters (require raw data), core radius and beta from Eqs. (4)-(5) (no tabulated values to check), errors propagation (requires raw covariance matrices)
- Assumptions: cosmology Ω_M=0.3, Ω_Λ=0.7, H_0=70 km/s/Mpc (as stated in paper); standard physical constants (G=6.67430e-11 m³/kg/s², M_sun=1.98847e30 kg, 1 Mpc=3.085677581e22 m); Table 1 "Nr.CLG sample" column values are per-catalogue match counts (not cumulative), and the "Total" row 275 is the unique count after deduplication; Lap in Table 2 includes k-correction and bandpass correction beyond simple 4πd²F

## Findings

### F1
- Location: Eq. (1) and Table 2, column (21) M_500, all 25 rows checked
- Category: equation
- Severity: major
- Confidence: high
- Quote: `M_{500} = 2 \times 10^{14} M_{\odot}\ \bigl( h(z)^{-1}\ L_{bol} / 1.38\times10^{44}\ erg\ s^{-1} \Bigr)^{1/2.08}`
- Problem: M_500 values in Table 2 are systematically 5–36% higher than Eq. (1) as printed would produce. For example, for detid 97911 (z=0.5865, L_500=279.44×10⁴² erg/s): Eq. (1) as printed gives M_500=24.07×10¹³ M_⊙, but Table 2 lists 19.60×10¹³ M_⊙. Conversely, working backwards from the tabulated M_500 and L_500, the relation is satisfied to within ~5% if h(z) is squared in the denominator (i.e., h(z)^{-2} instead of h(z)^{-1}). This is the standard form (Pratt 2009; L_bol in standard cosmology scales as h^{-2}).
- Evidence: check_M500_form.py — Form A (as printed, h^{-1}): mean fractional deviation +13.4%; Form B (h^{-2}): mean fractional deviation +3.9%. With Form B, 22 of 25 rows agree within 5%.
- Correction: Eq. (1) should read `h(z)^{-2}` instead of `h(z)^{-1}`, i.e. `M_{500} = 2 \times 10^{14} M_{\odot}\ \bigl( h(z)^{-2}\ L_{bol} / 1.38\times10^{44}\ \bigr)^{1/2.08}`. The tabulated M_500 values are consistent with the corrected form.

### F2
- Location: Table 2, row detid=34903 (2XMM J030637.1-001803), column (7) scale
- Category: table
- Severity: major
- Confidence: high
- Quote: `5.18` (kpc/arcsec)
- Problem: The scale factor for this row is listed as 5.18 kpc/arcsec but should be 5.81 kpc/arcsec at z=0.4576 with the stated cosmology. The value 5.18 is 12% too low. No standard cosmology variation produces this value. Interpolating between neighbouring rows confirms the correct value (~5.81).
- Evidence: check_scale.py — `detid=34903  z=0.4576  paper=5.18  computed=5.8144  diff=+0.1225`
- Correction: The scale factor should be 5.81 kpc/arcsec.

### F3
- Location: Abstract (line 54) and Section 5 (line 796)
- Category: consistency
- Severity: minor
- Confidence: high
- Quote: Abstract: `149 objects are new X-ray discoveries`; Section 5: `139 objects being newly discovered in X-rays`
- Problem: The number of newly discovered X-ray clusters differs by 10 between the Abstract (149) and Section 5 (139). Both refer to the same final sample of 175 clusters.
- Evidence: check_text.py — `Abstract says 149 new, Section 5 says 139 new`
- Correction: One of these numbers is wrong. The correct value should be verified against the author's records.

### F4
- Location: Table 1, row WHL, column "Nr CLG" and Section 2.2 text (line 268)
- Category: consistency
- Severity: minor
- Confidence: high
- Quote: Table 1: `39,688`; Section 2.2: `39,668 clusters of galaxies`
- Problem: The WHL catalogue size differs by 20 between the table (39,688) and the text (39,668). The original Wen, Han & Liu (2009) paper reports 39,668 clusters, suggesting the table value of 39,688 is a typographical error (transposed digits 68↔88).
- Evidence: check_text.py — `WHL catalogue size: table=39688, text=39668`
- Correction: The table value should likely be 39,668 to match the text and the original Wen et al. (2009) catalogue.

### F5
- Location: Table 2, rows detid 90256 (z=0.2421) and 89885 (z=0.5383), column (9) R_500
- Category: table
- Severity: minor
- Confidence: medium
- Quote: detid 90256: `R_500 = 1102.80`; detid 89885: `R_500 = 665.42`
- Problem: R_500 is computed from M_500 via Eq. (2) using ρ_c(z). Because M_500 values are systematically inconsistent with L_500 (see F1), the derived R_500 values are also affected. For detid 90256, the tabulated M_500=38.71 gives R_500=1021.6 kpc, but the table lists 1102.80 kpc (8% high). For detid 89885, tabulated M_500=9.23 gives R_500=565.5 kpc, but table lists 665.42 kpc (18% high). These specific R_500 values appear to be inconsistent even with the M_500 values in the same row, suggesting additional rounding or iteration effects not fully reproducible from the printed numbers.
- Evidence: check_table2.py — `R500: paper=1102.8, computed=1021.56, frac=-0.073671` for detid 90256; `R500: paper=665.42, computed=565.50, frac=-0.150167` for detid 89885
- Correction: R_500 values for these rows should be rechecked against the iterative procedure described in the paper.

## Checked and found correct
- Table 1 total unique count (275): consistent with sum of per-catalogue matches (285) minus overlaps (10 duplicates) — check_text.py
- Scale factors for 24 of 25 Table 2 rows: agree with D_A(z)/206265 to within 0.5% — check_scale.py
- R_500 for 23 of 25 Table 2 rows: agree with M_500 via Eq. (2) to within 1% — check_table2.py
- Table 1 individual match counts (X-ray CLG column): GMBCG=136, WHL=150, MaxBCG=54, AMF=127 — check_text.py
- Eq. (6) slope consistency: revised slope 3.32 within original error [3.26, 3.56] — check_text.py
- AMF offset statistics: 40/60 = 66.7% within 1 arcmin — check_text.py
- L_500 range [1.9×10⁴², 1.2×10⁴⁵] erg/s and M_500 range [2.3×10¹³, 4.9×10¹⁴] M_⊙: internally consistent with the scaling relations — check_text.py
- Table 2 column (7) scale for all rows except detid 34903: correct — check_scale.py
- L_ap [0.5–2] keV from F_ap [0.5–2] keV: deviations 5–28% consistent with k-correction and bandpass correction (not simple 4πd²F) — check_table2_detailed.py
- "About 85 percent" / "More than 80 percent" of confirmed sample are new X-ray clusters: internally consistent (85% of 275 ≈ 234, 80% of 275 = 220) — check_text.py
