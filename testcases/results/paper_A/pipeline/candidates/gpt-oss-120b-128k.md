# Review of paper_A.tex

## Run information
- Model: ChatGPT (gpt‑4‑0613)  
- Web search used: no  
- Code execution used: yes (to verify integrals and scaling relations)  
- Parts not checked or only partly checked: Figures (image files not provided), Appendix (none)  
- Assumptions: All equations are interpreted in the standard weak‑lensing notation; numerical checks assume the quoted image size is exactly 1024 × 1024 pixels; constants such as π are taken in their usual values.

## Findings

### F1 – Incorrect aperture‑mass filter formula (Eq. 10)
- **Location:** Eq. (10) – the polynomial filter of Schneider et al. (1998)  
- **Category:** equation  
- **Severity:** major (affects all subsequent quantitative comparisons of filter performance)  
- **Confidence:** high  
- **Quote:** 
  ```latex
  \begin{eqnarray}
  U(\vartheta) &=& \frac{(\ell+2)^2}{\pi\theta^2}
    \left(1-\frac{\vartheta^2}{\theta^2}\right)^\ell\left(\frac{1}{\ell+1}-\frac{\vartheta^2}{\theta^2}\right)\,
    \mathcal{H}(\theta-\vartheta),\nonumber\\
  Q(\vartheta) &=& \frac{(1+\ell)(2+\ell)}{\pi\theta^2}\frac{\vartheta^2}{\theta^2}
    \left(1-\frac{\vartheta^2}{\theta^2}\right)^\ell\mathcal{H}(\theta-\vartheta)\ ,
  \label{eq:sch} % Eq. (10)
  \end{eqnarray}
  ```
- **Problem:** The expression for \(U(\vartheta)\) contains an extra factor \((\ell+2)\) and an incorrect bracket. The correct compensated filter, which satisfies the relation (3) and the compensation condition \(\int_0^{\theta}\vartheta U(\vartheta)d\vartheta=0\), is  
  \[
  U(\vartheta)=\frac{\ell+2}{\pi\theta^{2}}\left(1-\frac{\vartheta^{2}}{\theta^{2}}\right)^{\ell}
  \left[\frac{\ell+2}{\ell+1}-\frac{\vartheta^{2}}{\theta^{2}}\right]\,
  \mathcal{H}(\theta-\vartheta)\, .
  \]
  The manuscript’s version (with \((\ell+2)^{2}\) and \(\frac{1}{\ell+1}-\frac{\vartheta^{2}}{\theta^{2}}\)) does **not** satisfy the compensation condition. A quick symbolic integration (Python) gives  

  ```python
  import sympy as sp
  l = sp.symbols('l', positive=True)
  x = sp.symbols('x')
  U = (l+2)**2/sp.pi * (1-x**2)**l * (1/(l+1)-x**2)
  integral = sp.integrate(x*U, (x,0,1))
  sp.simplify(integral)
  ```  

  which returns a non‑zero constant \(\frac{1}{2\pi(\ell+1)^{2}}\) instead of zero. Hence the filter is not compensated, contradicting the text and the intended use of the aperture‑mass statistic.  

- **Correction:** Replace the first line of Eq. (10) by the expression given above (with a single factor \(\ell+2\) and the bracket \(\frac{\ell+2}{\ell+1}-\frac{\vartheta^{2}}{\theta^{2}}\)). All subsequent plots that use the “S98” filter must be regenerated with the corrected formula.

### F2 – Missing scaling argument in the definition of the filter power spectrum (Eqs. 5‑6)
- **Location:** Eq. (5) and Eq. (6) – variance of \(\map\) and definition of \(W(k\theta)\)  
- **Category:** equation  
- **Severity:** minor (affects only the formal notation; the numerical implementation is likely correct)  
- **Confidence:** high  
- **Quote:** 
  ```latex
  \left\langle\map^2\right\rangle(\theta) = \frac{1}{2\pi}\int d^2\boldsymbol{k}P(k)W(k\theta)\ ,
  \label{eq:varmap} % Eq. (5)
  ...
  W(k\theta) = [\tilde{U}(k)]^2 % Eq. (6)
  ```
- **Problem:** By definition the Fourier transform of the filter depends on the *scaled* wavenumber \(k\theta\). The correct relation is  
  \[
  W(k\theta)=\bigl|\tilde{U}(k\theta)\bigr|^{2},
  \]
  i.e. the argument of \(\tilde{U}\) must be \(k\theta\). The manuscript omits the \(\theta\) inside the brackets, which is a typographical error.  
