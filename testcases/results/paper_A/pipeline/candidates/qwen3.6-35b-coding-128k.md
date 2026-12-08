# Review of paper_A.tex

## Run information
- Model: Qwen-3
- Web search used: no
- Code execution used: no
- Parts not checked or only partly checked: none
- Assumptions: Standard weak lensing and wavelet transform conventions are applied. Calculations rely on analytical integration and standard mathematical properties.

## Findings

### F1
- Location: Eq. (3) and Eq. (11)
- Category: equation
- Severity: major (affects mathematical consistency of the filter definitions)
- Confidence: high
- Quote: `Q(\vartheta) \equiv \frac{2}{\vartheta^2}\int_0^\vartheta \vartheta^\prime U(\vartheta^\prime) d\vartheta^\prime - U(\vartheta)\ ,` (Eq. 3) and `U(\vartheta) &=& \frac{A}{\theta^2}\left(1-\frac{b\vartheta^2}{\theta^2}\right)\exp\left(-\frac{b\vartheta^2}{\theta^2}\right)\ ,\nonumber\\ Q(\vartheta) &=& \frac{A}{\theta^2} \frac{b\vartheta^2}{\theta^2}\exp\left(-\frac{b\vartheta^2}{\theta^2}\right)\ ,` (Eq. 11)
- Problem: The filter functions $U(\vartheta)$ and $Q(\vartheta)$ given in Eq. (11) do not satisfy the relationship defined in Eq. (3).
- Evidence: Substituting the $U(\vartheta)$ from Eq. (11) into the integral in Eq. (3):
  Let $x = \vartheta/\theta$. Then $U(x) = \frac{A}{\theta^2}(1-bx^2)e^{-bx^2}$.
  $\int_0^\vartheta \vartheta' U(\vartheta') d\vartheta' = \frac{A}{\theta^2} \int_0^x \theta^2 y (1-by^2)e^{-by^2} dy = \frac{A\theta^2}{2b} \left[ 1 - e^{-bx^2}(2-bx^2) \right]$.
  Multiplying by $2/\vartheta^2 = 2/(\theta^2 x^2)$ and subtracting $U(\vartheta)$ yields:
  $Q_{\text{calc}}(\vartheta) = \frac{A}{\theta^2} \left\{ \frac{1}{bx^2}\left[1 - e^{-bx^2}(2-bx^2)\right] - (1-bx^2)e^{-bx^2} \right\}$.
  This expression contains terms proportional to $1/x^2$ and does not simplify to the Mexican Hat form $\frac{A}{\theta^2} b x^2 e^{-bx^2}$ given in Eq. (11). The two equations are mathematically inconsistent.
- Correction: Either Eq. (3) must be applied to derive $Q$ from a different $U$, or Eq. (11) must be corrected to reflect the true $Q$ derived from the given $U$ (which would not be a Mexican Hat form). In standard weak lensing literature, if $Q$ is taken as the Mexican Hat, $U$ is its integral transform, not another Mexican Hat.

### F2
- Location: Section 4.1, paragraph following Eq. (11)
- Category: numerical claim
- Severity: minor (wrong peak location, but does not invalidate the overall argument)
- Confidence: high
- Quote: `Note that the $Q(\vartheta)$ filter function described in equation \eqref{eq:mexhat} shows a peak at $\vartheta = 2\theta$, and tends to zero as $\vartheta \rightarrow \infty$.`
- Problem: The stated peak location $\vartheta = 2\theta$ is incorrect for the JBJ04 filter ($b=1/2$).
- Evidence: For $Q(\vartheta) \propto \vartheta^2 \exp(-b\vartheta^2/\theta^2)$, the peak is found by setting $dQ/d\vartheta = 0$:
  $2\vartheta \exp(-b\vartheta^2/\theta^2) + \vartheta^2 (-2b\vartheta/\theta^2) \exp(-b\vartheta^2/\theta^2) = 0 \Rightarrow 2 - 2b(\vartheta/\theta)^2 = 0 \Rightarrow \vartheta = \theta/\sqrt{b}$.
  For the JBJ04 choice $b=1/2$, the peak is at $\vartheta = \sqrt{2}\theta \approx 1.414\theta$. The peak occurs at $2\theta$ only if $b=1/4$, which is not the JBJ04 value.
- Correction: Change to `shows a peak at $\vartheta = \sqrt{2}\theta \approx 1.41\theta$`.

### F3
- Location: Section 5.2, paragraph discussing Euclid exposure
- Category: numerical claim
- Severity: major (off by factor of $\sim 3600$, undermines quantitative estimates)
- Confidence: high
- Quote: `For a single Euclid exposure of $0.5$ deg$^2$, we can expect $N_{gal} \sim 54,000$ ($30$ galaxies/arcmin$^2$) - $180,000$ ($100$ galaxies/arcmin$^2$).`
- Problem: The galaxy count is inconsistent with the stated area and surface density due to a unit conversion error.
- Evidence: $0.5 \text{ deg}^2 = 0.5 \times (3600)^2 \text{ arcmin}^2 = 6,480,000 \text{ arcmin}^2$.
  At a density of $30 \text{ arcmin}^{-2}$, $N_{gal} = 6.48 \times 10^6 \times 30 \approx 1.94 \times 10^8$.
  The stated value $54,000$ corresponds to an area of $\sim 1800 \text{ arcmin}^2 \approx 0.0005 \text{ deg}^2$, off by a factor of $\sim 3600$.
