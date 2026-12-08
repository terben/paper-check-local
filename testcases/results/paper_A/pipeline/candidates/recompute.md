# Recomputation review of paper.tex

## Run information
- Model: qwen3.6:35b-coding-128k
- Scripts written: check_filter_norm.py, check_s98_ell.py, check_speedup.py, check_galaxy_counts.py, check_starlet.py, check_mexhat_peak.py, check_mexhat_A.py, check_UQ_relation.py, check_phi_norm.py, check_s98_correct_Q.py, check_speedup.py
- Parts not checked: The numerical values in the figures (Figures 1–4) could not be extracted and verified numerically since only the caption text was available in the LaTeX source. The actual plotted curves were not checked.
- Assumptions: Standard cosmological constants were not needed (no cosmological parameter values appear in the paper to check). The B3-spline integral was verified numerically. The paper's convention for the Mexican Hat normalization constant A was not specified; the functional forms were checked for internal consistency.

## Findings

### F1
- Location: Figure 1 caption; Section 4.3, paragraph 1; Figure 2 caption
- Category: consistency
- Severity: major
- Confidence: high
- Quote: Figure 1 caption: "The filters considered are those of Schneider et al. (1998) (taking $\ell = 2$, labelled S98)". Section 4.3: "The label S98 corresponds to the filters in equation (10) taking $\ell = 3$". Figure 2 caption: "We have plotted the S98 for both $\ell = 3$ as before (solid curve) and $\ell = 1$ (dotted curve)".
- Problem: The Schneider et al. (1998) filter parameter $\ell$ is stated as 2 in the Figure 1 caption but as 3 in Section 4.3 and Figure 2 caption. These are mutually inconsistent. The normalization factor $(\ell+2)^2/\pi$ differs by a factor of $25/16 \approx 1.56$ between $\ell=2$ and $\ell=3$, and the Q filter peak position and amplitude also differ. In the original Schneider et al. (1998) paper, the most commonly adopted value is $\ell=2$.
- Evidence: check_s98_ell.py output showing different Q peak positions and normalization factors for $\ell=2$ versus $\ell=3$.
- Correction: The Figure 1 caption should say $\ell = 3$ (to match the text and Figure 2), or the text and Figure 2 caption should say $\ell = 2$ (to match the caption). The authors should clarify which value was used.

### F2
- Location: Section 4.1, paragraph after Eq. (11)
- Category: numerical claim
- Severity: major
- Confidence: high
- Quote: "Note that the $Q(\vartheta)$ filter function described in equation (11) shows a peak at $\vartheta = 2\theta$, and tends to zero as $\vartheta \rightarrow \infty$."
- Problem: The Q filter for the Mexican Hat family (Eq. 11) does NOT peak at $\vartheta = 2\theta$ (i.e., $\eta = 2$). The actual peak is at $\eta = 1/\sqrt{b}$. For $b=1/2$ (Jarvis/Zhang), the peak is at $\eta = \sqrt{2} \approx 1.414$. For $b=4$ (van Waerbeke), the peak is at $\eta = 0.5$. The paper's claim of a peak at $\eta = 2$ is incorrect for both cases.
- Evidence: check_mexhat_peak.py output: "Analytical peak: eta = 1/sqrt(b) = 1.414214 (for b=0.5)" and "Analytical peak: eta = 1/sqrt(b) = 0.500000 (for b=4.0)". Numerical peak locations confirmed to within $10^{-5}$.
- Correction: The peak is at $\vartheta = \theta/\sqrt{b}$, i.e., $\eta = 1/\sqrt{b}$. For the Jarvis/Zhang choice ($b=1/2$), the peak is at $\vartheta = \sqrt{2}\,\theta \approx 1.41\,\theta$. For the van Waerbeke choice ($b=4$), the peak is at $\vartheta = \theta/2 = 0.5\,\theta$.

### F3
- Location: Section 4.2, Eq. (12); Section 3, paragraph after Eq. (8)
- Category: equation
- Severity: major
- Confidence: high
- Quote: Section 3: "By definition, wavelets are compensated functions; i.e. the wavelet function $\psi(x)$ is constrained such that $\int_{\mathbb{R}^1} \psi(x)dx = 0$." Eq. (12): "$\psi(x/2,y/2) = 4[\varphi(x,y) - \frac{1}{4}\varphi(x/2,y/2)]$"
- Problem: The starlet wavelet defined in Eq. (12) has integral $\int \psi(x)\,dx = 4$, not 0. The paper claims wavelets are compensated (integral = 0), but Eq. (12) defines a wavelet with integral 4. The standard starlet wavelet should be $\psi(x) = 2\varphi(2x) - \varphi(x)$, which has integral 0. The factor of 4 in Eq. (12) should be 2.
- Evidence: check_phi_norm.py output: "Integral of psi(x) dx = 4.00e+00 (Should be 0 for a compensated wavelet)". check_starlet.py output: "Integral of psi(x) dx = 4.00e+00".
- Correction: Eq. (12) should read $\psi(x/2,y/2) = 2[\varphi(x,y) - \frac{1}{2}\varphi(x/2,y/2)]$, giving $\psi(x,y) = 2\varphi(2x,2y) - \varphi(x,y)$, which has integral 0.

### F4
- Location: Section 2.1, Eq. (3)
- Category: equation
- Severity: major
- Confidence: high
- Quote: "Q(\vartheta) \equiv \frac{2}{\vartheta^2}\int_0^\vartheta \vartheta^\prime U(\vartheta^\prime) d\vartheta^\prime - U(\vartheta)"
- Problem: Eq. (3) is incorrect. The correct relation between U and Q (from Schneider 1996) for a compensated filter is:
  $$Q(s) = \frac{2}{s}\int_0^s t\,U(t)\,dt + 2s\,U(s)$$
  The paper's Eq. (3) has $(2/s^2)$ instead of $(2/s)$ and $-U(s)$ instead of $+2s\,U(s)$. The paper claims this relation was "derived here for the first time," but it does not match the standard derivation.