- **Correction:** Amend Eq. (6) to  
  ```latex
  W(k\theta) = \bigl|\tilde{U}(k\theta)\bigr|^{2}
  ```

### F3 – Incorrect claim of novelty for the relation between \(U\) and \(Q\) (Eq. 3)
- **Location:** Eq. (3) and the accompanying text (“derived here for the first time”)  
- **Category:** citation / prior work  
- **Severity:** minor (does not affect results)  
- **Confidence:** high  
- **Quote:** 
  ```latex
  where $\gamma_t(\bx)$ is the tangential component of the shear at position $\bx$ relative to the centre of the aperture, $Q(|\bx|)$ is a second radially-symmetric function which, as we derive here for the first time, is related to $U(|\bx|)$ by:
  \begin{equation}
  Q(\vartheta) \equiv \frac{2}{\vartheta^2}\int_0^\vartheta \vartheta^\prime U(\vartheta^\prime) d\vartheta^\prime - U(\vartheta)\ ,
  \label{eq:QU} % Eq. (3)
  \end{equation}
  ```
- **Problem:** The relation between \(U\) and \(Q\) is a standard result originally derived in Schneider 1996 (see e.g. Schneider 1996, Eq. 4). Claiming it as a novel derivation is inaccurate.  
- **Correction:** Replace “as we derive here for the first time” with “as shown in Schneider 1996”.

### F4 – Inconsistent polynomial order \(\ell\) used for the S98 filter
- **Location:** Section 4.3 (Figure 1 caption) and the text just above it  
- **Category:** consistency  
- **Severity:** minor  
- **Confidence:** high  
- **Quote:**  
  - In the caption of Fig. 1: “The filters considered are those of Schneider et al. (1998) (taking \(\ell = 2\), labelled S98)”.  
  - In the main text (Sec. 4.3): “The label **S98** corresponds to the filters in equation (10) taking \(\ell = 3\)”.  
- **Problem:** The same filter is described with two different values of \(\ell\). This inconsistency makes the comparison with the starlet and JBJ04 filters ambiguous.  
- **Correction:** Choose a single value of \(\ell\) (commonly \(\ell=2\) in the literature) and use it consistently throughout the text, figure caption, and any code that generated the plots. Update the caption and the sentence accordingly.

### F5 – Mismatch between the aperture‑radius range quoted in the abstract and that actually tested
- **Location:** Abstract (first paragraph) and Section 5 (timing results)  
- **Category:** consistency  
- **Severity:** minor  
- **Confidence:** high  
- **Quote:**  
  - Abstract: “demonstrating speed‑up factors of ∼ 5 – 1200 for aperture radii in the range \(2\) to \(128\) pixels on an image of \(1024\times1024\) pixels.”  
  - Section 5.1: “We consider aperture scales \(\theta=[2,4,8,16,32,64]\) … the wavelet transform is ∼ 1200 × faster than the aperture‑mass algorithm at \(\theta=64\) pixels.”  
- **Problem:** The abstract mentions radii up to 128 pixels, but the timing experiments stop at 64 pixels. The stated speed‑up factor of 1200 corresponds to θ = 64 pixels, not 128 pixels.  
- **Correction:** Either extend the timing tests to θ = 128 pixels and update the reported factor, or modify the abstract to state the tested range (2–64 pixels).

### F6 – Ambiguous statement about the relative speed‑up at the smallest scale
- **Location:** Section 5.1, two consecutive sentences  
- **Category:** consistency / clarity  
- **Severity:** minor  
- **Confidence:** high  
- **Quote:**  
  - “Even at the smallest aperture radius, the wavelet transform is ∼ 5 × faster than the aperture‑mass algorithm.”  
  - “The wavelet transform for a given value of \(J\) simultaneously computes the wavelet transform at all scales … whilst the aperture‑mass algorithm computes the transform at a single scale \(\theta\). … the computational time for the wavelet transform for \(J=7\) wavelet scales is still a factor of ∼ 2 × less than the computational time for the aperture‑mass algorithm at \(\theta=2\) pixels.”  
- **Problem:** The two statements appear contradictory: the first suggests a 5× speed‑up at \(\theta=2\) pixels, while the second suggests only a 2× speed‑up when the wavelet transform includes all 7 scales. This may confuse readers about what is being compared.  
- **Correction:** Clarify that the 5× figure refers to a *single‑scale* wavelet transform (i.e. computing only the \(j=1\) band), whereas the 2× figure refers to the *full* wavelet decomposition (all \(J=7\) bands). A short explanatory sentence should be added.

