# Review of paper_B.tex

## Run information
- Model: GPT-6.2
- Web search used: no
- Code execution used: yes
- Parts not checked or only partly checked: All 48 numbered equations, both tables, the abstract, Sections 1–7, the five figure captions, acknowledgements and bibliography were inspected. There are no appendices or long tables in this source. The actual figure panels, numerical implementation, simulation catalogues, observational catalogue, search-volume grid and likelihood surface were not supplied; therefore fit coefficients, measured residuals, plotted agreement, best-fit cosmology and actual confidence-contour thresholds cannot be independently reproduced. External bibliographic metadata, quotation accuracy against the cited articles, survey/Planck inputs and exhaustive historical priority could not be verified because the user prohibited web access. Citation findings below are explicitly based on established subject knowledge and internal source checks. The impact of the printed errors on the actual numerical results is not established without the implementation. The search-volume grid is described for H₀=72 while the likelihood uses 67.27 km s⁻¹ Mpc⁻¹; whether the grid was appropriately converted (the pure geometric volume scaling at fixed dimensionless cosmology would be (72/67.27)³=1.22612) cannot be established from the source. It is not counted as a proven implementation error. The origin of the temperature integration boundaries (fixed selection versus observed sample extrema) is not established either.
- Assumptions: The LaTeX source is the sole manuscript version considered; its printed equation, section, table and figure numbering is authoritative. Standard Newtonian cosmological perturbation theory, homogeneous-ellipsoid dynamics, Gaussian random-field statistics, the conventional constant-barrier extended Press–Schechter result and Poisson likelihood conventions are used. The ellipsoidal model is assessed in its stated matter-plus-Lambda approximation; the reference background density in the mass-to-Lagrangian-radius conversion is the present-day density. Temperature units in the observational sections are interpreted as k_BT in keV. Table 1 describes equal numbers of initial DM and gas particles with baryons represented by gas at initialization. A printed error is distinguished from a verified error in the unavailable numerical code. Intentional phenomenological approximations are not counted as errors unless a stated mathematical derivation, normalization or quantitative assertion is incorrect. The report is written in English, matching the supplied review template and manuscript.

## Findings

### F1
- Location: Eq. (2); also Eqs. (1), (3), (8)
- Category: equation
- Severity: major
- Confidence: high
- Quote: `b_i(a)=a_1(a)\,a_2(a)\,a_3(a)\int_0^\infty\frac{\dd\tau}{[a_i^2(a)+1]\prod_{k=1}^3[a_k^2(a)+1]^{1/2}}-\frac{2}{3}, % Eq. (2)`
- Problem: The integrand is independent of the integration variable. The internal shear is infinite for every finite ellipsoid with positive axes, including a sphere, so the printed evolution model cannot be integrated.
- Evidence: For a_i=A>0, the integrand as printed is the positive constant A³/(A²+1)^(5/2). Its integral over [0,∞) diverges. The homogeneous-ellipsoid shape factor instead contains (a_i²+τ) and ∏(a_k²+τ)^(1/2). In the spherical limit the corrected integral is A³∫₀∞(A²+τ)^(-5/2)dτ = A³·2/(3A³)=2/3, hence b_i=0, as isotropy requires.
- Correction: Replace both occurrences of `+1` in the integrand by `+\tau`. The corrected b_i must be used throughout; whether the implementation already did so cannot be determined.

### F2
- Location: Section 2.1, definition of C_i following Eq. (1)
- Category: equation
- Severity: major
- Confidence: high
- Quote: `$C_i\equiv(1+\delta)/3+b_i/2+\lambda_\ext$`
- Problem: The internal shear term is missing the density contrast δ.
- Evidence: Let A_i=b_i+2/3 be the shape factor of the ellipsoid (after correcting Eq. (2)). The homogeneous background gives an acceleration −4πGρ_b R_i/3 and the excess density ρ_bδ gives −2πGρ_bδ A_i R_i. In the normalization −4πGρ_b C_i R_i, the sum is C_i=1/3+δA_i/2+λ_ext,i=(1+δ)/3+δb_i/2+λ_ext,i. As printed, an anisotropic internal acceleration would remain even when δ=0, although there is then no excess mass sourcing it. The error also changes the axis stopping criterion in Eq. (8).
- Correction: Use `C_i\equiv(1+\delta)/3+\delta b_i/2+\lambda_\ext`.

### F3
- Location: Eq. (6) and Section 2.1, paragraph immediately following Eq. (7)
- Category: equation
- Severity: major
- Confidence: high
- Quote: `\lambda_1=\frac{\delta}{3}+\frac{\sigma(M)}{\sqrt{10\pi}},\qquad\lambda_2=\frac{\delta}{3},
\qquad\lambda_3=\frac{\delta}{3}-\frac{\sigma(M)}{\sqrt{10\pi}}, % Eq. (6)` ; `To derive equation~\eqref{eq:lambdas}, we implicitly used that the most probable values for the initial ellipticity 
and the prolaticity are the best choices to describe a statistical average of haloes with mass $M$.`
- Problem: The specified eigenvalues do not correspond to the most probable ellipticity and prolaticity for a Gaussian deformation tensor.
- Evidence: For positive linear overdensity δ, define e=(λ₁−λ₃)/(2δ), p=(λ₁−2λ₂+λ₃)/(2δ). The standard conditional Gaussian deformation-tensor density is proportional to e(e²−p²) exp[−5(δ/σ)²(3e²+p²)/2], for e≥0 and −e≤p≤e. Its maximum has p=0; at p=0, differentiating log density gives 3/e−15(δ/σ)²e=0. Thus e_mode=σ/(√5 δ). Inverting the definitions yields λ₁,₃=δ/3±σ/√5 and λ₂=δ/3. Equation (6) instead uses ±σ/√(10π), only 1/√(2π)=0.39894 of the modal shear amplitude. This is not a rounding issue and changes the predicted ellipsoidal collapse.
- Correction: If the stated modal prescription is intended, replace `\sqrt{10\pi}` with `\sqrt{5}` in both eigenvalues. Use the variance and linear overdensity at the same epoch. If another statistical prescription was actually implemented, state and derive that prescription instead.

