# Review of paper_B.tex

## Run information
- Model: GPT-6.2 (exact build identifier unavailable)
- Web search used: yes
- Code execution used: yes (Python, including SciPy, for numerical checks and source/reference cross-checks)
- Parts not checked or only partly checked: All seven numbered sections, all 48 numbered equations, both tables, all five figure captions, the abstract, conclusions and bibliography were inspected. There are no appendices or long data tables in this source. Figure images, simulation particle data, fitted cluster catalogue, cosmology-dependent search-volume grids, analysis code and likelihood grids are unavailable; therefore the numerical temperature functions, fit coefficients, RMS residuals, confidence contours and final cosmological agreement cannot be independently reproduced. The citation audit checked every citation key and assessed the references for relevance, but only selected works were verified against original literature; the full contents of all 32 references were not independently examined. Prior-art checking concentrated on the explicit first-derivation claim in Eq. (26). Incidental search results pointing to other versions of the reviewed manuscript were disregarded; none was opened or used as evidence.
- Assumptions: The supplied LaTeX is authoritative. Equations are evaluated as written, not as potentially corrected in unavailable software. Temperatures quoted in keV mean k_B T expressed in energy units; power spectra use the standard comoving Fourier convention and spectral moments defined by Eqs. (7) and (13). Particle masses refer to the initial equal-number gas and dark-matter particle populations. Confidence thresholds are assessed under the chi-square likelihood-ratio approximation explicitly adopted in the manuscript. Severity refers to the written mathematical model and its potential scientific effect, not proof that the implementation contained the same errors. This report is in English, matching the manuscript and requested template.

## Findings