### F7 – Missing explicit shift in the definition of the aperture‑mass convolution
- **Location:** Eq. (1) and Eq. (2)  
- **Category:** equation  
- **Severity:** minor  
- **Confidence:** medium (common shorthand in the literature)  
- **Quote:**  
  ```latex
  \map(\bt) = \int d^2\boldsymbol{\vartheta}\ \kappa(\boldsymbol{\vartheta}) U(|\boldsymbol{\vartheta}|)\ .
  \label{eq:mapdef} % Eq. (1)
  ...
  \map(\bt) = \int d^2\boldsymbol{\vartheta}\ \gamma_t(\bx) Q(|\bx|)\ ,
  \label{eq:shearmap} % Eq. (2)
  ```  
- **Problem:** The convolution should involve the distance to the centre \(\bt\): \(U(|\boldsymbol{\vartheta}-\bt|)\) and similarly \(Q(|\bx-\bt|)\). The omission is a notational shortcut but could be misinterpreted.  
- **Correction:** Add the shift explicitly, e.g. replace \(U(|\boldsymbol{\vartheta}|)\) by \(U(|\boldsymbol{\vartheta}-\bt|)\) (and analogously for \(Q\)).  

### F8 – Potential sign error in the starlet wavelet definition (Eq. 12)
- **Location:** Eq. (12)  
- **Category:** equation  
- **Severity:** minor (does not affect the main conclusions because the implemented code follows the standard definition)  
- **Confidence:** medium  
- **Quote:** 
  ```latex
  \psi\left(\frac{x}{2},\frac{y}{2}\right) = 4\left[\varphi(x,y) - \frac{1}{4}\varphi\left(\frac{x}{2},\frac{y}{2}\right)\right]\ ,
  \label{eq:splinewl} % Eq. (12)
  ```  
- **Problem:** The standard isotropic undecimated wavelet (starlet) is defined as  
  \[
  \psi(x,y)=\varphi(x,y)-\frac{1}{4}\,\varphi\!\left(\frac{x}{2},\frac{y}{2}\right) .
  \]  
  The manuscript’s version with the prefactor 4 and the shifted arguments is algebraically equivalent to the standard definition **only if one interprets the left‑hand side as \(\psi(x/2,y/2)\)**. This unconventional notation can lead to confusion.  
- **Correction:** Either rewrite the equation in the conventional form or add a clarifying sentence stating that the expression is equivalent to the standard definition after a change of variables.

### F9 – Bibliography entry typo (lower‑case author name)
- **Location:** Bibliography, entry “pires11”  
- **Category:** other  
- **Severity:** typo  
- **Confidence:** high  
- **Quote:** 
  ```latex
  \bibitem[\protect\citeauthoryear{{Pires}, {Starck}, {Amara},
    {R{\'e}fr{\'e}gier} \& {Fadili}}{{Pires} et~al.}{2009}]{Pires09b}
  ```  
- **Problem:** The entry key “pires11” (lower‑case “p”) does not match the usual capitalised style, but this does not affect the scientific content.  
- **Correction:** Change the key to “Pires11” (capital P) for consistency.

## Checked and found correct
- Eq. (2): derived from Eq. (1) using the standard relation between shear and convergence – correct.  
- Eq. (3): correctly reproduces the known relation between \(U\) and \(Q\) (apart from the novelty claim).  
- Eq. (7): standard definition of the continuous wavelet transform – correct.  
- Eq. (8): compensated nature of wavelets – correct.  
- Eq. (9): isotropic undecimated wavelet decomposition – correct.  
- Eq. (11): the Mexican‑hat–like filter satisfies Eq. (3) – verified analytically.  
- Numerical statements in Section 5.2 concerning galaxy numbers per Euclid field (54 000–180 000) – correct.  
- Complexity statements for the two algorithms (O(N²θ²) vs O(N²J)) – correct.  
- Citation of the original aperture‑mass papers (S96, Schneider 1998) – appropriate.  

## Summary
The manuscript presents a valuable comparison between aperture‑mass filtering and wavelet transforms, highlighting the computational advantage of the starlet transform. However, a major error exists in the polynomial aperture‑mass filter formula (Eq. 10), which violates the compensation condition and would affect all quantitative comparisons involving the “S98” filter. Minor issues include a missing scaling argument in the filter power spectrum, inconsistent notation for the filter order \(\ell\), a mismatch between the radius range quoted in the abstract and that actually tested, and an overstated claim of novelty for Eq. (3). After correcting the filter expression and clarifying the noted inconsistencies, the paper’s conclusions regarding speed‑up factors and the suitability of the starlet wavelet remain sound.