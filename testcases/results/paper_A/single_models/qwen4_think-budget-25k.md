# Review of paper_A.tex

## Run information
- Model: Qwen3.6-35B-A3B-Mixed
- Web search used: no
- Code execution used: no
- Parts not checked or only partly checked: figure images themselves unavailable; citation verification limited to internal consistency and known literature (no external lookup).
- Assumptions: Standard aperture-mass formalism and Fourier conventions.

## Findings

### F1
- Location: Eq. (10)
- Category: equation
- Severity: major
- Confidence: high
- Quote: `U(\vartheta) &=& \frac{(\ell+2)^2}{\pi\theta^2} \left(1-\frac{\vartheta^2}{\theta^2}\right)^\ell\left(\frac{1}{\ell+1}-\frac{\vartheta^2}{\theta^2}\right)\ \mathcal{H}(\theta-\vartheta),`
- Problem: The factor $\frac{1}{\ell+1}$ violates the compensation condition Eq. (4) and is inconsistent with the $Q$ function given in the same equation. The correct value is $\frac{1}{\ell+2}$.
- Evidence: By hand derivation, evaluating the integral $\int_0^1 s(1-s^2)^\ell(a-s^2)ds$ yields $\frac{1}{2(\ell+1)^2(\ell+2)}$ for $a=1/(\ell+1)$, which is non-zero, violating Eq. (4). Using $a=1/(\ell+2)$ makes the integral zero. Additionally, deriving $Q$ from $U$ via Eq. (3) with $a=1/(\ell+2)$ perfectly reproduces the $Q$ prefactor given in the manuscript: $(1+\ell)(2+\ell) = (\ell+1)(\ell+2)$.
- Correction: Change `\frac{1}{\ell+1}` to `\frac{1}{\\ell+2}` in Eq. (10).

### F2
- Location: Section 4.3, paragraph 2
- Category: consistency
- Severity: minor
- Confidence: high
- Quote: `The label \textbf{S98} corresponds to the filters in to equation \eqref{eq:sch} taking $\ell = 3$`
- Problem: The text claims $\ell=3$ for the S98 filter used in Figure 1, but the caption for Figure 1 states that $\ell=2$ was used.
- Evidence: Text vs Figure 1 caption comparison.
- Correction: Harmonize the value of $\ell$ used for the S98 filter in Figure 1.

### F3
- Location: Abstract
- Category: consistency
- Severity: minor
- Confidence: high
- Quote: `demonstrating speed-up factors of $\sim 5 - 1200$ for aperture radii in the range $2$ to $128$ pixels`
- Problem: The abstract claims a maximum aperture radius of 128 pixels, but the text in Section 5.1 explicitly considers a maximum of 64 pixels.
- Evidence: Abstract vs Section 5.1 text.
- Correction: Change "128" to "64" in the abstract.

### F4
- Location: Section 4.1, paragraph 3
- Category: numerical claim
- Severity: minor
- Confidence: high
- Quote: `Note that the $Q(\vartheta)$ filter function described in equation \eqref{eq:mexhat} shows a peak at $\vartheta = 2\theta$`
- Problem: The text claims the peak is at $\vartheta = 2\theta$, but using the stated $b=1/2$, the peak is at $\sqrt{2}\theta \approx 1.414\theta$.
- Evidence: Maximizing $f(\vartheta) \propto \vartheta^2 \exp(-\vartheta^2/2\theta^2)$ yields $\vartheta = \sqrt{2}\theta$.
- Correction: Change "$\vartheta = 2\theta$" to "$\vartheta = \sqrt{2}\theta$".

### F5
- Location: Section 5.2, paragraph 1
- Category: numerical claim
- Severity: minor
- Confidence: high
- Quote: `compute statistics on a field of $3.95 \times 3.95$ deg$^2$, which is a scale-up of $\sim 60$ in area`
- Problem: The area of the field is $15.6$ deg$^2$, which is a factor of 31 relative to $0.5$ deg$^2$, not 60.
- Evidence: $15.6025 / 0.5 = 31.2$.
- Correction: Change "60" to "30" or "31".

### F6
- Location: Section 2.1, paragraph 2
- Category: prior work
- Severity: minor
- Confidence: medium
- Quote: `as we derive here for the first time, is related to $U(|\bx|)$ by:`
- Problem: The relationship between $Q$ and $U$ (Eq. 3) is a standard result in weak lensing literature and was not first derived in this paper.
- Evidence: The relation is standard and appears in earlier works such as Schneider et al. 1998.
- Correction: Remove the claim of novelty.

## Checked and found correct
- Eq. (1)-(4): Standard definitions and relations, correctly formulated.
- Eq. (5)-(6): Variance formula, consistent with standard conventions.
- Eq. (7)-(9): Wavelet transform definition, correctly stated.
- Eq. (11): JBJ04 filter functions, correctly stated.
- Eq. (12)-(15): Starlet filter functions, verified by hand calculation to be compactly supported and compensated within $2\theta$.
- Section 5.1: Complexity claims for brute-force and starlet algorithms are correct.
- Section 5.2: Galaxy counts and pixel counts for Euclid exposure are correctly calculated.
- Citations: All cited works appear in the reference list.

## Summary
The paper contains a major typo in the definition of the S98 filter function in Eq. (10), where the factor $1/(\ell+1)$ should be $1/(\ell+2)$ to satisfy the compensation condition. Several minor inconsistencies exist between the text and figure captions, as well as in quantitative claims regarding the aperture mass filter peak and field area scaling. The claim of novelty for the $Q$-$U$ relation is unfounded.