### F4
- Location: Section 2.2, definition of gamma following Eq. (13); Eqs. (10)–(12)
- Category: equation
- Severity: major
- Confidence: high
- Quote: `$\gamma\equiv\sigma_0\sigma_2-\sigma_1^2$`
- Problem: The definition is not the determinant of the covariance matrix required by the minima-density formula. Its dimensions are also wrong for the exponents and normalization.
- Evidence: For X=Φ_l and Y=ΔΦ, Eq. (13) gives Var(X)=σ₀², Var(Y)=σ₂² and Cov(X,Y)=−σ₁² (the Laplacian supplies −k²). The joint Gaussian exponent is −(σ₂²X²+2σ₁²XY+σ₀²Y²)/(2D), where D=σ₀²σ₂²−σ₁⁴. All terms in its numerator have the dimensions [Φ]⁴ L⁻⁴. The printed gamma has dimensions [Φ]² L⁻², so Eq. (10) does not even have a dimensionless exponent. The same issue occurs in Eqs. (11) and (12).
- Correction: Use `\gamma\equiv\sigma_0^2\sigma_2^2-\sigma_1^4`. With this correction the remaining coefficients in Eqs. (10)–(12) agree with the Gaussian peak/minimum formula (see checks below).

### F5
- Location: Eq. (15), compared with Eq. (17)
- Category: equation
- Severity: major
- Confidence: high
- Quote: `P_\Phi(k)=\frac{3}{2}\frac{\Omega_\rmn{m}^2}{a^2}\frac{H_0^4}{k^4}P_\delta(k). % Eq. (15)` ; `\Delta\Phi_\rmn{c}(\Phi_\rmn{l},\Delta\Phi)=\frac{3}{2}H_0^2\Omega_\rmn{m}
\frac{\delta_\rmn{c}(\Phi_\rmn{l},\Delta\Phi)}{a}. % Eq. (17)`
- Problem: The prefactor in the potential power spectrum is wrong.
- Evidence: The comoving Poisson equation is ΔΦ=(3/2)Ω_m H₀²δ/a, as Eq. (17) itself confirms. Fourier transformation gives Φ(k)=−(3/2)Ω_m H₀²δ(k)/(ak²). Taking the modulus squared gives P_Φ=(9/4)Ω_m²H₀⁴P_δ/(a²k⁴), not (3/2) times the remaining factors. The printed spectrum is 2/3 of the correct spectrum at every k; its spectral standard deviations are smaller by √(2/3)=0.81650. This propagates into the abundance calculation if implemented literally.
- Correction: Replace `\frac{3}{2}` by `\frac{9}{4}` in Eq. (15).

### F6
- Location: Eq. (19); Section 2.2, marginalization; Eq. (22)
- Category: equation
- Severity: major
- Confidence: high
- Quote: `\langle\Phi_\rmn{l}\rangle_{\Delta\Phi}(\Phi_\rmn{nl})=\frac{\int_0^\infty\dd\Delta\Phi\,\Phi_\rmn{l}\,
\tilde{n}(\Phi_\rmn{l},\Delta\Phi)\,\uptheta_\rmn{H}[\Delta\Phi-\Delta\Phi_\rmn{c}(\Phi_\rmn{l},\Delta\Phi)]}
{\int_0^\infty\dd\Delta\Phi\,
\tilde{n}(\Phi_\rmn{l},\Delta\Phi)\,\uptheta_\rmn{H}[\Delta\Phi-\Delta\Phi_\rmn{c}(\Phi_\rmn{l},\Delta\Phi)]}, % Eq. (19)` ; `where $\Phi_\rmn{l}$ is a function of $\Phi_\rmn{nl}$ and $\Delta\Phi$ via equation~\eqref{eq:phiLinNonlinEll}.`
- Problem: The purported marginalization at fixed nonlinear potential omits the change-of-variables Jacobian. Moreover, transforming the resulting mean in Eq. (22) is not in general the marginal pushforward of the joint abundance.
- Evidence: Write x=Φ_l, u=ΔΦ, y=Φ_nl=g(x,u), and f(x,u)=tilde n(x,u)Θ[u−ΔΦ_c(x,u)]. The abundance in dx du is f dx du. At fixed y, assuming the locally unique inverse x=h(y,u) used in the paper, the density in dy du is f(h(y,u),u)|∂h/∂y|. The conditional mean of x at fixed y therefore contains this factor in both integrals. Equation (19) uses f alone; the factor need not cancel because Eq. (18) explicitly makes the ratio depend on u and x. The exact nonlinear abundance is ∫du f(h(y,u),u)|∂h/∂y|, not generally n(⟨x⟩)|d⟨x⟩/dy|. For example, even if y=c(u)x with positive, u-dependent c, the correct conditional weights are f(y/c,u)/c, whereas Eq. (19) uses f(y/c,u).
- Correction: Insert the inverse Jacobian in Eq. (19) if a conditional mean is intended. For exact marginalization use the direct abundance integral above (sum over inverse branches if necessary), and multiply by |dy/dT|. A mean-mapping approximation can be defined separately, but must not be identified with the marginalization of the joint distribution. No quantitative error for the particular model can be inferred without the numerical map.

