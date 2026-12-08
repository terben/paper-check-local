# Review of paper_A.tex

## Run information
- Model: GPT-6.2 (exact internal build not available)
- Web search used: yes
- Code execution used: yes (Python, including SymPy symbolic integration and SciPy numerical quadrature)
- Parts not checked or only partly checked: The complete supplied source (Sections 1–7, abstract, all 15 numbered equations, four figure captions and 29 bibliography entries) was read. There are no tables or appendices in this file. Figure images, underlying data, source code and timing logs were not supplied, so figure curves, experimental runtimes, and empirical reconstruction results could not be independently reproduced. All citation keys were checked mechanically; the principal mathematical and quantitative literature claims were checked against earlier or cited papers, but not every individual citation was verified against its full text (in particular, several CMB references, textbooks, and the fractional-spline implementation). No exhaustive priority search of all earlier literature was performed. Searches for cited literature incidentally returned results for the reviewed manuscript itself; these were not opened, compared with the supplied text, cited or used as evidence.
- Assumptions: The supplied LaTeX is authoritative. The manuscript is treated as unpublished and its references are assessed in their approximately 2012 historical context, not against later developments. Calculations assume the flat-sky, weak-shear limit and an unmasked, effectively infinite or periodic field unless otherwise stated. For Eqs. (1)–(2), the integration coordinates are interpreted as relative to the aperture centre. The dimensionless variable in Eqs. (14)–(15) is treated as a filter-profile coordinate, with the usual inverse-area scaling understood when converting to angular coordinates. For the standard power-spectrum calculation the Fourier convention of Schneider et al. (1998) is used; the ambiguity in the manuscript's unspecified convention is explicitly identified below. Severity describes the mathematical or scientific effect, not whether an error originated as a typographical mistake.

## Findings

### F1
- Location: Section 4.2, paragraph 1 and Eqs. (12), (14)–(15); Sections 3 and 6
- Category: equation
- Severity: major (affects results or conclusions)
- Confidence: high
- Quote: `In this algorithm, the  wavelet $\psi(x,y)$ is separable and can be defined by:`; `where $\varphi(x,y) = \varphi(x)\varphi(y)$`; `Evaluation of equation \eqref{eq:splinewl} yields the following aperture mass filters:`; `We have demonstrated that the aperture mass technique is formally identical to the wavelet transform evaluated at a specific scale.`
- Problem: The tensor-product B3-spline scaling function is separable, but the difference of the two tensor products in Eq. (12) is neither separable nor exactly rotationally symmetric. Equation (14) is an axial slice, interpreted as a radial function; it is not the actual two-dimensional starlet kernel. Equation (15) is the shear filter for that radial surrogate, not an exact equivalent to the two-dimensional transform. Thus the central claimed exact equivalence with a circular-aperture shear statistic does not hold for this particular implementation.
- Evidence: Write `B` for the one-dimensional spline in Eq. (13). Setting `(x,y)=(2u,2v)` in Eq. (12) gives

  \[
  \psi(u,v)=4B(2u)B(2v)-B(u)B(v).
  \]

  From Eq. (13), `B(0)=2/3`, `B(1)=1/6`, `B(1.5)=1/48`, and `B(t)=0` for `|t|≥2`. Consequently:

  - `ψ(0,0)=4/3`, `ψ(1,0)=ψ(0,1)=-1/9`, `ψ(1,1)=-1/36`. A separable function would have `ψ(0,0)ψ(1,1)-ψ(1,0)ψ(0,1)=0`. Here the determinant is `-4/81`, not zero.
  - At `(1.5,1.5)`, the radius is `3/√2≈2.1213`, yet `ψ(1.5,1.5)=-1/2304`. At the same radius on the horizontal axis, `ψ(3/√2,0)=0`. Therefore the kernel is not radial and its continuous support extends beyond the circle of radius 2 (up to radius `2√2` in the support closure).
  - Direct substitution of Eq. (13) gives `ψ(η,0)=(8/3)B(2η)-(2/3)B(η)`. Expanding the absolute values yields precisely Eq. (14). This proves what Eq. (14) actually represents.
  - Symbolic integration also verifies that Eq. (15) follows from Eq. (14) via Eq. (3), but this only establishes equivalence between the two radial profiles, not between the radial pair and the actual two-dimensional wavelet.

  A unit point source produces the filter kernel itself. The point-source counterexample above therefore distinguishes the filtered maps directly, without any observational noise, boundary effects or ambiguity about galaxy sampling. Rescaling the filters cannot fix the anisotropy.