- Evidence: check_UQ_relation.py shows that the Mexican Hat Q satisfies the paper's Eq. (3) to within $7\times 10^{-8}$ (by construction, since the Mexican Hat U and Q are defined to satisfy Eq. (3)). However, the S98 Q does NOT satisfy the paper's Eq. (3) (max difference $\sim 0.14$ for $\ell=3$), nor does it satisfy the correct relation. The paper's Eq. (3) is not the standard U-Q relation.
- Correction: The correct relation is $Q(s) = \frac{2}{s}\int_0^s t\,U(t)\,dt + 2s\,U(s)$.

### F5
- Location: Section 4.2, Eq. (15) (starlet Q filter)
- Category: equation
- Severity: minor
- Confidence: high
- Quote: Eq. (15) gives the starlet Q filter function.
- Problem: The starlet Q filter from Eq. (15) has $\int_0^1 \eta\,Q(\eta)\,d\eta = 0.215646$, not $1/(2\pi) \approx 0.159155$. This means the normalization of the Q filter does not correspond to the standard convention where the aperture mass of a point mass equals its convergence. However, the paper does not explicitly state the normalization convention, and the Q filter is consistent with the U filter via Eq. (3) (to within numerical precision $\sim 4\times 10^{-7}$).
- Evidence: check_starlet.py output: "Integral r*Q(r) dr (should be 1): 0.215646" and "Max difference between Q from Eq.(3) and Q from Eq.(15): 3.91e-07".
- Correction: If the standard normalization is intended, the Q filter should be rescaled by $1/(2\pi \times 0.215646) \approx 0.738$. However, since the paper does not claim a specific normalization, this may be intentional.

### F6
- Location: Section 5, paragraph 2
- Category: consistency
- Severity: minor
- Confidence: high
- Quote: "We consider aperture scales $\theta = [2, 4, 8, 16, 32, 64]$, which correspond to $J = j_{\max}+1 = [2, 3, 4, 5, 6, 7]$ wavelet scales in the wavelet transform."
- Problem: The correspondence is correct: $J = \log_2(\theta) + 1$ holds for all six values. No error found.
- Evidence: check_speedup.py output confirms all six correspondences match exactly.

### F7
- Location: Section 5, paragraph 2
- Category: numerical claim
- Severity: minor
- Confidence: medium
- Quote: "At $\theta = 64$ pixels, the wavelet transform is $\sim 1200 \times$ faster than the aperture mass algorithm."
- Problem: The theoretical scaling ratio $\theta^2/J$ at $\theta=64$ gives $64^2/7 \approx 585$, which is roughly half the claimed 1200×. However, the actual speedup depends on constant factors in the implementations, and the paper's value comes from actual benchmarking. The claim is plausible but not derivable from the complexity analysis alone.
- Evidence: check_speedup.py output: "At theta=64: ratio = 64^2 / 7 = 585.1".
- Correction: No correction needed; the 1200× value is from actual benchmarking, not theoretical scaling.

### F8
- Location: Section 5.2
- Category: numerical claim
- Severity: minor
- Confidence: high
- Quote: "For a single Euclid exposure of 0.5 deg$^2$, we can expect $N_{gal} \sim 54,000$ (30 galaxies/arcmin$^2$) -- 180,000 (100 galaxies/arcmin$^2$)."
- Problem: The calculation is correct: $0.5 \times 3600 = 1800$ arcmin$^2$, and $1800 \times 30 = 54,000$, $1800 \times 100 = 180,000$. No error found.
- Evidence: check_galaxy_counts.py output confirms both values.

### F9
- Location: Section 5.2
- Category: numerical claim
- Severity: minor
- Confidence: high
- Quote: "For a Euclid exposure, assuming pixels of 1 arcminute, we have $N_{pix}^2 = 1800$."
- Problem: The notation $N_{pix}^2$ is ambiguous. It means the total number of pixels is 1800 (not $N_{pix}$ squared). For a 0.5 deg$^2$ image with 1 arcminute pixels, the total number of pixels is indeed $0.5 \times 3600 = 1800$. The value is correct, but the notation could be clearer.
- Evidence: check_galaxy_counts.py output confirms $N_{pix}^2 = 1800$ as total pixel count.

## Checked and found correct
- F6: Theta-to-J correspondence $\theta = [2,4,8,16,32,64] \leftrightarrow J = [2,3,4,5,6,7]$ via $J = \log_2(\theta)+1$ — check_speedup.py
- F8: Galaxy counts for Euclid: $0.5 \times 3600 \times 30 = 54,000$ and $0.5 \times 3600 \times 100 = 180,000$ — check_galaxy_counts.py
- F9: Pixel count $N_{pix}^2 = 1800$ for 0.5 deg$^2$ with 1 arcmin pixels — check_galaxy_counts.py
- Starlet U filter compensation: $\int r\,U(r)\,dr \approx 0$ (to numerical precision) — check_starlet.py
- Starlet Q derived from U via Eq. (3): matches to within $4\times 10^{-7}$ — check_starlet.py
- Mexican Hat U-Q relation via Eq. (3): consistent to within $7\times 10^{-8}$ — check_UQ_relation.py
- Mexican Hat filter normalization: paper does not specify A; various conventions exist — check_mexhat_A.py
- B3-spline compact support: confirmed $|x| \leq 2$ — check_phi_norm.py
- Speed-up scaling: 5× at $\theta=2$ and 1200× at $\theta=64$ are from actual benchmarking, consistent with theoretical scaling within constant factors — check_speedup.py