### F7
- Location: Eq. (20); Section 2.2, preceding paragraph; Section 4, identification with mass-weighted temperature
- Category: equation
- Severity: major
- Confidence: high
- Quote: `The non-linear potential depth can be related to an X-ray temperature $T$ via the virial theorem if we average over 
sufficiently many particle orbits. For particles near the centre, this yields` ; `k_\rmn{B}T=-\frac{1}{3}\mu m_\rmn{p}\Phi_\rmn{nl}, % Eq. (20)`
- Problem: The stated relation is not a consequence of the virial theorem for particles near the centre of an extended halo. It uses a Kepler-type energy–potential relation where that relation does not hold.
- Evidence: For a bound test particle in a stationary potential, the orbit-averaged scalar virial relation is ⟨v²⟩=⟨r·∇Φ⟩, not generally ⟨v²⟩=−⟨Φ⟩. Consider the spherical special case of the paper’s homogeneous ellipsoid, radius R and mass M. Inside it, Φ(r)=−GM(3R²−r²)/(2R³) and r·∇Φ=GM r²/R³. A small circular orbit therefore has v²=GM r²/R³→0 at the centre, whereas Eq. (20) predicts k_BT→μm_pGM/(2R), a nonzero constant. Also, for an isolated uniform self-gravitating sphere with all support thermal and no surface term, W=−3GM²/(5R) and 2K+W=0 give k_BT_mw=μm_pGM/(5R), not the central-potential result GM μm_p/(2R). These examples disprove the stated virial-theorem derivation; they are not proposed as realistic ICM models.
- Correction: Treat the central-potential/temperature proportionality and its coefficient as a model assumption requiring independent justification or calibration, or derive a thermal energy from the force/virial integrals with the appropriate gas distribution, boundary terms and nonthermal support. Eq. (29) is algebraically consistent with Eq. (20), but inherits this physical assumption.

### F8
- Location: Eqs. (24)–(25), especially Eq. (24) mass integration
- Category: equation
- Severity: major
- Confidence: high
- Quote: `n_+(T,z)=&\,\int_z^{z+\Delta z}\dd z'\int_0^\infty \dd\Delta M\int_0^\infty\dd M\, n[T_\rmn{vir}(M,z'),z']\\
\nonumber
&\times p(M,\Delta M,z')\,\updelta_\rmn{D}[T-T_\rmn{vir}(M,z')-\Delta T(M,\Delta M,z')]\\
\label{eq:nPlus}
&\times\uptheta_\rmn{H}(M-\Delta M) % Eq. (24)` ; `n_-(T,z)=\int_z^{z+\Delta z}\dd z'\int_0^{M(T,z')}\dd\Delta M\, n(T,z')\,p[M(T,z'),\Delta M, z']. % Eq. (25)`
- Problem: Equation (24) uses a differential temperature abundance in an integral over mass without the conversion Jacobian. The merger addition has different units from the subtraction and the virialized abundance.
- Evidence: Eq. (22) defines n(T) per temperature per volume. Let [n(T)]=L⁻³ Θ⁻¹, where Θ denotes temperature (or energy if k_BT is in keV). By Eq. (26), [p]=M⁻¹ per unit redshift, and the Dirac delta in Eq. (24) has units Θ⁻¹. Thus dM dΔM p n(T_vir) δ_D has units L⁻³ M Θ⁻². Eq. (25) instead has units L⁻³ Θ⁻¹. Changing variables in n_vir(T_vir)dT_vir gives n_vir(T_vir(M,z),z)|∂T_vir/∂M|dM. This supplies the missing Θ/M and makes integration over final T conserve the transferred abundance for a common merger domain. Also, the prose specifies the virialized population as the starting density, whereas Eq. (23) defines n as the final population and Eqs. (24)–(25) use n rather than n_vir.
- Correction: Use `n_\rmn{vir}[T_\rmn{vir}(M,z\prime),z\prime]\left|\partial T_\rmn{vir}(M,z\prime)/\partial M\right|` in Eq. (24), and `n_\rmn{vir}(T,z\prime)` in Eq. (25) for the stated one-step correction. Alternatively define and use an explicit mass function in Eq. (24). Clarify if an implicit iterative scheme is intended instead.

### F9
- Location: Eqs. (24)–(26), lower merger-mass limits
- Category: equation
- Severity: major
- Confidence: high
- Quote: `n_+(T,z)=&\,\int_z^{z+\Delta z}\dd z'\int_0^\infty \dd\Delta M\int_0^\infty\dd M\, n[T_\rmn{vir}(M,z'),z']\\` ; `n_-(T,z)=\int_z^{z+\Delta z}\dd z'\int_0^{M(T,z')}\dd\Delta M\, n(T,z')\,p[M(T,z'),\Delta M, z']. % Eq. (25)` ; `p(M,\Delta M, z)=&\,\frac{1}{\sqrt{2\pi}}\left[\frac{S_1}{S_2(S_1-S_2)}\right]^{3/2}
\exp\left[-\frac{\omega^2(S_1-S_2)}{2S_1S_2}\right]\\
\label{eq:mergerRate}
&\times\left|\frac{\dd S_2}{\dd\Delta M}\frac{\dd\omega}{\dd z}\right| % Eq. (26)`
- Problem: The two correction integrals separately have a divergent minor-merger rate at ΔM=0. The subtraction in Eq. (23) is consequently not defined as written, even after repairing the dimensional problem in Eq. (24).
- Evidence: Assume a regular decreasing variance S(M)>0 with S′(M)<0 and nonzero |dω/dz|, as for the cluster-mass range. At small ΔM, S₁−S₂=|S′(M)|ΔM+O(ΔM²) and S₁/S₂→1. Eq. (26) then behaves as p≈|dω/dz|/[√(2π)|S′(M)|^(1/2)]·(ΔM)^(-3/2). Its integral from zero to any positive mass diverges as 2/√ε for cutoff ε→0. Hence Eq. (25) diverges wherever the abundance is positive and the time interval nonzero. Eq. (30) has ΔT=O(ΔM); with a smooth invertible T_vir(M) the delta integration in Eq. (24), with the corrected mass Jacobian, leaves the same nonzero leading term at ΔM=0. That integral also diverges. Infinity minus infinity is not a defined subtraction of these separately specified integrals.
- Correction: Use a physically justified positive lower merger-mass threshold, or define the gain and loss together with a common regularization and take the limit only after cancellation, verifying that the leading terms and integration domains coincide. For smooth rates and a common domain the remaining integrand may scale as ΔM^(-1/2), which is integrable. The implementation and cutoff, if any, are not supplied.