- Correction: Distinguish the exact general correspondence between a real, even, compensated radial convolution kernel and an appropriately normalized wavelet coefficient from the approximate correspondence for the tensor-product starlet. Describe Eqs. (14)–(15) as a radialized surrogate constructed from an axial profile. For an exact circular-aperture statistic use a genuinely radial compensated kernel; alternatively retain the full two-dimensional starlet and derive the corresponding non-radial shear operator. Do not equate its computation time or scientific output with that of an exactly identical circular filter without qualification.

### F2
- Location: Eq. (10), Section 4.1
- Category: equation
- Severity: major (affects results or conclusions)
- Confidence: high
- Quote: `U(\vartheta) &=& \frac{(\ell+2)^2}{\pi\theta^2} \left(1-\frac{\vartheta^2}{\theta^2}\right)^\ell\left(\frac{1}{\ell+1}-\frac{\vartheta^2}{\theta^2}\right)\ \mathcal{H}(\theta-\vartheta),\nonumber`
- Problem: The polynomial U filter is not compensated and does not produce the accompanying Q filter through Eq. (3). The denominator in its last factor is incorrect.
- Evidence: Set `t=(ϑ/θ)^2`, so `ϑ dϑ=(θ²/2)dt`. For nonnegative integer `ℓ`, the printed expression gives

  \[
  \begin{aligned}
  \int_0^\theta\!\vartheta U(\vartheta)d\vartheta
  &=\frac{(\ell+2)^2}{2\pi}\int_0^1(1-t)^\ell\left(\frac1{\ell+1}-t\right)dt\\
  &=\frac{\ell+2}{2\pi(\ell+1)^2}\ne0.
  \end{aligned}
  \]

  The full two-dimensional integral is `(ℓ+2)/(ℓ+1)^2`, e.g. `4/9` for ℓ=2 and `5/16` for ℓ=3. Thus even a constant convergence produces a nonzero result, contrary to compensation (Eq. 4). Moreover, outside the aperture Eq. (3) predicts `Q(ϑ)=(ℓ+2)/[π(ℓ+1)^2ϑ²]`, whereas the printed Q vanishes there.

  With `1/(ℓ+2)` instead, the integrand is proportional to the derivative of `t(1-t)^(ℓ+1)`, which vanishes at both endpoints. Inserting that corrected U in Eq. (3) gives exactly the printed Q, including its prefactor `(ℓ+1)(ℓ+2)/(πθ²)`.

  Independent literature confirmation (web lookup): Schneider et al. (1998), [preprint, Eqs. (3.12)–(3.13)](https://arxiv.org/html/astro-ph/9708143), use the corrected denominator.
- Correction: Replace `\frac{1}{\ell+1}` with `\frac{1}{\ell+2}` in U only. The printed Q is already correct for the corrected U. Recheck any convergence-space calculations using Eq. (10). The shear-space implementation may already have used the correct Q; without code or figures its actual impact cannot be determined.

### F3
- Location: Section 4.4, paragraph beginning “The starlet filter is very well-behaved”; Section 6, three criteria and subsequent paragraph
- Category: other
- Severity: major (affects results or conclusions)
- Confidence: high
- Quote: `The starlet filter is very well-behaved at high frequencies, showing no oscillations at any frequency, which results from the fact that the starlet transform algorithm applies no truncation to the starlet filter functions. Therefore, the starlet transform at each scale represents a strictly limited range of frequencies, with no contamination from higher-frequency modes.`; `We demonstrate that none of the commonly used aperture mass filter functions meet all three criteria simultaneously, whilst the starlet -- by definition -- meets all of the criteria.`
- Problem: A nonzero compactly supported starlet is not strictly band-limited; even the standard discrete starlet has secondary frequency lobes. Compact support without an artificial hard cutoff does not imply absence of Fourier oscillations. This invalidates one of the central claimed advantages as an exact property.
- Evidence: Eq. (13) is the centered cubic B-spline, whose Fourier transform is `B̂(k)=sinc⁴(k/2)`, with `sinc(z)=sin(z)/z`. For Eq. (12), along a Fourier axis, `ψ̂(k,0)=B̂(k/2)-B̂(k)`. It vanishes at `k=4π` and `8π` but is positive at `k=6π`, where its value is `(2/(3π))⁴`. Such lobes recur at arbitrarily high frequencies. Squaring the response does not eliminate them. More generally, the Fourier transform of a compactly supported nonzero integrable kernel is analytic and cannot vanish on an open frequency interval.

  The objection also applies directly to the discrete algorithm, not just its continuous approximation. The B3 à trous one-dimensional smoothing mask is `(1,4,6,4,1)/16`; its response is `H(ω)=cos⁴(ω/2)`. With dyadic holes the third detail band, along a Fourier axis, has response `D₃(ω)=H(ω)H(2ω)[1-H(4ω)]`. Python evaluation gives:

  | Frequency | Response |
  | --- | ---: |
  | π/2 | 0 |
  | 5π/8 | 0.0015324128 |
  | 3π/4 | 0.0053616524 |
  | π | 0 |

  Hence a secondary lobe occurs within the discrete Nyquist interval. For the radial surrogate (Eq. 14), independent SciPy quadrature of `2π∫₀² ηU(η)J₀(kη)dη` gives `-0.00039407345` at `k=16`, `+0.00077261667` at `k=20`, and `-0.00001244113` at `k=24`; that profile also has high-frequency oscillations.
- Correction: Say that starlet filters are compactly supported in real space and have strongly suppressed, but nonzero, Fourier sidelobes and overlapping frequency responses. The figures may legitimately show no *visible* oscillations on their plotted scales, but the absolute statements and the assertion that the third criterion holds by definition are false.

### F4
- Location: Section 4.3, paragraphs beginning “In practice, a truncation” and “Moreover, statistics”; Section 4.4, paragraph discussing strongly truncated JBJ04
- Category: other
- Severity: major (affects results or conclusions)
- Confidence: high
- Quote: `Two-point and higher order statistics, however, remain unaffected by this truncation, as the effect of the aperture mass filter can be computed analytically in both real and Fourier space for these statistics.`; `Peak counting is generally performed on the signal to noise of the $M_{ap}$, and as the noise map is generated in the same manner as the signal, it stands to reason that this will not be affected significantly.`; `The oscillations in the strongly truncated JBJ04 case are a result of the fact that the filter function is significantly non-zero and non-compensated within the truncation radius of $\vartheta_{cut} = \theta$.`
- Problem: Truncation changes the transfer function and hence the actual moments and potentially the peak counts. An analytical expression for a different filter is not an invariance theorem. In addition, the manuscript generates maps from the truncated shear filter Q, so its effective convergence filter is not the simply truncated U, and is still compensated in the ideal full-aperture limit.
- Evidence: From Eq. (11), writing `C=A/θ²` and `a=b/θ²`, the directly clipped convergence filter `U_R=U·1(r≤R)` has integral

  \[
  2\pi\int_0^R rU(r)dr=\pi C R^2 e^{-aR^2}.
  \]

  In contrast, the *unclipped* U has zero integral. For `R=θ`, `b=1/2`, the nonzero DC response is `πA e^{-1/2}`. For the JBJ04 normalization `A=1/(2π)`, this is approximately `0.303265`.

  Inverting Eq. (3) with the actual clipped shear kernel `Q_R=Q·1(r≤R)` yields, for `r<R`,

  \[
  U_{\mathrm{eff},R}(r)=2\int_r^R\frac{Q(s)}s\,ds-Q(r)=U(r)-C e^{-aR^2},
  \]

  and zero outside. This is compensated: the integral of the subtracted constant over the disk cancels the clipped-U integral exactly. Thus the loss of compensation asserted for the shear-derived map is not the cause of its sidelobes; the discontinuity at its boundary is sufficient. Its inner boundary value is `-Q(R)`, generally nonzero.

  For an explicit variance counterexample take homogeneous white convergence noise with covariance `σ²δ²(r-r′)`. Its filtered variance is proportional to `∫d²r U²`. The untruncated Gaussian profile gives `πC²/(4a)`. The truncated shear-equivalent profile gives `πC²/a · ∫₀^T [(1-t)e^{-t}-e^{-T}]²dt`, where `T=aR²`. For `T=1/2`, this is about 0.08030 times the untruncated variance (exact ratio `1-(1+2T+2T²)e^{-2T}`). Mean subtraction cannot restore this variance. More generally, for a stationary field the variance is an integral of `Pκ|Û|²`, and the third moment contains products of three filter responses. These change with the filter. A signal-to-noise normalization can remove an overall multiplicative normalization, not an arbitrary change in filter shape or a mass-sheet-induced additive offset. Even a constant additive offset in a map with constant noise RMS shifts a fixed signal-to-noise detection threshold.
- Correction: Distinguish truncation of U from truncation of Q. Compute statistics with the transfer function of the actual effective kernel. Analytical statistics calculated for the original untruncated filter remain statistics of that *different* filter; they are not generally the statistics of the clipped map. Quantify the effect of clipping before assuming peak counts or moments are unchanged. For sufficiently large R the error may be negligible, but it is not identically zero.

### F5
- Location: Section 2.1, sentence introducing Eq. (3)
- Category: prior work
- Severity: minor (wrong, but with local effect)
- Confidence: high
- Quote: `which, as we derive here for the first time, is related to $U(|\bx|)$ by:`
- Problem: The priority claim for the U–Q relation is demonstrably false. The equation itself is standard and correct.
- Evidence: Web lookup of two references already in the bibliography. Schneider et al. (1998), [Eq. (3.8)](https://arxiv.org/html/astro-ph/9708143), contains exactly the same relation as Eq. (3), with the same definitions. Schneider (1996), [Eqs. (15)–(16)](https://arxiv.org/html/astro-ph/9601039), gives the equivalent expression with its Q convention differing by a factor of radius squared. Setting `U=w` and dividing Schneider's Q by `r²` recovers the submitted Eq. (3). This establishes prior publication independent of any other version of the submitted manuscript.
- Correction: Remove the first-time claim and credit Schneider (1996) and Schneider et al. (1998) for the established relation.

### F6
- Location: Eq. (5), Section 2.2
- Category: equation
- Severity: minor (wrong, but with local effect)
- Confidence: medium
- Quote: `\left\langle\map^2\right\rangle(\theta) = \frac{1}{2\pi}\int d^2\boldsymbol{k}P(k)W(k\theta)\ ,`; `W(k\theta) = [\tilde{U}(k)]^2`
- Problem: The Fourier prefactor is inconsistent with the conventional unnormalized forward transform and the normalization of the cited Schneider et al. (1998) result. The text does not define a different transform normalization, so this is a convention-dependent discrepancy, not an unconditional mathematical contradiction.
- Evidence: Let `Û(k)=∫d²r U(r)e^{-ik·r}` and `⟨κ̂(k)κ̂*(k′)⟩=(2π)²δ²(k-k′)Pκ(k)`. Substitution into Eq. (1) gives `⟨Map²⟩=1/(2π)² ∫d²k Pκ(k)|Û(k)|²`, or, after the azimuthal integration, `1/(2π)∫₀∞ k dk Pκ(k)|Û(k)|²`. The submitted equation combines the radial prefactor with the two-dimensional measure. It is too large by `2π` with these definitions. Equivalently, if `I(k)=∫r dr U(r)J₀(kr)` then `Û=2πI` and the variance is `2π∫k dk Pκ(k)I²`, as in Schneider et al. (1998), [Eq. (3.10)](https://arxiv.org/html/astro-ph/9708143) (web lookup). Jarvis et al. (2004), [Eq. (6)](https://arxiv.org/html/astro-ph/0307393), also print the submitted form, but their occurrence does not establish a normalization in this manuscript.
- Correction: Under the cited standard convention, replace `1/(2π)` by `1/(2π)²` while retaining `d²k`, or use the radial measure `k dk` with `1/(2π)`. If a different normalization of P or Û was intended that makes the printed form valid, define it explicitly. Eq. (6) is correct for a real radial U because its Fourier transform is real.

### F7
- Location: Section 4.1, last paragraph
- Category: numerical claim
- Severity: minor (wrong, but with local effect)
- Confidence: high
- Quote: `Note that the $Q(\vartheta)$ filter function described in equation \eqref{eq:mexhat} shows a peak at $\vartheta = 2\theta$, and tends to zero as $\vartheta \rightarrow \infty$.`
- Problem: The stated maximum is incorrect for the two choices of b specified in the preceding paragraph.
- Evidence: Put `z=bϑ²/θ²`. For positive normalization, Q is proportional to `ze^{-z}`, whose derivative is `(1-z)e^{-z}`. The maximum is at `z=1`, or `ϑ=θ/√b`. For JBJ04 (`b=1/2`), this is `√2 θ≈1.414214θ`; for van Waerbeke's stated `b=4`, it is `θ/2`. The stated `2θ` corresponds instead to `b=1/4`.
- Correction: Replace `2\theta` with `\theta/\sqrt{b}`, and specify the desired b if discussing one filter only.

### F8
- Location: Section 4.5, paragraph beginning “This can give rise”
- Category: citation
- Severity: minor (wrong, but with local effect)
- Confidence: high
- Quote: `offering a factor of $\sim 30\times$ reduction in B-mode contamination compared to a direct FFT inversion and $\sim 5\times$ reduction in B-mode contamination compared to the method of \cite{SS96,SS01}, and yielding an RMS error at the percent level in reconstructions.`
- Problem: The cited factors of approximately 30 and 5 are ratios of E-mode reconstruction errors, not the reported B-mode contamination ratios.
- Evidence: Web lookup: Deriaz et al. (2012), [Section 6.2 and Figs. 7–8](https://arxiv.org/html/1201.5214), report relative E-mode errors of 28% (FFT), 5.3% (Seitz–Schneider), 1.2% (Helmholtz with zero-B border constraint), and 1.0% (Helmholtz with zero-B everywhere). The ratios `28/1=28` and `5.3/1=5.3` explain the cited factors. The separately reported B-mode error is 30.2% (FFT) versus 1.3% (Helmholtz with border constraint), a ratio of `30.2/1.3≈23.23`, in the experiment with no true B modes. There is no corresponding numerical B-mode ratio against Seitz–Schneider in that comparison. Also, 30.2% in the cited paper is an L² norm ratio, not a power fraction (its square is about 9.12%, consistent with the preceding approximately 10% power statement).
- Correction: Attribute the factors of approximately 30 and 5 to E-mode reconstruction error and state the actual B-mode result separately, with the relevant constraint and noise-free experimental conditions.

### F9
- Location: Section 5.2, paragraph beginning “Note that”
- Category: citation
- Severity: minor (wrong, but with local effect)
- Confidence: high
- Quote: `Note that \cite{Jarvisetal04} show an $\mathcal{O}(N_{gal})$ complexity for the computation of n-point statistics with their algorithm, with no $\log(N_{gal})$ factor. However, for $n \ge 3$, the prefactor becomes quite large, and for $n=3$ their algorithm was unable to reach the theoretical $\mathcal{O}(N_{gal}\log(N_{gal}))$ scaling at $N_{gal}=10^6$.`
- Problem: The cited work does not establish general O(N) complexity without a logarithmic factor. It presents finite-range empirical timing fits for two- and three-point correlation functions, with different exponents, and explicitly allows logarithmic corrections. The submitted paragraph misrepresents these results as theoretical complexity for general n.
- Evidence: Web lookup: Jarvis, Bernstein & Jain (2004), [Section 4, Eqs. (64), (72), (75) and footnote 5](https://arxiv.org/html/astro-ph/0307393). At fixed bin size their fitted time scalings are `N^1.0` for the two-point implementation, `N^1.4` for the basic three-point implementation and `N^1.1` for the faster three-point implementation. Their footnote 5 explicitly notes a logarithmic factor in memory and possibly time, omitted from the empirical fit because it varies slowly in the tested interval. At N=10⁶ the fitted faster three-point formula scales by `10^1.1≈12.59` relative to N=10⁵, whereas `N ln N` scales by 12 between the same endpoints. The cited fits do not establish an asymptotic linear algorithm or the stated general n-point conclusion.
- Correction: Report the empirical exponents and the authors' qualification about logarithms. Distinguish measured timing fits from theoretical asymptotic complexity, and do not generalize to arbitrary n on the basis of these fits.

### F10
- Location: Section 5.2, paragraph beginning “In recent years”
- Category: citation
- Severity: minor (wrong, but with local effect)
- Confidence: high
- Quote: `Tree codes exist that act on pixelated data \citep[e.g.][]{Eriksen04} which run at $\mathcal{O}(N_{pix}^2n_{bin})$ where $N_{pix}^2$ is the total number of pixels and $n_{bin}$ is the number of bins in the correlation function.`
- Problem: Eriksen et al.'s cited method is a precomputed neighbour-table method, not the claimed tree code. The construction and storage of its tables are not linear in the total pixel count, even though evaluating one preselected correlation configuration can have nearly linear empirical scaling when the tables are available.
- Evidence: Web lookup: Eriksen et al. (2004), [Sections IV, VII.1–VII.2](https://arxiv.org/html/astro-ph/0310831). Their notation `N_pix` denotes the total number of pixels. Table construction scales as `O(N_pix²)` in that notation; the paper reports near-linear cost for evaluating a single selected geometric configuration, and notes that the full n-point function requires `O(N_pix^n)` multiplets. Translating to the submitted notation `P=N_pix²` total pixels, the preparation is O(P²), whereas applying precomputed selected configurations to maps can scale nearly as O(P) per configuration in the tested area-scaling regime. These are different operations.
- Correction: State the two separate costs (initialization and per-map evaluation), with the latter conditional on fixed selected configurations and reusable tables. Identify the cited method as the neighbour-table algorithm rather than a tree code.

### F11
- Location: Section 5.2, same paragraph, comparison of field areas
- Category: numerical claim
- Severity: minor (wrong, but with local effect)
- Confidence: high
- Quote: `\cite{Pires09a} compute statistics on a field of $3.95 \times 3.95$ deg$^2$, which is a scale-up of $\sim 60$ in area`
- Problem: The area ratio relative to the explicitly stated 0.5 deg² exposure is approximately 31, not 60.
- Evidence: Python arithmetic: `3.95**2 = 15.6025` deg², and `15.6025/0.5 = 31.205`. A factor of 60 would require a comparison area of approximately 0.26 deg², not 0.5 deg².
- Correction: Replace `\sim 60` by `\sim 31` (or `\sim 30`).

### F12
- Location: Abstract and Section 5.1, timing paragraph
- Category: consistency
- Severity: minor (wrong, but with local effect)
- Confidence: high
- Quote: `for aperture radii in the range $2$ to $128$ pixels on an image of $1024 \times 1024$ pixels.`; `We consider aperture scales $\theta = [2, 4, 8, 16, 32, 64]$`; `At $\theta = 64$ pixels, the wavelet transform is $\sim 1200 \times$ faster than the aperture mass algorithm.`
- Problem: The abstract gives an upper aperture radius of 128 pixels, whereas the benchmark described in the body ends at 64 pixels.
- Evidence: The six scales in Section 5.1 are `2^j`, j=1,…,6, with J=j+1, so J=7 corresponds to θ=64. An aperture scale θ=128 would require j=7 and J=8, which is not listed. The approximately 1200-fold speed-up is explicitly attached to θ=64 in the body. The 2θ cutoff of a radial starlet surrogate does not change the stated θ convention for the benchmark.
- Correction: Use 2–64 pixels in the abstract if referring to the documented benchmark; otherwise the timing description and scale definitions must be reconciled with the 128-pixel claim.

### F13
- Location: Figure 1 caption; Sections 4.3 and 4.4 / Figure 2 caption
- Category: consistency
- Severity: minor (wrong, but with local effect)
- Confidence: high
- Quote: ` (taking $\ell = 2$, labelled S98)`; `The label \textbf{S98} corresponds to the filters in to equation \eqref{eq:sch} taking $\ell = 3$`; `We have plotted the S98 for both $\ell = 3$ as before (solid curve) and $\ell = 1$ (dotted curve)`
- Problem: Figure 1 is assigned two different polynomial orders. The “as before” phrase in Figure 2 agrees with the Section 4.3 text but not with the Figure 1 caption.
- Evidence: ℓ=2 and ℓ=3 are distinct shapes, not a normalization difference. For the corrected Eq. (10), their U zero crossings occur at `ϑ/θ=1/√(ℓ+2)`, namely 0.5 and approximately 0.447214; their Q maxima occur at `1/√(ℓ+1)`, namely approximately 0.577350 and 0.5. Peak normalization therefore cannot reconcile the two.
- Correction: Make the Figure 1 caption and text agree with the order actually used. It cannot be determined conclusively without the image or plotting code; the text suggests ℓ=3.

### F14
- Location: Section 4.4, paragraph beginning “Similar oscillations”
- Category: other
- Severity: minor (wrong, but with local effect)
- Confidence: high
- Quote: `This step function introduces a discontinuity in the filter function, which manifests as oscillations in the Fourier space response of the filter.`
- Problem: For the orders ℓ≥1 discussed and plotted, multiplication by the step function does not cause a jump in the filter function itself. The lack of smoothness is in derivatives.
- Evidence: The factors `(1-ϑ²/θ²)^ℓ` in both U and Q vanish at ϑ=θ. For ℓ≥1 the interior limit therefore equals the exterior value zero. Near the edge the profile behaves as a nonzero coefficient times `(θ-ϑ)^ℓ`, and its derivatives up to order ℓ−1 join continuously to the exterior zero. In general the derivative of order ℓ has a jump. This remains true for both the printed U and its corrected counterpart. The cited Schneider et al. (1998) [Eqs. (3.12)–(3.15)](https://arxiv.org/html/astro-ph/9708143) likewise describe the order of vanishing and the Bessel-function oscillations (web lookup).
- Correction: Attribute the sidelobes to compact support and limited smoothness at the boundary, not a discontinuity in the filter value for the plotted orders. For ℓ=0, a jump in U can indeed occur.

### F15
- Location: Abstract, filter-localization claim
- Category: consistency
- Severity: minor (wrong, but with local effect)
- Confidence: high
- Quote: `the filter functions most frequently used in aperture mass studies are not ideal, being non-local in both real and Fourier space.`
- Problem: The characterization of the conventional filters as non-local in both domains contradicts their definitions and the manuscript's own assessment in Sections 4.3–4.4.
- Evidence: S98 has strictly compact real-space support by the Heaviside factor in Eq. (10), irrespective of the coefficient error in that equation. For the untruncated compensated Gaussian in Eq. (11), the conventional two-dimensional Fourier transform is proportional to `k²e^{-k²θ²/(4b)}`. Its squared amplitude has a single maximum and exponential high-frequency decay; it is well localized in Fourier space, though not compactly supported there. Section 4.4 itself describes all considered filters as fairly well localized in frequency. No nonzero filter, including the starlet, can have strict compact support in both domains (see F3).
- Correction: State that the two conventional filter families fail different desired criteria: S98 is compact in real space but has Fourier sidelobes, while the Gaussian family has noncompact real-space support and a well-localized untruncated Fourier response.

## Checked and found correct
- Eqs. (1)–(4): with local coordinates around the aperture centre, the standard definitions and relation are consistent. In detail, angularly averaged tangential shear is `γ̄_t(r)=κ̄(<r)-κ̄(r)`, where `κ̄(<r)=2r⁻²∫₀ʳsκ̄(s)ds`. Interchanging the radial integration order gives `U(r)=2∫ᵣ^R Q(s)ds/s-Q(r)`, whose inverse is Eq. (3). Compensation ensures boundary terms vanish and removes the constant mass sheet. The priority claim, not the mathematics of Eq. (3), is erroneous.
- Eq. (6): a real radial U has a real, even Fourier transform; the square equals its squared modulus. Eq. (5) has the normalization issue described in F6; no extra factor should be inserted into Eq. (6) independently without defining the convention.
- Eq. (7): the one-dimensional L²-normalized continuous wavelet transform has the correct `a^(-1/2)` normalization for positive scale. The two-dimensional counterpart has normalization `a^(-1)` for L² normalization. An aperture-mass filter usually scales as `a^(-2)`; the formal convolution correspondence permits a scale-dependent normalization and a reflected/conjugated wavelet, which is immaterial for real even radial wavelets.
- Eq. (8): the integral of the product of two integrable zero-mean one-dimensional wavelets vanishes by Fubini's theorem. The actual starlet also has zero two-dimensional integral, although it is not that product.
- Eq. (9): the reconstruction identity follows by telescoping the differences between successive smoothed images. The J=j_max+1 indexing consistently counts the final smooth array plus j_max detail arrays in this manuscript.
- Eq. (10), Q branch: independently recovered from the corrected U using Eq. (3). It has unit two-dimensional integral: substitution of t gives `(ℓ+1)(ℓ+2)∫₀¹ t(1-t)^ℓdt=1`.
- Eq. (11): both analytic branches are mutually consistent. With `C=A/θ²`, `a=b/θ²`, `∫₀ʳsU(s)ds=(C/2)r²e^{-ar²}`; Eq. (3) then gives `Q=C ar²e^{-ar²}`. For b>0, the full radial integral of U vanishes as r tends to infinity. The filters are dimensionally consistent when A and b are dimensionless. JBJ04 and Zhang et al. (2003) indeed use b=1/2 (web lookup: [Jarvis et al., Eqs. 3–5](https://arxiv.org/html/astro-ph/0307393), [Zhang et al., Section II](https://arxiv.org/html/astro-ph/0304559)); their normalization choices differ, as permitted by the manuscript.
- Eq. (12): the formula has the correct relative factor of 4 for a two-dimensional dilation of 2. Its two terms have equal integrals and hence the difference has zero integral. The formula itself is not the error; the separability and exact radial interpretation are (F1).
- Eq. (13): correct centered unit-integral cubic B-spline. For `|x|≤1` it reduces to `2/3-x²+|x|³/2`; for `1≤|x|≤2` it reduces to `(2-|x|)³/6`; outside this interval it vanishes. The integral is 1 and the central value is 2/3.
- Eq. (14): expanding the axial starlet profile gives exactly the printed coefficients. As a *radial surrogate* it is indeed compactly supported and compensated within η=2. SymPy returns the piecewise polynomials `31η³/3-10η²+4/3` (0–1/2), `-35η³/9+34η²/3-32η/3+28/9` (1/2–1), `η³/9-2η²/3+4η/3-8/9` (1–2), and zero beyond 2. The cumulative integral `∫₀ʳηU(η)dη` at r=1/2,1,2 equals `3/40, 1/30, 0`, respectively. In particular it is not compensated at η=1, as correctly stated for this profile in Section 4.3.
- Eq. (15): symbolic piecewise comparison of the entire expression with `2η⁻²∫₀^η sU(s)ds-U(η)` gives an exact zero difference on all four intervals separated by 1/2, 1 and 2. The apparent singularity at the origin is removable: on the first interval Q is `5η²-31η³/5`, so Q(0)=0. Q vanishes identically beyond η=2. These checks do not imply the profile is the two-dimensional starlet's exact shear kernel.
- Section 4.3: for b=1/2 the Gaussian tail at 5θ has exponential factor `e^(-12.5)≈3.73×10⁻⁶`, supporting the qualitative statement that such a distant cutoff is much less consequential than a cutoff at θ. The untruncated U is exactly compensated only over the full infinite plane (excluding the trivial radius zero).
- Section 4.4: the compensated Gaussian's Fourier response is nonoscillatory before truncation. For the corrected S98 filter the Fourier response is proportional to `k^(-ℓ-1)J_(ℓ+3)(kθ)`, explaining the oscillatory decay and stronger high-frequency suppression at larger ℓ (also Schneider et al. 1998, [Eqs. 3.14–3.15](https://arxiv.org/html/astro-ph/9708143)).
- Section 4.4 and Figure 3: perfect reconstruction in Eq. (9) implies that the full bank of detail bands plus the smooth residual retains the input information, assuming exact arithmetic and consistent boundary handling. The first discrete detail `1-H(ω_x)H(ω_y)` is high-pass in the sense used here; the smooth residual is low-pass. Intermediate detail bands are band-pass in the ordinary, non-ideal sense.
- Section 5.1: direct pixel-wise aperture summation over a circular radius R uses approximately πR² samples per interior pixel, hence O(N²R²) work for fixed kernel and R not larger than the image. An à trous filter bank with a fixed number of taps per stage needs O(N²J), independent of hole spacing. The aperture scale and J lists in the text are internally correct. The claimed 5-to-1200 speed-up is explicitly a comparison with a particular brute-force implementation, not a universal bound: alternative implementations, e.g. FFT convolutions, have different complexities. The numerical benchmark itself is unverifiable from the supplied source.
- Section 5.2: naive n-point enumeration scales as O(N_gal^n) for fixed n; `binomial(N_gal,n)~N_gal^n/n!`. The Euclid number counts are arithmetically correct: `0.5×3600=1800` arcmin²; multiplying by 30 and 100 galaxies per arcmin² gives 54,000 and 180,000. With one-square-arcminute pixels the area corresponds to 1800 pixels. These are geometric calculations, not a verification of historical Euclid specifications.
- Section 4.5: Pires et al. (2009b) [FASTLens, Section 5.4](https://arxiv.org/html/0804.4068) reports approximately 0.5% and 1% maximum relative power-spectrum discrepancies for Subaru and CFHTLS masks in the relevant noisy incomplete-shear reconstruction test. Its reported equilateral-bispectrum accuracies are of the stated order. The abstract's different aggregate 0.3% Subaru figure concerns a different calculation/experiment, so it is not a contradiction in the submitted text.
- Section 4.1: Zhang et al. (2003), [Sections III–IV](https://arxiv.org/html/astro-ph/0304559), do find the compensated Gaussian best among their tested filters for constraining Ω_m from lensing skewness, with an optimum scale of about 2.5 arcminutes for their assumptions. This supports the stated motivation, but does not prove universal optimality for all weak-lensing tasks or optimality of the starlet merely by similarity.
- Sections 1, 2.2, 3, 5.3 and 6: the main references concerning aperture-mass second/third moments, cosmological discrimination, shear-peak statistics, wavelet denoising and wavelet peak counts are relevant. Web checks included [Jarvis et al. (2004)](https://arxiv.org/html/astro-ph/0307393), [Dietrich & Hartlap (2010)](https://doi.org/10.1111/j.1365-2966.2009.15948.x), [Kilbinger & Schneider (2005)](https://www.aanda.org/articles/aa/pdf/2005/40/aa3531-05.pdf) (bibliographic identification), [Starck et al. (2006)](https://arxiv.org/abs/astro-ph/0503373), [Pires et al. (2009a)](https://arxiv.org/abs/0904.2995), and [Pires et al. (2012)](https://arxiv.org/html/1203.2877). The latter explicitly discusses the wavelet/aperture-mass connection and cites the authors' own earlier work for it, so it is not independent evidence of a separate priority violation. The bibliography and text consistently acknowledge earlier weak-lensing wavelet applications.
- References and cross-references: a regular-expression check restricted to the manuscript body and bibliography separately found 29 distinct citation keys and 29 bibliography keys, with no missing or uncited keys. All `\ref` and `\eqref` targets in the source have corresponding labels. Figure captions 1–4 were checked against the surrounding text; discrepancies are reported above. The four figure image files were not checked.

## Summary
The general correspondence between an appropriately chosen compensated radial convolution and an aperture-mass statistic is sound, but the actual two-dimensional tensor-product starlet is not exactly radial, its radial shear-filter surrogate is not identical to it, and its Fourier response is not strictly limited to a frequency band. The polynomial U filter in Eq. (10) fails the manuscript's own compensation condition, and the truncation-invariance argument is mathematically false. Additional errors include an incorrect Gaussian-filter maximum, a false priority claim, misattributed numerical and algorithmic literature results, an area-ratio error, and inconsistent benchmark scales and polynomial orders. All 15 equations and the available captions were assessed; there were no tables or appendices, and the experimental performance claims remain only partly checkable without the missing figures and timing data.
