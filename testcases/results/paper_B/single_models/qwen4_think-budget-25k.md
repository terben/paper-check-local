# Review of paper_B.tex

## Run information
- Model: Claude 3.5 Sonnet (mid-2024)
- Web search used: no
- Code execution used: no
- Parts not checked or only partly checked: Figure images (not available); full re-derivation of Eqs. (10)–(12) and (26) from first principles
- Assumptions: Standard ΛCDM and Gaussian statistics conventions; critical density $\rho_{\rm crit}=3H_0^2/(8\pi G)$; $\Omega_\rmn{m}$ in Eqs. (1) and (9) denotes the density parameter at the relevant epoch for the ellipsoidal collapse equations; 68% and 95% confidence intervals for 2 parameters from the $\chi^2_2$ distribution give $\Delta C=2.30$ and $5.99$, respectively.

## Findings

### F1
- Location: Sect. 5.2, paragraph following Eq. (48)
- Category: numerical claim
- Severity: major (affects the reported 95% confidence contours)
- Confidence: high
- Quote: `\begin{equation}\n y=\int_0^t\dd\chi^2\,f(\chi^2), % Eq. (48)\n\end{equation}\nfor $t$, where $f$ is the density of the $\chi^2_p$ distribution with $p$ degrees of freedom determined by the number parameters. For 68 per cent confidence and $p=2$, it follows that $t=2.3$, while for 95 per cent confidence, $t=4.605$.`
- Problem: The value $t=4.605$ is the 90% confidence threshold for a $\chi^2$ distribution with $p=2$ degrees of freedom, not the 95% threshold. For $p=2$ the CDF is $F(t)=1-e^{-t/2}$; solving $F(t)=0.90$ gives $t=4.605$, whereas solving $F(t)=0.95$ gives $t=5.991$.
- Evidence:
  - $1-e^{-4.605/2}=1-e^{-2.3025}=1-0.1=0.900$ (90%).
  - $1-e^{-5.991/2}=1-e^{-2.9955}=1-0.050=0.950$ (95%).
- Correction: Use $t\simeq 5.99$ for the 95% contour with two free parameters, or change the stated confidence level to 90%. This would make all quoted 95% contour areas smaller (in $\Delta C$) than reported if 4.605 was used.

### F2
- Location: Sect. 4, paragraph after Table 2 vs. Sect. 7, summary item 3
- Category: consistency
- Severity: minor (contradictory numerical statement about the scatter)
- Confidence: high
- Quote (Sect. 4): `\begin{verbatim} The rms of the deviations of individual clusters from the fitting relation \eqref{eq:Trelation} is with 0.31~keV largest for $z=0` … `\end{verbatim}`
  Quote (Sect. 7): `\begin{verbatim} The rms of the deviations of individual clusters in the simulation from the above relation reaches from 0.12~keV at $z=2$ to 0.21~keV at $z=0`. \end{verbatim}`
- Problem: The rms scatter at $z=0$ is quoted as 0.31 keV in Sect. 4 but as 0.21 keV in the summary; both statements cannot be correct.
- Evidence: The two statements are mutually inconsistent and refer to the same quantity (rms of $T_\rmn{sl}^{500,\,\rm cut}$ about the fit at $z=0$). No intermediate value is given elsewhere.
- Correction: One of the two numbers should be corrected to match the fit that produced Table 2.

## Checked and found correct
- Eq. (2): internal-shear integral definition is dimensionally consistent and reproduces the Zel'dovich initial conditions (Eqs. 4–5).
- Eqs. (6)–(7): sum of $\lambda_i$ equals the initial overdensity $\delta$; $\sigma^2(M)$ has the standard top-hat filtered power-spectrum form.
- Eq. (14): the window function $5[3\sin u-u(3+u^2)\cos u]/(2u^5)$ is correctly normalized to unity as $u\to0$ (expansion confirms numerator $\to \tfrac{2}{5}u^5$).
- Eqs. (18)–(22): the change of variables from $n(\Phi_\rmn{l})$ to $n_{\rm vir}(T)$ is internally consistent and dimensionally correct.
- Eq. (29): re-derived from Eq. (20) and the definition $R_{\rm pk}=[2GM/(\Omega_\rmn{m}H_0^2)]^{1/3}$; the factor $(\Omega_\rmn{m}H_0^2G^2M^2/128)^{1/3}$ equals $GM/(4R_{\rm pk})$, confirming consistency.
- Eq. (31) for the spherical limit: reproduces the exact surface potential $-GM/R$ of a homogeneous sphere, confirming the 1/3 factor in front of the sum.
- Eqs. (33)–(38): continuum and particle definitions of $T_\rmn{mw}$, $T_\rmn{ew}$ and $T_\rmn{sl}$ agree term-by-term.
- Eq. (43): Gaussian error propagation of $\sigma_T$ is correct.
- Table 1: DM and gas particle masses are consistent with $\Omega_\rmn{m}$, $\Omega_\rmn{b}$ and $N=960^3$ in a $1200\,h^{-1}$ Mpc box; $\Omega_\rmn{m}+\Omega_\Lambda=1$ (baryons are a sub-component of $\Omega_\rmn{m}$).
- Sect. 5.1: sky-area conversion $8.14\ {\rm sr}=26722\ {\rm deg}^2$ is correct.
- Eq. (40): mass–temperature normalisation and exponent are used consistently in the likelihood.

## Summary
The manuscript is internally coherent and most equations are dimensionally and formally correct, with several non-trivial relations (Eqs. 29, 31, 43) confirmed by independent derivation. Two numerical errors were found: (i) the 95% confidence threshold for two parameters is misquoted as 4.605 (it is the 90% value; the correct 95% value is 5.99), which directly affects the quoted 95% contour areas; and (ii) the rms scatter at $z=0$ is stated inconsistently (0.31 keV in the text vs. 0.21 keV in the summary). No further errors were identified.