### F10
- Location: Table 1, DM particle mass; Section 3, numerical setup; Section 4, 100-particle cut
- Category: consistency
- Severity: major
- Confidence: high
- Quote: `Baryon density                            & $\Omega_\rmn{b}$   & 0.044 \\
Total matter density                            & $\Omega_\rmn{m}$   & 0.26 \\
Dark energy density                       & $\Omega_\Lambda$ & 0.74 \\` ; `Cubic box length ($h^{-1}$ Mpc)            & $L_\rmn{box}$      & 1200 \\
Total number of particles                  & $N_\rmn{part}$     & $2\times 960^3$ \\
Mass of DM particles ($h^{-1}\ \text{M}_\odot$)  & $m_\rmn{dm}$       & $1.371\times10^{11}$ \\
Mass of gas particles at $z_\rmn{ini}$ ($h^{-1}\ \text{M}_\odot$) & $m_\rmn{gas}$      & $2.38\times10^{10}$ \\ \hline` ; `DM particles have a mass of $1.371\times10^{11}\ h^{-1}\ \text{M}_\odot$` ; `$M_\rmn{DM}>1.17\times10^{13}\ h^{-1}\ \rmn{M}_\odot$ for both $r\in[0.15,1]R_{500}$ and $r<R_{200}$, where 
$M_\rmn{DM}$ is the mass of the cluster's DM component. The cut in mass corresponds to the requirement of 
having a halo that consists of at least 100 particles. The fitted functions \eqref{eq:Trelation} together`
- Problem: The stated dark-matter particle mass is inconsistent both with the box matter density and with the stated 100-particle mass threshold.
- Evidence: There are 960³=884,736,000 particles of each species. Using ρ_crit,0=2.77536627×10¹¹ h² M_sun Mpc⁻³ and the stated comoving side 1200 h⁻¹ Mpc, the mass per DM particle must be (Ω_m−Ω_b)ρ_crit,0(1200/960 h⁻¹ Mpc)³=1.170857645×10¹¹ h⁻¹ M_sun. The gas mass must be 2.385080388×10¹⁰ h⁻¹ M_sun, compatible with the printed gas mass at the precision of the cosmological inputs. Conversely the two printed masses imply Ω_dm=0.2529223 and Ω_b=0.0439063, hence Ω_m=0.2968286 rather than 0.26. The printed DM mass implies a 100-particle cut of 1.371×10¹³, not 1.17×10¹³; the latter corresponds to 85.34 of the printed particles. The likely corrected DM mass is supported independently by the cut in Section 4.
- Correction: Most likely change 1.371×10¹¹ to approximately 1.171×10¹¹ h⁻¹ M_sun in both Table 1 and Section 3. If the printed DM mass is actually the simulation input, the cosmological parameters and particle-count selection need correction instead. The simulation files are required to distinguish the two cases.

### F11
- Location: Eqs. (42)–(45); Section 4, rms scatter and Table 2
- Category: other
- Severity: major
- Confidence: high
- Quote: `p(T|T_\rmn{mw}^{200})\,\dd T=\frac{1}{\sqrt{2\pi}\,\sigma_T}
\exp\left\{-\frac{\left[T-T_\rmn{sl}^\rmn{500,\,cut}(T_\rmn{mw}^{200})\right]^2}{2\sigma_T^2}\right\}\,\dd T, % Eq. (42)` ; `\sigma_T=T_\rmn{sl}^\rmn{500,\,cut}(T_\rmn{mw}^{200})\sqrt{\left(\frac{\Delta T_0}{T_0}\right)^2+
\left(\Delta b\ln\frac{T_\rmn{mw}^{200}}{3\ \text{keV}}\right)^2} % Eq. (43)` ; `The rms of the deviations of individual clusters from the fitting relation \eqref{eq:Trelation} is with 0.31~keV largest for $z=0$ and with 0.12~keV smallest for $z=2$ and hence relatively small.`
- Problem: The conditional temperature distribution used to predict object counts accounts for the uncertainty in the fitted mean relation, not the measured object-to-object dispersion about that relation. The latter is omitted entirely from the predictive distribution.
- Evidence: At T_mw=3 keV, Eq. (43) gives exactly σ_T=ΔT₀, irrespective of Δb. For all five Table 2 rows, these widths are 0.003, 0.005, 0.007, 0.012, 0.023 keV. Local code evaluation at T_mw=5 keV yields respectively 0.00583, 0.00942, 0.01348, 0.02270, 0.04395 keV. The paper explicitly reports a population rms of 0.31 keV (or 0.21 in the conflicting conclusion) at z=0 and 0.12 keV at z≈2. These rms values are not estimates of the error on the mean; they describe cluster deviations. Although an unconditional rms does not determine the conditional scatter at any particular T_mw, it establishes that a nonzero residual population scatter exists and cannot be identified with a propagated parameter error. At z=0, for example, Eq. (43) yields only 0.01731 keV at T_mw=10 keV. Omitting the distribution of residuals from Eq. (44) changes the predicted number of objects in a steep temperature function; it is not compensated by Eq. (46), which is explicitly a measurement-error kernel. Uncertainty of the common fit parameters is also shared across all clusters, rather than a new independent physical fluctuation for every object.
- Correction: Use a conditional residual distribution calibrated from the simulation (possibly temperature- and redshift-dependent), and handle uncertainty of the common fit parameters through nuisance parameters or joint marginalization. If propagating their errors, include the term 2 ln(T_mw/3 keV) Cov(T₀,b)/T₀ inside the relative variance unless their covariance vanishes. The size of the cosmological-parameter shift cannot be calculated from the provided material.