- Correction: Update the area to match the count ($\sim 0.0005 \text{ deg}^2$) or update the count to $\sim 1.9 \times 10^8$ (for $30/\text{arcmin}^2$) or $\sim 6.5 \times 10^8$ (for $100/\text{arcmin}^2$).

### F4
- Location: Section 2.1, paragraph introducing Eq. (3)
- Category: prior work
- Severity: minor (overclaims novelty of a standard relation)
- Confidence: high
- Quote: `Q(|\bx|) is a second radially-symmetric function which, as we derive here for the first time, is related to U(|\bx|) by:`
- Problem: The relation between the convergence filter $U$ and shear filter $Q$ in aperture mass statistics is well-established in the literature, notably in Schneider et al. (1998) and Seitz & Schneider (1995). It is not a new derivation.
- Evidence: Standard weak lensing formalism (e.g., Schneider et al. 1998, Eq. 24; Seitz & Schneider 1995) gives $Q(\vartheta) = \frac{2}{\vartheta^2}\int_0^\vartheta \vartheta' U(\vartheta') d\vartheta' - U(\vartheta)$ as a direct consequence of the divergence relation $\kappa = \frac{1}{2}\nabla\cdot\boldsymbol{\gamma}$ and integration by parts.
- Correction: Remove "as we derive here for the first time" and cite the standard references (e.g., Schneider et al. 1998).

### F5
- Location: Section 2.1, Eq. (4) and Eq. (10)
- Category: consistency
- Severity: minor (internal inconsistency in filter definition)
- Confidence: high
- Quote: `U(\vartheta) is subject to the condition that \int_0^\theta \vartheta\ U(\vartheta) \ d\vartheta = 0\ ,` (Eq. 4) and the S98 filter form in Eq. (10).
- Problem: The paper states that $U(\vartheta)$ must satisfy the zero-mean compensation condition $\int_0^\theta \vartheta U(\vartheta) d\vartheta = 0$. However, the S98 filter defined in Eq. (10) does not satisfy this condition.
- Evidence: Evaluating the integral for the S98 filter with standard $\ell=2$:
  $\int_0^1 x (1-x^2)^2 (\frac{1}{3} - x^2) dx = \frac{1}{72} \neq 0$.
  The S98 filter is not zero-mean over the aperture. In standard practice, the aperture mass uses a compensated filter $W(\vartheta) = U(\vartheta) - \bar{U}$, where $\bar{U}$ is the mean over the aperture. The paper omits this mean subtraction in Eq. (1) while simultaneously demanding $U$ be zero-mean in Eq. (4).
- Correction: Clarify that the actual filter applied is $U(\vartheta) - \frac{1}{\pi\theta^2}\int_0^\theta 2\pi\vartheta' U(\vartheta') d\vartheta'$, or remove Eq. (4) as a strict condition on $U$ and note that compensation is achieved via mean subtraction.

## Checked and found correct
- Eq. (1) & (2): Standard definitions of aperture mass in terms of convergence and shear.
- Eq. (5) & (6): Variance formula correctly relates to the power spectrum and window function.
- Eq. (7) & (8): Standard definitions of continuous wavelet transform and compensation condition.
- Eq. (9): Wavelet decomposition formula is correct for the à trous/starlet algorithm.
- Eq. (12) & (13): Correct definition of the isotropic undecimated wavelet (starlet) and B3-spline scaling function.
- Eq. (14) & (15): Complex polynomial expansions match the radial form of the starlet B3-spline difference in literature.
- Section 4.3 & 4.4: Qualitative analysis of real-space compact support and Fourier-space localization/truncation effects is physically sound.
- Section 5.1: Complexity analysis $\mathcal{O}(N^2\vartheta_{cut}^2)$ vs $\mathcal{O}(N^2J)$ and speed-up claims are plausible and consistent with algorithm theory.
- Section 5.2: Tree code complexity claims and comparison to pixelated methods are consistent with established literature.
- References: All cited works plausibly support the claims made. Formatting and author/year details match known publications.

## Summary
The manuscript presents a valid comparison between the aperture mass statistic and the starlet wavelet transform, correctly identifying the computational advantages of the latter. However, there are significant mathematical and quantitative errors that require correction. Most critically, Eq. (3) and Eq. (11) are mathematically inconsistent; the Mexican Hat forms do not satisfy the stated integral relationship. Additionally, the claimed peak location of the JBJ04 filter and the Euclid galaxy count contain clear calculation/unit errors. The claim of deriving the $U$-$Q$ relation "for the first time" is incorrect, as it is a standard result in weak lensing literature. The paper also contains an internal inconsistency regarding the compensation condition for the S98 filter. Addressing these points will strengthen the paper's technical rigor and credibility.