### F1
- Location: Eq. (2), Section 2.1
- Category: equation
- Severity: major (affects results or conclusions)
- Confidence: high
- Quote: `b_i(a)=a_1(a)\,a_2(a)\,a_3(a)\int_0^\infty\frac{\dd\tau}{[a_i^2(a)+1]\prod_{k=1}^3[a_k^2(a)+1]^{1/2}}-\frac{2}{3}`
- Problem: The integrand has no dependence on the integration variable. The internal shear diverges for every ellipsoid with positive finite axes, making Eqs. (1), (3) and (8) unusable as printed.
- Evidence: For fixed a, the integrand is a strictly positive constant, so its integral from zero to infinity is infinite. The homogeneous-ellipsoid shape coefficient is instead A_i = a_1 a_2 a_3 ∫₀^∞ dτ / [(a_i²+τ)∏_k(a_k²+τ)^(1/2)]. It satisfies ∑A_i=2 and b_i=A_i−2/3. For equal axes s, A_i=s³∫₀^∞(s²+τ)^(-5/2)dτ=2/3, hence b_i=0, as required by spherical symmetry. This is also the expression in Angrick & Bartelmann (2012), Eq. (14), [earlier work](https://arxiv.org/html/1102.0458).
- Correction: Replace both occurrences of `+1` in the integrand by `+\tau`. Verify that the implemented collapse model used the convergent formula.

### F2
- Location: Eq. (1), definition of C_i immediately following the equation; also Eq. (8)
- Category: equation
- Severity: major (affects results or conclusions)
- Confidence: high
- Quote: `C_i\equiv(1+\delta)/3+b_i/2+\lambda_\ext`
- Problem: The internal shear term is missing a factor of the overdensity δ for the stated ellipsoidal perturbation model. This changes both the axis dynamics and the virialization condition through C_i.
- Evidence: For a uniform density excess ρ_b δ, the peculiar gravitational acceleration along axis i is −2πGρ_b δ A_i R_i, where A_i=2/3+b_i (see F1). Adding the isotropic background term −4πGρ_b R_i/3 and the external tidal term gives −4πGρ_b[(1+δ)/3+δ b_i/2+λ_ext,i]R_i. With da/dt=aH₀E, transforming to a as independent variable gives Eq. (1)'s prefactors but not its printed C_i. Independently, the cited Angrick & Bartelmann (2010), [arXiv:1001.4984, Eq. (2), printed page 2](https://arxiv.org/pdf/1001.4984), has δ multiplying b_i/2 in its time-domain equation, although its later C_i definition also drops the factor. The discrepancy is therefore demonstrable without presuming which version of the model was actually coded.
- Correction: Use C_i=(1+δ)/3+δ b_i/2+λ_ext,i consistently in Eqs. (1) and (8) if using the cited density-excess model; recheck all downstream collapse results.

### F3
- Location: Section 2.2, definition following Eq. (13), affecting Eqs. (10)–(12)
- Category: equation
- Severity: major (affects results or conclusions)
- Confidence: high
- Quote: `\gamma\equiv\sigma_0\sigma_2-\sigma_1^2`
- Problem: The covariance determinant used by the minimum-density distribution is defined incorrectly. The printed definition makes the exponents dimensionful and the normalization incorrect.
- Evidence: From Eq. (13), ⟨Φ²⟩=σ₀², ⟨(ΔΦ)²⟩=σ₂² and ⟨ΦΔΦ⟩=−σ₁², since a Laplacian multiplies a Fourier mode by −k². The covariance matrix of (Φ,ΔΦ) has determinant γ=σ₀²σ₂²−σ₁⁴. Its inverse gives the Gaussian exponent −[σ₂²Φ²+2σ₁²ΦΔΦ+σ₀²(ΔΦ)²]/(2γ). For example, rescaling Φ→cΦ scales each σ_j by c, the exponent numerator by c⁴, and the printed γ only by c², so the exponent incorrectly changes with a change of units. The correct γ scales as c⁴. The cited earlier derivation, Angrick & Bartelmann (2009), [Eq. (11)](https://arxiv.org/html/0802.1680), explicitly uses the determinant.
- Correction: `\gamma\equiv\sigma_0^2\sigma_2^2-\sigma_1^4`.

### F4
- Location: Eq. (15)
- Category: equation
- Severity: major (affects results or conclusions)
- Confidence: high
- Quote: `P_\Phi(k)=\frac{3}{2}\frac{\Omega_\rmn{m}^2}{a^2}\frac{H_0^4}{k^4}P_\delta(k).`
- Problem: The factor 3/2 is the amplitude coefficient from Poisson's equation, not the power-spectrum coefficient.
- Evidence: Equation (17) itself implies ∇²Φ=(3/2)H₀²Ω_m δ/a. Fourier transformation gives Φ(k)=−(3/2)H₀²Ω_m δ(k)/(ak²). Squaring to calculate a power spectrum gives P_Φ=(9/4)H₀⁴Ω_m² P_δ/(a²k⁴). The printed P_Φ is 2/3 of the required power; all potential spectral standard deviations would be smaller by √(2/3)=0.81650 if evaluated literally. This is particularly consequential for the exponential abundance of rare potential minima. Angrick & Bartelmann (2009), [Eq. (23)](https://arxiv.org/html/0802.1680), confirms the correct factor.
- Correction: Replace `\frac{3}{2}` by `\frac{9}{4}`.

### F5
- Location: Eqs. (19) and (22), Section 2.2
- Category: equation
- Severity: major (affects results or conclusions)
- Confidence: high
- Quote: `we marginalize over the dependence on $\Delta\Phi$ by` ; `n(T\stackrel{\eqref{eq:virTheorem}}{\rightarrow}\Phi_\rmn{nl}` ; `\frac{\dd \Phi_\rmn{nl}}{\dd T}`
- Problem: The proposed averaging and subsequent one-dimensional change of variables do not perform the stated marginalization of the joint distribution. They discard the dependence of the transformation Jacobian on the Laplacian, which the manuscript explicitly says is present.
- Evidence: Set x=Φ_l, u=ΔΦ, y=Φ_nl=g(x,u), and F(x,u)=tilde n(x,u) times the collapse step function. For a monotone map at fixed u, the transformed joint density is F(x(y,u),u)|∂x/∂y|. Thus the exact conditional mean of x at fixed y has this Jacobian in both numerator and denominator, whereas Eq. (19) omits it. The exact marginal density is n_y(y)=∫du F(x(y,u),u)|∂x/∂y|. Eq. (22) instead evaluates the entire x-marginal at one averaged inverse x and differentiates that average. These operations are not interchangeable. Counterexample: let u have two equally weighted populations, each with a uniform x distribution on [−1,0]; take y=x for one and y=2x for the other. The correct y-density for −1<y<0 is (1/2)·1+(1/2)·(1/2)=0.75. Its conditional mean x is 5y/6, not the un-Jacobian-weighted average 3y/4. Moreover, for −2<y<−1 the correct density is 0.25, but Eq. (22) would give n_x(y/2)|d(y/2)/dy|=1/2, since only the y=2x branch contributes to the average and the original x-marginal is unity. Thus Eq. (22) fails even in this simple case. The exact marginalization must precede any substitution of an average relation. This is a mathematical discrepancy, not an assertion that the approximation necessarily fails numerically for the authors' catalogue.
- Correction: Use n_vir(T)=|dΦ_nl/dT|∫₀^∞dΔΦ F(Φ_l(Φ_nl,ΔΦ),ΔΦ)|∂Φ_l/∂Φ_nl|, summing over roots if necessary. Alternatively explicitly describe Eqs. (19) and (22) as an uncontrolled deterministic approximation, not an exact marginalization or exact abundance transformation.

### F6
- Location: Eq. (20) and Section 4, connection to the mass-weighted temperature
- Category: equation
- Severity: major (affects results or conclusions)
- Confidence: high
- Quote: `The non-linear potential depth can be related to an X-ray temperature $T$ via the virial theorem if we average over` ; `For particles near the centre, this yields` ; `k_\rmn{B}T=-\frac{1}{3}\mu m_\rmn{p}\Phi_\rmn{nl}`
- Problem: Equation (20) does not follow from the virial theorem for particles in an extended halo. The force virial is not the central potential energy. The relation is later identified with the mass-weighted temperature, even though it does not yield that temperature in the homogeneous spherical limit of the paper's own halo model.
- Evidence: The orbit virial theorem is 2⟨K⟩=m⟨r·∇Φ⟩. The identity r·∇Φ=−Φ holds for a Kepler potential, not inside a homogeneous ellipsoid. For a homogeneous sphere of mass M and radius R with potential zero at infinity, Φ(r)=−3GM/(2R)+GMr²/(2R³) and r·∇Φ=GMr²/R³. A small circular orbit at r≪R has v²=GMr²/R³→0 while −Φ(0)=3GM/(2R) remains finite. More generally, for a self-gravitating uniform sphere with isotropic virialized random velocities and no surface-pressure term, W=−3GM²/(5R), 2K=−W, and K=3Mk_BT/(2μm_p) give k_BT=μm_pGM/(5R). Eq. (20) instead gives μm_pGM/(2R), a factor 2.5 larger. The earlier Angrick & Bartelmann (2009), [Section 6](https://arxiv.org/html/0802.1680), also acknowledges that using the minimum rather than an averaged potential requires a correction. That acknowledgment does not establish a universal conversion factor.
- Correction: Treat Eq. (20) as a phenomenological temperature–potential calibration, or derive a relation using the force virial and an explicit gas/halo distribution, boundary-pressure and equilibrium assumptions. The factor appropriate for actual clusters cannot be determined from the source alone.

### F7
- Location: Eq. (24), mass integrand; Eqs. (23)–(25), population definition
- Category: equation
- Severity: major (affects results or conclusions)
- Confidence: high
- Quote: `\int_0^\infty\dd M\, n[T_\rmn{vir}(M,z'),z']` ; `n(T,z)=n_\rmn{vir}(T,z)+n_+(T,z)-n_-(T,z)`
- Problem: A number density per temperature is integrated over mass without the necessary Jacobian. Therefore the added population has the wrong units for addition to n_vir(T,z) and n_−(T,z).
- Evidence: Write [n(T)]=L⁻³ Θ⁻¹, where Θ is a temperature unit. Equation (26) has [p]=M⁻¹ per unit redshift, and the Dirac delta in Eq. (24) has [δ_D]=Θ⁻¹. The integrations over ΔM and redshift cancel the rate's differential units, but the additional dM makes [n_+]=L⁻³ M Θ⁻² rather than L⁻³ Θ⁻¹. A change of variable T'=T_vir(M,z') requires n_vir(T',z') |∂T'/∂M| dM. At zero boost, integrating the correctly transformed mass density against δ_D(T−T_vir(M)) returns n_vir(T); the printed integrand returns n(T)/|∂T_vir/∂M|. There is also a notational inconsistency: the prose says the correction starts from n_vir, while both integrals use n, defined in Eq. (23) as the already corrected abundance. As written this is an implicit equation rather than the stated first-order correction of the virial population.
- Correction: Replace the factor in Eq. (24) by `n_\rmn{vir}[T_\rmn{vir}(M,z'),z']\left|\partial T_\rmn{vir}(M,z')/\partial M\right|` for the stated first-order model, and use n_vir in Eq. (25) as well. If a self-consistent implicit evolution is intended instead, specify it; the Jacobian remains necessary.

### F8
- Location: Eqs. (24)–(26), lower merger-mass limits
- Category: equation
- Severity: major (affects results or conclusions)
- Confidence: high
- Quote: `\int_0^{M(T,z')}\dd\Delta M\, n(T,z')\,p[M(T,z'),\Delta M, z']` ; `\int_0^\infty \dd\Delta M`
- Problem: The gain and loss integrals are individually divergent with the instantaneous merger rate used in this paper. Equation (23) is consequently an undefined difference of infinities if evaluated literally.
- Evidence: For smooth decreasing S(M) with A=−S′(M)>0, S₁−S₂=AΔM+O(ΔM²), S₂→S₁, and the exponential in Eq. (26) tends to 1. The derivative factor tends to A|ω′(z)|, so p(M,ΔM,z)~|ω′(z)|/(√(2π A) ΔM^(3/2)). Thus ∫_ε^M p dΔM contains a term 2|ω′|/(√(2π A ε)), divergent as ε→0. For a nonzero cluster abundance and nonzero redshift interval, Eq. (25) is divergent. Because Eq. (30) gives ΔT=O(ΔM), the zero-boost limit also produces the corresponding divergence in the properly Jacobian-weighted Eq. (24). Even cancellation of the leading divergences requires the Jacobian in F7 and compatible gain/loss domains. No finite lower mass or common-limit prescription appears in the source.
- Correction: Introduce and justify a finite minimum merger mass, or construct the gain-minus-loss integral with a common regularization and prove the existence of its limit. A correctly Jacobian-weighted differential gain-minus-loss formulation may cancel the leading singularity for smooth distributions; evaluating two divergent integrals separately cannot.

### F9
- Location: Eqs. (42)–(44), Section 5.2, compared with Table 2 and Section 4
- Category: equation
- Severity: major (affects results or conclusions)
- Confidence: high
- Quote: `\sigma_T=T_\rmn{sl}^\rmn{500,\,cut}(T_\rmn{mw}^{200})\sqrt{\left(\frac{\Delta T_0}{T_0}\right)^2+` ; `The rms of the deviations of individual clusters from the fitting relation \eqref{eq:Trelation} is with 0.31~keV largest for $z=0$ and with 0.12~keV smallest for $z=2$`
- Problem: The conditional distribution of individual spectroscopic-like temperatures given mass-weighted temperature uses only the uncertainty in the fitted mean relation, rather than the intrinsic scatter of individual temperatures about that relation. The two quantities are not interchangeable. Uncertainty in common fitted coefficients is also correlated between clusters, not an independent temperature error for each halo.
- Evidence: For T_mw=3 keV, Eq. (43) reduces exactly to σ_T=ΔT₀. Table 2 then gives σ_T=0.003, 0.005, 0.007, 0.012, and 0.023 keV in ascending redshift order. By contrast, the reported RMS residuals at the endpoints are 0.31 and 0.12 keV (Section 7 gives the alternative low-redshift value 0.21 keV; see F17). At the low-redshift pivot the quoted overall residual RMS is approximately 103 times the quoted parameter error (or 70 times using the conclusion's value). These comparisons do not assume that intrinsic scatter is constant at all temperatures; they establish that uncertainty in the mean relation cannot represent the individual residual distribution reported by the authors. If T₀ and b are uncertain common coefficients, their covariance contribution to Var(T) is 2T² ln(T_mw/3)Cov(T₀,b)/T₀, omitted by Eq. (43) unless they are uncorrelated. Furthermore, for a locally exponential abundance n(T)∝exp(−βT), convolution with a constant Gaussian residual of width s gives n_conv/n=exp(β²s²/2), illustrating why residual scatter matters at the steep high-temperature end. This is an analytical example, not an estimate of the actual contour shift.
- Correction: Use the intrinsic conditional residual distribution estimated from the simulation in p(T|T_mw,z), in addition to appropriate measurement errors. Propagate uncertainty in T₀ and b as common nuisance parameters, retaining their covariance where nonzero. The intrinsic residual distribution and covariance are not supplied, so the corrected constraints cannot be calculated from this manuscript.

### F10
- Location: Eqs. (44)–(46), Section 5.2
- Category: equation
- Severity: major (affects results or conclusions)
- Confidence: high
- Quote: `\frac{\dd V_\rmn{low|high}}{\dd z}(T_i,z_i)` ; `\int\dd T_\rmn{mw}^{200}\int\dd T\,n(T_\rmn{mw}^{200})\,p(T|T_\rmn{mw}^{200})\,q(T_i|T)`
- Problem: The selection volume is evaluated at the noisy measured temperature outside the measurement-error convolution, while Eq. (44) normalizes the counts using the volume at the latent temperature. These are inconsistent definitions of the Poisson point-process intensity for a mass-dependent search volume.
- Evidence: Define A(T,z)=dV/dz(T,z), f(T,z)=∫n(T_mw,z)p(T|T_mw,z)dT_mw, and q(T_obs|T) as in Eq. (46). The detected intensity for a measurement is λ(T_obs,z)=∫A(T,z)f(T,z)q(T_obs|T)dT, since A is supplied as a function of mass and mapped to latent T through Eq. (40). The manuscript uses A(T_obs,z)∫f(T,z)q(T_obs|T)dT instead. In general these differ: for A(T)=T and a population at true T*=4 keV, the correct intensity is proportional to 4q(T_obs|4), while the printed expression is T_obs q(T_obs|4). If there is a measured-temperature window, the expected number is ∫_window dT_obs∫dT A(T,z)f(T,z)q(T_obs|T), which is not the un-convolved Eq. (44). The error disappears for perfect temperature measurements or suitable constant selection with integration over the full measured range, neither of which is the stated general formulation.
- Correction: Put A(T,z_i) inside the latent-T integral in Eq. (45), and use the same selection and measurement model in the total expected count in Eq. (44). If the intended selection is instead explicitly in observed temperature, consistently normalize that alternative observed-space intensity.

### F11
- Location: Section 5.1, low-redshift sample temperature range; Section 5.2, Eq. (44) integration limits
- Category: numerical claim
- Severity: major (affects results or conclusions)
- Confidence: high
- Quote: `$2.61\ \text{keV}<T<14.72\ \text{keV}$` ; `The integral` ; `boundaries depend on the subsample and are given in Sect.~\ref{subsec:sample} for $z$ and $T$.`
- Problem: The low-redshift minimum temperature is wrong for the cited 49-object sample. Moreover, the sample's observed extrema are used as model integration limits despite being neither the sample's flux-selection criterion nor a prespecified temperature-selection window.
- Evidence: Web lookup: Vikhlinin et al. (2009), ApJ 692, 1033, [Table 2, row S 1101, column (5), and Section 2.2](https://arxiv.org/pdf/0805.2207), lists T_X=2.44±0.08 keV for S 1101, at z=0.0564 and flux 1.46×10⁻¹¹ erg s⁻¹ cm⁻². It meets the stated flux and redshift cuts; 2.61 keV is the temperature of A 4038, not the sample minimum. The cited selection in Section 2.2 is by flux and z>0.025, not by these observed temperature extrema. The high-redshift selection in Section 2.1 is likewise by flux/redshift. Consequently the expected number in Eq. (44) excludes some legitimate detections and does not normalize the sample selection described in Section 5.1. In particular S 1101 lies below the printed lower limit, yet Eq. (41) says the sum extends over all sample members. If the authors instead intended to exclude S 1101, their claim of using all 49 objects requires modification.
- Correction: Report the actual low-redshift temperature range, 2.44–14.72 keV, with inclusive extrema when describing the data. Use the genuine survey selection domain (or a separately specified temperature cut applied consistently to both data and likelihood), not extrema determined by the observed catalogue. Re-evaluate the fit.

### F12
- Location: Section 5.2, paragraph after Eq. (48); Section 6 and Figure 5 caption
- Category: numerical claim
- Severity: major (affects results or conclusions)
- Confidence: high
- Quote: `For 68 per cent confidence and $p=2$, it follows that $t=2.3$, while for 95 per cent confidence, $t=4.605$.` ; `$C=C_\rmn{min}+4.605$`
- Problem: 4.605 is the 90%, not the 95%, chi-square threshold for two parameters. Thus the stated construction of the outer confidence contour is wrong, with direct consequences for the claimed level of agreement with Planck.
- Evidence: For p=2, the chi-square CDF is F(t)=1−exp(−t/2). Hence F(4.605)=0.89999149 and t_95=−2 ln(0.05)=5.99146455. SciPy `chi2.ppf([0.68,0.95],2)` returns [2.27886857, 5.99146455]. The value 2.3 is an acceptable rounding for the usual joint 1σ (68.27%) contour. If a literal Gaussian 2σ joint coverage of 95.45% is intended, the corresponding threshold is about 6.18, not 4.605. The result follows directly from Eq. (48), independently of any external source. The figure is unavailable, so whether the incorrect threshold was used in the plotted result cannot be established.
- Correction: Use C=C_min+5.9915 for the joint 95% contour and reconsider the reported 2σ comparison. The stated 68% threshold is not the error.

### F13
- Location: Table 1, dark-matter particle mass; Section 3, numerical setup; Section 4, particle-count cut
- Category: consistency
- Severity: major (affects results or conclusions)
- Confidence: high
- Quote: `$m_\rmn{dm}$       & $1.371\times10^{11}$` ; `$M_\rmn{DM}>1.17\times10^{13}\ h^{-1}\ \rmn{M}_\odot$` ; `The cut in mass corresponds to the requirement of` ; `having a halo that consists of at least 100 particles.`
- Problem: The dark-matter particle mass is inconsistent both with the box's cosmological mass budget and with the stated 100-particle cut.
- Evidence: The box volume is (1200 h⁻¹ Mpc)³ and there are 960³ particles of each species. Using ρ_crit,0=2.77536627×10¹¹ h² M_sun Mpc⁻³, the total mass per one dark-matter/gas particle pair at Ω=1 is ρ_crit,0 L³/960³=5.420637246×10¹¹ h⁻¹ M_sun. Therefore m_dm=(0.26−0.044)×5.420637246×10¹¹=1.170857645×10¹¹ h⁻¹ M_sun. The corresponding gas mass is 2.385080388×10¹⁰ h⁻¹ M_sun, compatible with the printed gas mass within rounding of Ω_b. The printed m_dm is about 17.1% too large and, together with the gas mass, implies Ω_m=0.29683 instead of 0.26. Separately, 1.17×10¹³/(1.371×10¹¹)=85.34, not 100; 100 printed DM particle masses give 1.371×10¹³. The cosmology-consistent mass gives 100m_dm=1.17086×10¹³, in agreement with the stated cut. Python calculations confirm all values. This strongly suggests a transcribed particle mass, but the actual simulation parameters cannot be verified without its files.
- Correction: Most likely replace 1.371×10¹¹ by approximately 1.171×10¹¹ h⁻¹ M_sun in both Table 1 and Section 3. If 1.371×10¹¹ was actually used, the box parameters or cosmology and the mass threshold must instead be corrected, and their impact on the simulation comparison assessed.

### F14
- Location: Eq. (6), explanatory paragraph in Section 2.1
- Category: consistency
- Severity: major (affects results or conclusions)
- Confidence: high
- Quote: `we implicitly used that the most probable values for the initial ellipticity` ; `and the prolaticity are the best choices to describe a statistical average of haloes with mass $M$.`
- Problem: The eigenvalues in Eq. (6) yield neither the most probable ellipticity asserted in the text nor the mean ellipticity used in the cited statistical prescription.
- Evidence: For e=(λ₁−λ₃)/(2δ), Eq. (6) gives e=σ/(√(10π)δ), p=0. The algebra exposes a factor-of-three discrepancy relative to the mean prescription: the usual Gaussian-shear conditional distribution is g(e,p|δ)∝e(e²−p²)exp[−(5/2)(δ/σ)²(3e²+p²)], whose mean e is 3σ/(√(10π)δ) and joint mode is e=σ/(√5 δ), p=0. For p=0, differentiating log g gives 3/e−15(δ/σ)²e=0. Therefore the printed Eq. (6) gives neither the mean nor the mode: e_print/mean=1/3 and e_print/mode=1/√(2π)=0.39894. Web lookup: Angrick & Bartelmann (2010), [Eqs. (18), (21), (23)–(25)](https://arxiv.org/html/1001.4984), gives the correct mean in Eq. (21) but its later eigenvalue substitutions also omit the factor of three. Angrick & Bartelmann (2012), [Eq. (17)](https://arxiv.org/html/1102.0458), states the correct mean ellipticity. The textual description is not compatible with Eq. (6), independently of that earlier inconsistency.
- Correction: If the intended approximation is the mean ellipticity, use λ₁,₃=δ/3±3σ/√(10π) and describe the choice as the mean; if the intended approximation is the joint mode, use λ₁,₃=δ/3±σ/√5 and retain the description of most probable values. λ₂=δ/3 in both cases. This changes the initial shear if Eq. (6) was used literally, so the collapse calculations should be checked.

### F15
- Location: Section 5.1, Eq. (40) and its use to convert the survey volume
- Category: citation
- Severity: minor (wrong, but with local effect)
- Confidence: high
- Quote: `To convert it to a function of temperature, we used the best-fitting values of` ; `the mass--temperature relation of \citet{Vikhlinin2009}`
- Problem: The cited numerical normalization and slope are correctly copied, but the conversion ascribed to the source omits the distinction between relaxed and unrelaxed clusters that is part of the cited mass calibration. The text applies the relation indiscriminately to a sample containing mergers.
- Evidence: Web lookup: Vikhlinin et al. (2009), [Table 3 and Sections 4.1.3–4.1.4](https://arxiv.org/pdf/0805.2207), calibrate M₀=3.02×10¹⁴ h⁻¹ M_sun and α=1.53 on relaxed objects, and explicitly multiply temperature-based masses for unrelaxed objects by 1.17. They also report intrinsic scatter in temperature-based mass estimates of approximately 20%. Their Tables 1 and 2 mark many objects as mergers. Applying Eq. (40) at T=5 keV and z=0 gives 3.02×10¹⁴ h⁻¹ M_sun for every object, whereas the source's prescription gives 3.5334×10¹⁴ h⁻¹ M_sun for an unrelaxed object. The printed formula is correct for its calibrated class; the discrepancy concerns its stated application to the full sample, not the coefficient transcription. A deterministic relaxed-cluster approximation could be used for a proof of concept, but it does not reproduce the cited calibration for all sample members.
- Correction: State the relaxed-cluster calibration explicitly; incorporate the morphology dependence and intrinsic mass–temperature scatter in converting the volume, or identify the omission as an approximation. The quantitative effect of this approximation on the survey volume cannot be assessed without the supplied grid.

### F16
- Location: Eq. (26), Section 2.3, claim immediately following the equation
- Category: prior work
- Severity: minor (wrong, but with local effect)
- Confidence: high
- Quote: `which we derive here for the first time`
- Problem: The instantaneous extended Press–Schechter merger rate is not a new derivation. It was published by Lacey & Cole (1993); Eq. (26) is its expression in variance and redshift variables.
- Evidence: Web lookup: Lacey & Cole (1993), MNRAS 262, 627–649, [DOI:10.1093/mnras/262.3.627](https://doi.org/10.1093/mnras/262.3.627), derive the instantaneous merger rate in Eq. (2.18), also explicitly identified as that equation in [Fakhouri & Ma (2008), Section 4](https://academic.oup.com/mnras/article/386/2/577/1053955?login=false). The finite-step conditional probability from Lacey & Cole is reproduced by the authors' own earlier Angrick & Bartelmann (2012), [Eq. (25)](https://arxiv.org/html/1102.0458). In its notation set ω₁=ω+dω, ω₂=ω, and divide by dω. The prefactor ω₂(ω₁−ω₂)/ω₁ becomes dω to first order, while the exponent tends to −ω²(S₁−S₂)/(2S₁S₂). Multiplying by |dS₂/dΔM| and |dω/dz| yields precisely Eq. (26), including its normalization 1/√(2π). Thus the stated result is already implicit in and equivalent to the published instantaneous rate. The particular use of a redshift-dependent abundance in the present temperature-boost model is a separate issue and is not challenged by this finding.
- Correction: Attribute the instantaneous rate to Lacey & Cole (1993), and say that it is obtained by taking the infinitesimal-step limit and changing variables to ΔM and z. Remove the first-derivation claim.

### F17
- Location: Section 7, conclusion item 3, compared with Section 4
- Category: consistency
- Severity: minor (wrong, but with local effect)
- Confidence: high
- Quote: `The rms of the deviations of individual clusters in the simulation from the above relation reaches from 0.12~keV at $z=2$ to 0.21~keV at $z=0$.` ; `The rms of the deviations of individual clusters from the fitting relation \eqref{eq:Trelation} is with 0.31~keV largest for $z=0$`
- Problem: The low-redshift RMS of the same fitted relation is reported as both 0.21 and 0.31 keV.
- Evidence: Difference 0.31−0.21=0.10 keV; 0.31/0.21=1.476. The two values cannot be reconciled by rounding to two decimal places. Both statements concern the residuals of individual clusters at z=0. The value 0.12 keV at z≈2 is consistent.
- Correction: Verify the z=0 residual RMS against the fit catalogue and use the same value in both places. The correct value cannot be inferred from Table 2, which contains errors on fitted parameters rather than residual scatter.

### F18
- Location: Section 2.2, following Eq. (21)
- Category: numerical claim
- Severity: minor (wrong, but with local effect)
- Confidence: high
- Quote: `$X_\rmn{p}=0.76$ and $Y_\rmn{p}=1-X_\rmn{p}$ are the primordial hydrogen and helium mass fractions, respectively, so that $\mu\approx 0.63$.`
- Problem: The stated mean molecular weight does not follow from the immediately preceding equation and abundances.
- Evidence: Equation (21) gives μ=1/[2(0.76)+(3/4)(0.24)]=1/1.70=0.588235294, i.e. about 0.59. The printed 0.63 is 7.1% larger. At fixed potential Eq. (20) and Eq. (29) would therefore overestimate T by 7.1% if the printed numerical value rather than Eq. (21) were used; at fixed T the sound speed in Eq. (28) would be lower by a factor √(0.588235/0.63)=0.9663. Angrick & Bartelmann (2009), Section 4.1, independently uses μ≈0.59 for fully ionized primordial gas.
- Correction: `\mu\approx 0.59`. Verify which value was used in all numerical conversions.

### F19
- Location: Section 4, paragraph following Eq. (39), Table 2, column b
- Category: consistency
- Severity: minor (wrong, but with local effect)
- Confidence: high
- Quote: `Additionally, the higher the redshift, the closer to unity is the parameter $b$.`
- Problem: The stated monotonic trend is contradicted by the central values in Table 2.
- Evidence: In order of increasing redshift, the five values of |1−b| are 0.0988, 0.0886, 0.0601, 0.0735, and 0.0283. In particular, increasing z from 1.00131 to 1.50557 increases the distance from unity by 0.0134 rather than reducing it. The difference in the two fitted central values is 0.0134; the quadrature sum of their printed standard errors is 0.005608 (about 2.39 times smaller, assuming independent estimates). No assumption about independence is needed for the nonmonotonicity itself.
- Correction: State that b generally approaches unity towards higher redshift, with a decrease between z≈1 and z≈1.5, or correct the table if the tabulated values are wrong.

### F20
- Location: Section 2.2, sentence introducing Eq. (10); References
- Category: citation
- Severity: minor (wrong, but with local effect)
- Confidence: high
- Quote: `Based on the statistics of Gaussian random fields \citep{Lacey1993}` ; `{Bardeen1986}`
- Problem: Lacey & Cole (1993) is the merger-rate reference, not the standard derivation of the spatial density of extrema of a Gaussian random field used here. The relevant Bardeen et al. (1986) reference is present in the bibliography but never cited.
- Evidence: Web lookup: Bardeen, Bond, Kaiser & Szalay (1986), ApJ 304, 15, [The Statistics of Peaks of Gaussian Random Fields](https://ntrs.nasa.gov/citations/19860051366), derives spatial peak statistics of Gaussian fields. The minimum calculation follows from applying peak statistics to −Φ, and Angrick & Bartelmann (2012), [Section 2.1](https://arxiv.org/html/1102.0458), explicitly attributes the corresponding minimum calculation to Bardeen et al. The cited Lacey & Cole (1993), [MNRAS 262, 627](https://doi.org/10.1093/mnras/262.3.627), treats hierarchical halo merger probabilities (see F16), not this spatial minimum-density formula. A Python check of the bibliography finds 32 entries, 31 distinct in-text citation keys, no undefined citation keys, and Bardeen1986 as the only unused key.
- Correction: Cite `\citep{Bardeen1986}` for Gaussian spatial extrema, retain the direct analytic derivation `Angrick2009`, and move the Lacey & Cole citation to Eq. (26).

### F21
- Location: Section 3, final paragraph; Section 4, second paragraph discussing T_mw
- Category: other
- Severity: minor (wrong, but with local effect)
- Confidence: high
- Quote: `The mass-weighted temperature (equation~\ref{eq:Tmw}) has a relevant physical meaning since it is proportional to the total thermal energy of the cluster.`
- Problem: The mass-weighted temperature is proportional to the specific thermal energy, not to the total thermal energy across clusters with different gas masses.
- Evidence: From Eqs. (32) and (36), for constant μ, U_gas=∑m_i u_i=(3k_B/(2μm_p))∑m_i T_i=(3k_B/(2μm_p))M_gas T_mw. Thus T_mw=(2μm_p/(3k_B))U_gas/M_gas. Two clusters at the same mass-weighted temperature but with gas masses differing by a factor of two have total thermal energies differing by the same factor. The printed proportionality holds only at fixed gas mass, not for the ensemble used in the temperature-function comparison.
- Correction: Say that T_mw is proportional to the thermal energy per unit gas mass (or to total thermal energy at fixed gas mass).

### F22
- Location: Section 1, opening paragraph
- Category: other
- Severity: minor (wrong, but with local effect)
- Confidence: high
- Quote: `the amplitude of initial density perturbations, expressed by $\Omega_\rmn{m}$ and $\sigma_8$, respectively.`
- Problem: σ₈ in this analysis is the present-day linear matter-fluctuation amplitude, not the amplitude of the initial density perturbations.
- Evidence: With the standard convention of Eq. (7), σ₈²=∫dk k²P_δ,lin(k,z=0)|W_TH(k·8h⁻¹ Mpc)|²/(2π²). At an early epoch the corresponding linear RMS is D_+(a_ini)σ₈/D_+(1), not σ₈. The manuscript also explicitly lists σ₈ under the z=0 parameters in Table 1. A fixed σ₈ can correspond to different primordial amplitudes if subsequent growth differs.
- Correction: Replace the description with the present-day amplitude of linear matter-density fluctuations on 8 h⁻¹ Mpc scales.

## Checked and found correct
- Eq. (1): the scale-factor time transformation and Hubble-friction coefficient are correct independently of the defective internal-shear coefficient in F2. With da/dt=aH₀E, d²a/dt²=(aH₀E)²(1/a+E′/E), and 4πGρ_b=3Ω_mH₀²/(2a³), the printed dynamical prefactors follow.
- Eq. (3): the hybrid external-shear ansatz is continuous at each axis's turn-around; substituting a=a_ta,i into either branch returns the same λ_ext,i. Its switch direction agrees with Angrick & Bartelmann (2010), Section 3.1.
- Eqs. (4)–(5): differentiating a_i=a[1−λ_i(a)] with λ_i∝D_+(a) yields the printed derivative, which reduces to 1−2λ_i for matter-dominated D_+∝a.
- Eq. (6): λ₁+λ₂+λ₃=δ and p=0 are internally correct; the nonzero ellipticity amplitude is not (F14).
- Eq. (7): the three-dimensional isotropic spectral variance has measure 4πk²dk/(2π)³=k²dk/(2π²); R(M) follows by solving M=(4π/3)ρ_m,0R³ with ρ_m,0=3H₀²Ω_m/(8πG).
- Eq. (8): the virialization condition has the correct form for the assumed axis kinetic-energy prescription, since equating (da_i/dt)² to a_i²H₀²[3Ω_m C_i/(2a³)−Ω_Λ] gives the printed expression. Its C_i inherits F2.
- Eq. (9): extrapolating the linear trace of the initial deformation tensor gives δ_c; mass conservation gives 1+δ=a³/(a₁a₂a₃), and multiplying by Ω_m(a) gives the overdensity relative to the critical density Δ_v.
- Eqs. (10)–(12): apart from γ (F3), the coefficients, relative signs, powers and normalization agree with the derivation in Angrick & Bartelmann (2009), Eqs. (18)–(20). An independent peak-statistics check: with x=ΔΦ/σ₂, R_*=√3σ₁/σ₂ and correlation coefficient σ₁²/(σ₀σ₂), the Gaussian peak shape factor is f(x)=(x³−3x)[erf(√(5/2)x/2)+erf(√(5/2)x)]/2 + √(2/(5π))[(x²/2−8/5)e^(−5x²/2)+(31x²/4+8/5)e^(−5x²/8)]. The manuscript's F₁+F₂ equals 10√(10π)σ₂³ f(x) exp[−σ₀²(ΔΦ)²/(2γ)] when γ is corrected. Substituting this into Eq. (10) recovers the joint peak normalization 1/(12√6 π^(5/2)σ₁³√γ) times σ₂³ and the joint Gaussian exponent. The formula concerns minima with ΔΦ>0 and the negative-potential branch.
- Eq. (13): each derivative order j contributes k^(2j) to a variance in Fourier space, yielding the specified measure and spectral powers for a fixed choice of filter.
- Eq. (14): the normalized Fourier window for the interior potential profile of a uniform sphere is [∫₀¹dx x²(3−x²)sin(ux)/(ux)]/[∫₀¹dx x²(3−x²)]; integrating gives the printed expression. The numerator 3 sin u−u(3+u²)cos u is (2/5)u⁵+O(u⁷), so W(0)=1. The radius follows from Φ(0)=−3GM/(2R) and ΔΦ=3GM/R³ in physical coordinates, or their comoving counterparts.
- Eqs. (16)–(17): the Heaviside restriction is in the correct direction for collapse; the critical Laplacian follows from comoving Poisson's equation evaluated at δ_c. The use of a threshold depending on the integration variable is mathematically permitted.
- Eq. (18): within the stated nearly spherical initial and highly overdense final approximations, Φ_nl=−(3GM/(4R_pk))∫dτ/∏(a_k²+τ)^(1/2) and Φ_l=−(3GM/(2R_pk))δ₀D_+(a_v)/[a_vD_+(a₀)], which yield the printed ratio. For equal final axes s the integral is 2/s, giving a_vD_+(a₀)/(sδ₀D_+(a_v)).
- Eq. (21): for fully ionized primordial H and He, H contributes two particles per nucleon and He three particles per four nucleons, giving the printed expression for μ (the stated numerical evaluation is incorrect, F18).
- Eq. (22): the product of absolute Jacobians is correct for a genuine deterministic one-to-one mapping between potentials and temperature, but its use after the averaging in Eq. (19) is not an exact marginalization (F5).
- Eq. (23): the plus/minus signs are correct for a finite redistribution of clusters from unboosted to boosted temperature bins. Problems with its actual gain and loss expressions are identified in F7–F8.
- Eqs. (24)–(25): the restriction ΔM≤M avoids counting the larger and smaller participants in reversed order in the intended binary-merger prescription (the equality case has measure zero). The Dirac delta selects T=T_vir+ΔT with the correct sign.
- Eq. (26): the instantaneous EPS formula is algebraically correct; taking the small-step limit of the finite-step distribution in Angrick & Bartelmann (2012), Eq. (25), reproduces its exponent, variance factor, signs and derivative factors (see F16). This does not resolve its integrability at ΔM=0 (F8).
- Eq. (27): dt/dz=−1/[H₀E(z)(1+z)]; the positive elapsed time looking back from z to z+Δz therefore has the stated sign and limits.
- Eq. (28): with ρ_b interpreted as the present-day background density in the definition of R_pk, the volume-equivalent ellipsoid radius is (R₁R₂R₃)^(1/3)=R_pk(a₁a₂a₃)^(1/3). The ideal monatomic-gas sound speed c_s²=(5/3)k_BT/(μm_p) is correct. If an epoch-dependent ρ_b is used instead, the radius requires an additional a³ factor inside the cube root; the consistent interpretation here is ρ_b,0.
- Eq. (29): as an algebraic consequence of Eq. (20)'s adopted temperature–potential relation, the mass and coefficient are correct: k_BT=μm_p GM/(4R_pk)∫dτ/∏(a_k²+τ)^(1/2); substituting R_pk³=2GM/(Ω_mH₀²) yields the factor 1/128 inside the cube root. For a sphere this becomes μm_pGM/(2R), consistent with the adopted Eq. (20), though not a general virial temperature (F6).
- Eq. (30): under the model assumption that all infalling gas kinetic energy is thermalized in the main halo's gas, ΔE=−f_bΔM⟨Φ⟩=(3/2)[f_bM/(μm_p)]k_BΔT; the baryon fraction cancels, giving the correct sign and 2/3 factor. For ΔM→0 the boost vanishes.
- Eq. (31): with ellipsoidal coordinates x_j=a_j n_j and uniform angular average ⟨n_j²⟩=1/3, the mean of the standard ellipsoidal potential gives the printed formula (as a directional average, not necessarily a physical surface-area-weighted mean). For a sphere of dimensionless radius s, the two integrals are 2/s and 2/(3s³); the bracket is 2/s−2/(3s)=4/(3s), giving ⟨Φ⟩=−GM/(sR_pk)=−GM/R, as required. This agrees with the stated angular averaging in Angrick & Bartelmann (2012), Section 4.
- Eq. (32): the ideal monatomic-gas specific internal energy is u=3k_BT/(2μm_p), yielding the printed inversion.
- Eqs. (33)–(35): the mass-weighted, simplified density-squared-weighted emission temperature, and Mazzotta spectroscopic-like weighting are internally correct. The more general emissivity/cooling-function weighting is explicitly distinguished in the footnote. In an isothermal halo all three give the common gas temperature.
- Eqs. (36)–(38): substituting the SPH volume element dV_i=m_i/ρ_i reproduces every discrete weighting and exponent.
- Eq. (39): the relation is dimensionally consistent, equals T₀ at T_mw=3 keV and is strictly increasing for every b in Table 2. The rescaling Jacobian stated in Section 4 is correct: dT_mw/dT_sl=T_mw/(b T_sl), with inverse T_mw=3 keV (T_sl/T₀)^(1/b).
- Eq. (40): the exponent E(z)^−1, pivot 5 keV, slope 1.53±0.08 and normalization (3.02±0.11)×10¹⁴ h⁻¹ M_sun agree exactly with Vikhlinin et al. (2009), Table 3, for the relaxed-cluster calibration (F15 concerns application).
- Eq. (41): for a Poisson point process with intensity λ and expected count N=∫λ, −2ln L=2N−2∑ln λ_i plus a parameter-independent constant; the Cash-statistic sign and factor are correct. It requires a consistent intensity and normalization (F10–F11).
- Eq. (42): the stated Gaussian kernel is normalized over the real line for σ_T>0. Its use of parameter errors in place of intrinsic residual scatter is the issue in F9.
- Eq. (43): for independent uncertainties in T₀ and b, first-order propagation for the uncertainty in the fitted mean gives exactly the printed expression, since ∂T/∂T₀=T/T₀ and ∂T/∂b=T ln(T_mw/3 keV). This is not the conditional intrinsic scatter (F9).
- Eq. (44): integration of a latent-temperature abundance over a genuine selection window and differential comoving volume has the correct count units and dT_mw measure. The actual choice of window and mismatch with the measured-temperature intensity are identified in F10–F11.
- Eq. (46): q is the correctly normalized Gaussian measurement-error density for σ_i>0.
- Eq. (47): independent Poisson-process log likelihoods add, so combining the two samples with this sign and normalization is correct.
- Eq. (48): the chi-square CDF expression is the correct likelihood-ratio quantile prescription under the adopted regularity/asymptotic assumptions. The usual 68% joint threshold ≈2.3 is correct; the outer contour threshold is not (F12).
- Table 1: h=0.72 corresponds to H₀=72 km s⁻¹ Mpc⁻¹; Ω_m+Ω_Λ=0.26+0.74=1; Ω_b is less than Ω_m and the implied baryon fraction is 0.044/0.26=0.16923. The 1.2 h⁻¹ Gpc box equals 1200 h⁻¹ Mpc. N_part=2×960³=1,769,472,000, consistent with the setup. The gas particle mass is consistent with the rounded cosmological density (calculated 2.38508×10¹⁰ h⁻¹ M_sun); the DM mass is not (F13). The initial redshift 60 and all quoted setup parameters were cross-checked against the text; actual run metadata are unavailable.
- Table 2: all five redshifts are in ascending order and match the approximate output redshifts in Section 3. All normalization and slope errors are positive; each b is positive and less than 1. All five rows were used to check the pivot error and monotonicity (F9, F19). For an additional code check, at T_mw=6 keV Eq. (43) yields 0.007782, 0.012375, 0.017879, 0.029874 and 0.057941 keV respectively. No columns in Table 2 are stated to be deterministically derived from the others; best-fit parameters and fit errors require the unavailable catalogue for independent recomputation.
- Section 5.1: conversion of 8.14 sr to square degrees is 8.14(180/π)²=26722.043689, agreeing with 26722 deg². The 49/36 object counts, approximate redshift ranges, high-redshift ROSAT flux limit, luminosity threshold and break z=0.473 agree with Vikhlinin et al. (2009), Sections 2.1–2.2 and Tables 1–2. The high-redshift temperature extrema 2.13 and 11.08 keV are confirmed by their Table 1. The low-redshift upper extreme 14.72 keV is confirmed; the lower extreme is erroneous (F11).
- Sections 3–4 and Figures 1–4 captions: the five snapshots, mass-weighted temperature inside R_200, spectroscopic-like temperature with a central cut at 0.15R_500, and use of Eq. (39) in the rescaling are consistent with the definitions in the text. The numerical agreements themselves cannot be inspected without the plots or data.
- Section 5.2: the stated Planck TT,TE,EE+lowP central values Ω_b h²=0.02225, n_s=0.9645 and H₀=67.27 km s⁻¹ Mpc⁻¹ match the 2015 cosmological-parameter table; see [Planck Collaboration XIII](https://arxiv.org/abs/1502.01589).
- Sections 6–7, abstract, Figure 5 caption: the qualitative description of the temperature conversion, shifts towards smaller Ω_m and larger σ₈, smaller contours, and claimed improvement of agreement with Planck is consistent across the source. These are internal textual agreements only, not validation of the contours or significance (F12).
- Literature: Angrick & Bartelmann (2009, 2010, 2012) correspond to the earlier potential statistics, ellipsoidal collapse, and merger model described in the Introduction. The earlier 2012 paper already discusses comparisons between different temperature definitions and cosmological fits; the present manuscript describes its work as a refinement, so those broad claims were not treated as claims of first discovery. The individual novelty assertion for Eq. (26) is wrong (F16).
- References and cross-references: Python extracted 31 distinct citation keys used in the body and 32 bibliography keys; all used keys resolve. All 61 declared labels were checked against the ref/eqref references; no unresolved internal reference was found. The only unused bibliography entry, Bardeen1986, is accounted for in F20.

## Summary
The manuscript contains multiple definite mathematical errors in the central abundance and collapse formalism, including a divergent shear integral, an incorrect covariance determinant, an incorrect potential power-spectrum coefficient, and a dimensionally inconsistent and divergent merger correction. The simulation parameters, temperature scatter treatment, selection normalization and two-parameter confidence threshold also contain discrepancies that can affect the cosmological inference, while several additional numerical and citation inconsistencies are independently verifiable. The earlier literature establishes that the claimed new instantaneous merger rate is already known. Because no simulation catalogue, numerical code, figures or likelihood grid accompanies the source, this review cannot determine which errors are confined to the written equations and which actually propagated into the reported results.