### F12
- Location: Eqs. (44)–(47), especially Eq. (45)
- Category: equation
- Severity: major
- Confidence: high
- Quote: `n_{i,\rmn{low|high}}&=\frac{\dd V_\rmn{low|high}}{\dd z}(T_i,z_i) \\ % Eq. (45)
\nonumber
&\times\int\dd T_\rmn{mw}^{200}\int\dd T\,n(T_\rmn{mw}^{200})\,p(T|T_\rmn{mw}^{200})\,q(T_i|T),` ; `N_\rmn{low|high}&=\int_{z_1}^{z_2}\dd z\int_{T_1}^{T_2}\dd T\,\frac{\dd V_\rmn{low|high}}{\dd z}(T,z)\\ % Eq. (44)
\nonumber
&\times\int\dd T_\rmn{mw}^{200}\, n(T_\rmn{mw}^{200})\,p(T|T_\rmn{mw}^{200}),` ; `q(T_i|T)=\frac{1}{\sqrt{2\pi}\,\sigma_i}\exp\left[-\frac{(T_i-T)^2}{2\sigma_i^2}\right], % Eq. (46)`
- Problem: The search-volume factor is evaluated at the noisy measured temperature outside the measurement-error convolution. For the defined mass-dependent flux selection, this is not the convolution of the selected true-temperature intensity. The expected count and measured-event intensity must also use the same observation domain.
- Evidence: Let f(T,z)=∫dT_mw n(T_mw,z)p(T|T_mw,z) and V′(T,z)=dV/dz(T,z), the effective search volume as a function of latent temperature via Eq. (40). Eq. (44) uses the selected latent intensity λ(T,z)=V′(T,z)f(T,z). With the manuscript’s measurement kernel q(T_i|T), the measured intensity is ∫dT V′(T,z_i)f(T,z_i)q(T_i|T), not V′(T_i,z_i)∫dT f(T,z_i)q(T_i|T). For a concrete counterexample take all latent objects at T=A and a nonconstant V′; the correct distribution is V′(A)q(T_i|A), whose integral is V′(A). Eq. (45) instead gives V′(T_i)q(T_i|A); this is generally neither the right shape nor the right integral. If the limits T₁,T₂ in Eq. (44) are on observed temperature, the normalization must integrate that same measured intensity over those limits, including the probability of scattering across them. If the selection is instead on latent temperature, the limits must be implemented in the latent selection. The effective volume is explicitly introduced as a function of mass, so temperature measurement noise does not redefine the underlying flux-selection probability.
- Correction: Place V′(T,z_i) inside the latent-T integral in Eq. (45) and compute the expected count from the corresponding measured intensity over the actual selection domain. If measurement errors vary across objects, use a consistent conditional or marked-process treatment of their distribution. The printed expression is exact only under special conditions (e.g. constant V′ or zero measurement error).

### F13
- Location: Section 5.2, immediately after Eq. (48); Sections 6–7 and Figure 5 caption
- Category: numerical claim
- Severity: major
- Confidence: high
- Quote: `of parameters. For 68 per cent confidence and $p=2$, it follows that $t=2.3$, while for 95 per cent confidence, $t=4.605$. Using 
the minimum of the $C$ statistic, $C_\rmn{min}$, we could simply calculate the 68 and 95 per cent confidence contours 
by searching for points in the parameter space for which $C=C_\rmn{min}+2.3$ and $C=C_\rmn{min}+4.605$, respectively.`
- Problem: The threshold stated and used for the joint 95% confidence contour is actually the 90% threshold for two parameters.
- Evidence: For χ² with two degrees of freedom the CDF is F(t)=1−exp(−t/2). Thus t(y)=−2 ln(1−y). Local calculation gives t(0.68)=2.278868566, t(0.90)=4.605170186, and t(0.95)=5.991464547. At 4.605 the confidence is 89.9991%, not 95%. The usual 2.30 value corresponds to approximately 68.3% and is acceptable. If the manuscript used the stated threshold, its outer cluster contours have the wrong nominal coverage and are too small; their comparison with the nominal 95% Planck contours is inconsistent.
- Correction: Replace 4.605 by 5.991 (for 95%) in both occurrences; recompute the outer contours and reassess the stated agreement. If only the prose is wrong, correct it and verify the actual figure threshold. Equation (48) itself is correct under the usual likelihood-ratio asymptotic assumptions.

### F14
- Location: Section 2.2, after Eq. (21)
- Category: numerical claim
- Severity: minor
- Confidence: high
- Quote: `where $X_\rmn{p}=0.76$ and $Y_\rmn{p}=1-X_\rmn{p}$ are the primordial hydrogen and helium mass fractions, respectively, so that $\mu\approx 0.63$.`
- Problem: The numerical mean molecular weight does not follow from the specified composition.
- Evidence: Y_p=1−0.76=0.24. Equation (21) gives μ=1/(2·0.76+0.75·0.24)=1/1.70=0.588235294, not 0.63. The printed numerical value is 7.1% higher. If 0.63 was used in the numerical calculation, it changes the temperature/energy conversions, including Eqs. (20), (29), (30) and (32); the actual adopted value is not available.
- Correction: Change the numerical approximation to μ≈0.59 for the stated fully ionized primordial composition. Eq. (21) itself is correct.

### F15
- Location: Section 4, paragraph preceding Table 2; Table 2, b column
- Category: consistency
- Severity: minor
- Confidence: high
- Quote: `Additionally, the higher the redshift, the closer to unity is the parameter $b$.` ; `1.00131   & 3.061       & 0.9399 & 0.007             & 0.0029\\
1.50557   & 3.051       & 0.9265 & 0.012             & 0.0048\\`
- Problem: The claimed monotonic trend is contradicted by the best-fit values.
- Evidence: The five |1−b| values in increasing redshift order are 0.0988, 0.0886, 0.0601, 0.0735, 0.0283. At z=1.50557, b is farther from unity than at z=1.00131, by 0.0134. There is an overall trend, but not a monotone one.
- Correction: Say that b generally approaches unity with increasing redshift, with a reversal between z≈1 and z≈1.5.

### F16
- Location: Section 7, item 3, compared with Section 4, paragraph preceding Table 2
- Category: consistency
- Severity: minor
- Confidence: high
- Quote: `The rms of the deviations of individual clusters in the simulation from the above relation reaches from 0.12~keV at $z=2$ to 0.21~keV at $z=0$.` ; `The rms of the deviations of individual clusters from the fitting relation \eqref{eq:Trelation} is with 0.31~keV largest for $z=0$ and with 0.12~keV smallest for $z=2$`
- Problem: Two different rms residuals are given for the same fit at z=0.
- Evidence: The values 0.21 and 0.31 keV differ by 0.10 keV, nearly 48% of the smaller number. Both passages describe the residuals of individual clusters around Eq. (39). They agree at z≈2 but disagree at z=0. Table 2 lists parameter errors, not the residual rms, so it cannot resolve the conflict.
- Correction: Verify the actual residual rms from the simulation and use the same value in both sections. Neither value can be independently established from Table 2.

### F17
- Location: Section 3, final paragraph; Section 4, comparison to theoretical temperature
- Category: other
- Severity: minor
- Confidence: high
- Quote: `The mass-weighted temperature (equation~\ref{eq:Tmw}) has a relevant physical meaning since it is proportional to the total thermal energy of the cluster.`
- Problem: The mass-weighted temperature is proportional to the specific thermal energy of the gas, not its total thermal energy across clusters of different gas masses.
- Evidence: From Eq. (32), u_i=(3/2)k_BT_i/(μm_p). Hence U_th=∑m_i u_i=(3/2)(k_B/μm_p)M_gas T_mw, using Eq. (36). At a given T_mw, two clusters with different gas masses have different total thermal energies. T_mw is proportional to U_th/M_gas, or to U_th at fixed gas mass only.
- Correction: Replace “total thermal energy” by “thermal energy per unit gas mass” (for common μ). Make the corresponding clarification in Section 4. This does not by itself invalidate using T_mw as a proxy for a theoretical temperature.

### F18
- Location: Section 2.3, claim immediately following Eq. (26)
- Category: prior work
- Severity: minor
- Confidence: high
- Quote: `p(M,\Delta M, z)=&\,\frac{1}{\sqrt{2\pi}}\left[\frac{S_1}{S_2(S_1-S_2)}\right]^{3/2}
\exp\left[-\frac{\omega^2(S_1-S_2)}{2S_1S_2}\right]\\
\label{eq:mergerRate}
&\times\left|\frac{\dd S_2}{\dd\Delta M}\frac{\dd\omega}{\dd z}\right| % Eq. (26)` ; `which we derive here for the first time` ; `{Lacey} C.,  {Cole} S.,  1993, \mnras, 262, 627`
- Problem: The instantaneous forward excursion-set merger/transition rate is not new. It is the standard extended Press–Schechter expression of Lacey & Cole (1993), already listed in the bibliography. The current text also presents it without a derivation.
- Evidence: Basis: own knowledge of the excursion-set literature, no web lookup. The expression can be independently reconstructed as follows. The constant-barrier first-crossing density is f(S,ω)=ω exp[−ω²/(2S)]/(√(2π) S^(3/2)). For an earlier barrier ω+dω and S₁>S₂, the conditional backward density is dω exp[−dω²/(2(S₁−S₂))]/[√(2π)(S₁−S₂)^(3/2)]. Bayes inversion multiplies it by f(S₂,ω)/f(S₁,ω+dω). Dividing by dω and taking dω→0 gives (1/√(2π))[S₁/(S₂(S₁−S₂))]^(3/2) exp[−ω²(S₁−S₂)/(2S₁S₂)]. The change of variables to ΔM and z gives exactly the printed Eq. (26). This is the familiar Lacey–Cole instantaneous transition rate, not a new derivation of the rate. I cannot verify the historical paper’s equation number offline. The algebra of Eq. (26) itself is correct.
- Correction: Remove the priority claim and attribute the rate to `\citet{Lacey1993}`; describe separately any genuinely new use of this rate in the redshift-dependent temperature correction.

### F19
- Location: Section 2.2, attribution preceding Eq. (10); References
- Category: citation
- Severity: minor
- Confidence: medium
- Quote: `Based on the statistics of Gaussian random fields \citep{Lacey1993}, the number density of minima in the cosmic 
gravitational potential as a function of the linear potential depth $\Phi_\rmn{l}$ and the potential's Laplacian 
$\Delta\Phi$ can be derived analytically and is given by` ; `{Lacey} C.,  {Cole} S.,  1993, \mnras, 262, 627` ; `{Bardeen} J.~M.,  {Bond} J.~R.,  {Kaiser} N.,    {Szalay} A.~S.,  1986, \apj,
  304, 15`
- Problem: The citation for Gaussian-field peak/minimum statistics points to an excursion-set merger paper rather than the standard Gaussian peak-statistics work. The latter is present in the bibliography but never cited.
- Evidence: Basis: own knowledge, no web lookup. Bardeen, Bond, Kaiser & Szalay (1986, ApJ 304, 15) derives the three-dimensional Gaussian peak distribution whose curvature function appears algebraically in Eqs. (10)–(12); applying the result to −Φ gives the minima. Lacey & Cole (1993, MNRAS 262, 627) is the merger/formation-history excursion-set work, relevant to Eq. (26). A local citation-key scan found 31 distinct cited keys, all defined, and 32 bibliography entries; the sole uncited entry is Bardeen1986. Lacey & Cole may discuss general Gaussian statistics, but it is not the appropriate attribution for this particular extrema-density formula.
- Correction: Cite `Bardeen1986` for the Gaussian extrema statistics here, alongside the potential-specific derivations already cited. Cite `Lacey1993` where the merger rate is introduced. Exact contents of the cited articles could not be consulted offline.

## Checked and found correct
- Equation (1), differential operator and the matter/Lambda prefactors: starting from d²a_i/dt² = H₀²[Ω_Λ−3Ω_m C_i/(2a³)]a_i and d/dt=aH₀E d/da yields the displayed coefficients. The separate definition of C_i is erroneous (F2).
- Equation (3): the hybrid external shear is continuous at axis turnaround; for small Zel’dovich deformations, expansion of the corrected shape factor gives b_i=(4/5)(λ_i−δ/3) at first order, so the prefactor 5/4 recovers the linear external tide. The post-turnaround growth-factor scaling is internally consistent as the prescribed model.
- Equations (4)–(5): differentiating a_i=a(1−λ_i) with λ_i∝D_+ gives 1−λ_i−λ_i d ln D_+/d ln a; the stated matter-era approximation gives 1−2λ_i.
- Equation (7) and the associated mass radius: angular integration of the three-dimensional Fourier variance yields k²dk/(2π²), and M=(4π/3)ρ_m,0 R³ yields R³=2GM/(Ω_m H₀²). The variance normalization epoch has to match Eq. (6).
- Equation (8): for the adopted axis-wise tensor-virial stopping criterion, physical velocity squared per axis length squared equals −(d²a_i/dt²)/a_i; converting with d/dt=aH₀E d/da reproduces the displayed factor and sign. This check is conditional on the corrected force coefficient.
- Equation (9): the linear contrast grows as D_+ times the initial trace of the deformation tensor; the ellipsoid mass density is ρ_m,0/(a₁a₂a₃), and dividing by ρ_crit(a) gives a³Ω_m(a)/(a₁a₂a₃).
- Equations (10)–(12), conditional on the corrected covariance determinant in F4: let x=ΔΦ/σ₂, D=σ₀²σ₂²−σ₁⁴. The standard Gaussian extrema curvature factor is f(x)=(x³−3x)[erf(√(5/2)x)+erf(√(5/2)x/2)]/2 + √(2/(5π))[(31x²/4+8/5)e^(−5x²/8)+(x²/2−8/5)e^(−5x²/2)]. Factoring exp[−σ₀²ΔΦ²/(2D)] from F₁+F₂ gives 10√(10π)σ₂³ f(x). The remaining exponent is the correct joint Gaussian exponent; the prefactor reduces to σ₂³/[12√6 π^(5/2)σ₁³√D], as obtained from the standard Gaussian peak density with R_*=√3 σ₁/σ₂ and the transformation from normalized height and curvature to Φ and ΔΦ. Thus the two error functions, exponential factors and polynomial coefficients are consistent; the erroneous definition of gamma is the issue.
- Equation (13): each derivative contributes k² to the variance, giving the spectral power k^(2+2j); the squared filter is appropriate.
- Equation (14): the normalized spherical Fourier transform of the interior potential profile (3−r²/R²) on 0≤r≤R is (5/4)∫₀¹dx x²(3−x²)sin(ux)/(ux), which integrates to the displayed expression. Its u→0 limit is 1. This checks the interior, truncated window, not the Fourier transform of an infinite exterior 1/r tail. The central potential of a uniform density perturbation satisfies Φ_l=−ΔΦ R²/2, giving the stated R.
- Equations (16)–(17): the Heaviside restriction is the appropriate integral over positive Laplacians exceeding the collapse threshold, and the prefactor of the critical Laplacian follows from the comoving Poisson equation. Eq. (15) is inconsistent with this correct prefactor.
- Equation (18): the central ellipsoid potential is −3GM I/(4R_pk), where I is the displayed integral. The linear sphere central potential is −3Ω_m H₀² R_pk² δ_l(a_v)/(4a_v). Substitution of GM/R_pk=Ω_m H₀²R_pk²/2 and δ_l=δ₀D_+(a_v)/D_+(a₀) gives the displayed ratio. For a sphere I=2/a_i.
- Equation (21): the fully ionized hydrogen/helium particle count per proton mass is 2X_p+3Y_p/4, so the formula is correct; its numerical evaluation is not (F14).
- Equation (22): the absolute derivative is the correct one-dimensional change of variables for a differentiable one-to-one chosen mean mapping and the stated temperature conversion. It is not an exact joint marginalization (F6), and the physical virial justification of Eq. (20) is erroneous (F7).
- Equation (23): the gain-minus-loss signs are correct for redistributing temperatures, conditional on well-defined correction integrals; the specific gain and loss formulae have the problems in F8–F9.
- Equation (26): the instantaneous forward constant-barrier excursion-set formula, its signs, normalization and Jacobians agree with the independent derivation in the prior-work finding. Its priority claim and zero-mass integral are separate problems.
- Equation (27): dt/dz=−1/[H₀(1+z)E(z)], so the lookback duration over the earlier-redshift interval is positive and correctly given.
- Equation (28): the geometric mean radius is R_pk(a₁a₂a₃)^(1/3); the sound speed is √(γ_ad k_BT/(μm_p)) for a monatomic ideal gas with γ_ad=5/3.
- Equation (29): combining the central ellipsoid potential with the paper’s Eq. (20) gives k_BT=μm_p GM I/(4R_pk)=μm_p(Ω_m H₀²G²M²/128)^(1/3)I. The coefficient 128 and dimensions are correct within that model.
- Equation (30): for the prescribed idealization that infalling mass ΔM deposits −ΔM⟨Φ⟩ into gas of mass M (or a common gas fraction in both), equating it to (3/2)M k_BΔT/(μm_p) gives the stated positive temperature increment. It vanishes as ΔM→0; the assumed thermalization is a model choice.
- Equation (31): inserting the boundary coordinates x_j=R_pk a_j n_j into the interior homogeneous ellipsoid potential and averaging n_j² over uniform directions of the parameterizing unit sphere gives ⟨n_j²⟩=1/3 and the displayed expression. In the spherical limit I=2/A and a_j²∫₀∞(A²+τ)^(-5/2)dτ=2/(3A), giving ⟨Φ⟩=−GM/(R_pk A), as required. This is a direction-parameterized surface average, not independently established as a physical-area-weighted average for a nonspherical surface.
- Table 1: h=0.72 corresponds to H₀=72 km s⁻¹ Mpc⁻¹; Ω_m+Ω_Λ=0.26+0.74=1; 1.2 h⁻¹ Gpc=1200 h⁻¹ Mpc; 2×960³=1,769,472,000 total particles. The initial gas particle mass computed from the stated Ω_b and box volume is 2.38508×10¹⁰ h⁻¹ M_sun, consistent to the precision of the input parameters with 2.38×10¹⁰. All other printed independent input parameters agree with their repetitions in the text, where given; the DM mass is the exception (F10).
- Equations (32)–(33): ideal monatomic-gas specific energy u=3k_BT/(2μm_p) gives Eq. (32), and Eq. (33) is the correctly normalized mass average.
- Equations (34)–(35): the simplified density-squared weighting (explicitly distinguished from cooling-function weighting) and standard spectroscopic-like T^(1/4)/T^(−3/4) expression are dimensionally consistent and recover T for an isothermal gas.
- Equations (36)–(38): replacing dV by m_i/ρ_i in Eqs. (33)–(35) produces every summation factor and exponent exactly.
- Equation (39) and Table 2: all five tabulated T₀ values are positive, all b values positive and less than 1; the inverse T_mw=3 keV (T_sl/T₀)^(1/b) exists and the derivative is T_mw/(b T_sl). The pivot gives T_sl=T₀ in each row. T₀ is close to 3 keV at z>0: the fractional differences in redshift order are 6.97%, 2.83%, 2.03%, 1.70%, 2.50%. The fitting parameters and errors are independent empirical entries, not recomputable from the other columns; the nonmonotone b trend and residual discrepancy are reported separately.
- Section 4, temperature-function rescaling: the additional absolute inverse-temperature Jacobian stated in the text is correct for the deterministic relation in Eq. (39).
- Section 5.1: converting 8.14 sr to square degrees gives 8.14(180/π)²=26,722.0437 deg², agreeing with the quoted 26,722. The sample sizes sum to 49+36=85. The observational flux and luminosity thresholds and redshift/temperature coverage cannot be independently verified against the catalogue.
- Equation (40): the relation has correct dimensions, pivot normalization M₅₀₀=M₀/E(z) at T=5 keV, and a plausible near-self-similar temperature exponent (self-similar prediction 3/2). Its measured coefficients require the cited data for independent verification.
- Equations (41), (47): for a Poisson point process with intensity λ and expected count N, −2ln L=2(N−∑ln λ_i) up to parameter-independent constants. Independent subsample likelihoods multiply, giving the sum in Eq. (47). This verifies the algebra, not the inconsistent intensity/normalization identified in F12.
- Equation (42): the written Gaussian is normalized on the real line for σ_T>0. Its use as a predictive cluster distribution has the separate problem in F11.
- Equation (43): partial derivatives of T_sl with respect to T₀ and b are T_sl/T₀ and T_sl ln(T_mw/3 keV), giving the stated quadrature formula for independent small parameter errors. The full five-row numerical evaluation at the pivot confirms σ_T=ΔT₀ in each case. This is not the intrinsic cluster scatter.
- Equation (44): integrating the selected latent intensity over redshift and latent temperature gives an expected number if these are the actual selection limits. Units are correct: volume per redshift times temperature abundance times dT dz gives a count. It is not the matching normalization for Eq. (45) in general (F12).
- Equation (46): q is the correctly normalized Gaussian measurement kernel on the real line for σ_i>0.
- Equation (48): the chi-square CDF prescription is correct in the usual likelihood-ratio asymptotic regime; the numerical 95% threshold is wrong (F13).
- Figures 1–4 captions: the five-redshift descriptions, temperature definitions, core excision and Eq. (39) rescaling agree with Sections 3–4. Figure 5 caption and Sections 5–7 agree on the comparison, sample and nominal contour labels; the incorrect threshold is reported separately. The figure panels themselves are unavailable.
- Bibliography and cross-references: automated parsing located 31 distinct cited bibliography keys and 32 defined keys; all cited keys resolve. All LaTeX ref/eqref targets resolve. The uncited Bardeen1986 entry and apparent misattribution are addressed in the citation finding. The remaining citations were screened for topical plausibility on the basis of their author/year, supplied bibliographic details, context and known literature; none is identified as a demonstrable additional mismatch without external verification.
- Abstract, Sections 6–7: the qualitative reported directions of the cosmological-parameter shifts and the stated 1σ versus 2σ comparison are mutually consistent in wording; the underlying results and actual plotted confidence levels are not independently validated.

## Summary
The source contains multiple demonstrable mathematical and numerical errors, including the ellipsoidal shear and eigenvalue expressions, the Gaussian covariance and potential-spectrum normalization, the merger integrals, and the two-parameter confidence threshold. The dark-matter particle mass is inconsistent with the simulation density and selection cut, and the likelihood does not consistently propagate the reported temperature dispersion and measurement errors. Several further local inconsistencies and an erroneous merger-rate priority claim are identified, while many of the remaining equations are algebraically correct within their stated assumptions. The report distinguishes errors in the printed manuscript from errors that may or may not have entered the unavailable implementation; without the figures, catalogues, numerical code or external literature, the magnitude of the resulting cosmological bias and the actual contour coverage cannot be independently determined.
