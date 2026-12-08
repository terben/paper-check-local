# Answer key of the test cases

Planted errors in papers A–C (built by `paper-check testcases`, see `docs/testcases.md`); paper_D (arXiv 0902.0619) is unmodified and serves as a false-alarm control.
**Do not let a tested model or agent read this file.**

Columns: `type` a = wrong value/statement, b = approximation presented as exact, c = inconsistency, d = typo.

## paper_A = arXiv 1204.4293

| id | category | type | severity | location | planted error |
|---|---|---|---|---|---|
| A1 | equation | a | major | Eq. for S98 filter U (Sect. 4.1) | S98 polynomial filter U uses 1/(l+1) instead of 1/(l+2); U is then not compensated, contradicting Eq. (compensation) and the text claim that S98 U is compensated within theta; also inconsistent with the given Q via the Q-U relation. |
| A2 | side-statement | a | minor | Sect. 4.1, text after Eq. (mexhat) | Peak of JBJ04 Q filter (b=1/2) stated at 2 theta; correct is sqrt(2) theta (max of x exp(-x/2) with x=(vartheta/theta)^2 at x=2). |
| A3 | side-statement | a | minor | Sect. 5.2 | 3.95x3.95 deg^2 / 0.5 deg^2 = 31, not ~60. |
| A4 | consistency | c | minor | Abstract | Abstract says aperture radii 2 to 128 pixels; Sect. 5.1 and Fig. timing use theta = 2..64 pixels. |
| A5 | consistency | c | minor | Fig. 1 caption | Caption says l=2 for S98, text of Sect. 4.3 and Fig. 2 caption say l=3. |
| A6 | prior-art | a | major | Sect. 2.1, Eq. (Q-U relation) | Novelty claim for the Q-U relation, which is the standard result of Schneider (1996) (cited by the paper itself for the M_ap definition two lines above); no derivation is given. |
| A7 | equation | d | minor | Sect. 4.2, B3-spline equation | B3-spline prefactor 1/6 instead of 1/12; integral of phi becomes 2 instead of 1. |
| A8 | reference | a | minor | Sect. 2.1, last paragraph | Optimal-S/N result (Q matching the tangential shear profile) attributed to Zhang et al. 2003; it is from Schneider (1996). Zhang03 is about skewness-optimal filters. |

## paper_B = arXiv 1504.03187

| id | category | type | severity | location | planted error |
|---|---|---|---|---|---|
| B1 | side-statement | a | minor | Sect. 2.2, after virial theorem | mu = (2X + 3Y/4)^-1 with X=0.76 gives 0.588, not 0.63. |
| B2 | table | a | minor | Sect. 3 text and Table 1 (DM particle mass) | DM particle mass given as 1.371e11; from L=1200 Mpc/h, N=960^3, Omega_m-Omega_b=0.216: 2.775e11*0.216*(1200/960)^3 = 1.171e11. Also inconsistent with the stated 100-particle cut at 1.17e13 (Sect. 4). Same value in text and Table 1. |
| B3 | equation | a | major | Sect. 5.2, confidence levels (Eq. confidence and following text) | Delta C for 95 per cent with 2 parameters given as 4.605 (that is the 90 per cent value); correct 5.991. The 95 per cent contours as described would be too small (90 per cent contours). |
| B4 | equation | a | major | Eq. (relateSpectra), Sect. 2.2 | Potential power spectrum prefactor 3/2 instead of 9/4: Poisson equation k^2 Phi = (3/2) H0^2 Omega_m delta / a must be squared for the power spectrum. |
| B5 | consistency | c | minor | Sect. 4, rms of T-T relation | rms at z=0 given as 0.31 keV in Sect. 4, but 0.21 keV in the Summary (item iii). |
| B6 | table | c | minor | Table 2, row z=1.50557 | b at z=1.5 given as 0.9265, breaking the monotonic trend the text states ('the higher the redshift, the closer to unity is b'): 0.9012, 0.9114, 0.9399, 0.9265, 0.9717. |
| B7 | reference | a | minor | Sect. 2.2, first sentence | Gaussian-random-field statistics of extrema attributed to Lacey & Cole (1993, merger rates); should be Bardeen et al. (1986). Side effect: Bardeen et al. 1986 now stands uncited in the reference list. |
| B8 | prior-art | a | major | Eq. (mergerRate), Sect. 2.3 | Extended Press-Schechter merger rate presented as derived here for the first time, without derivation; it is Lacey & Cole (1993). |

## paper_C = arXiv 1109.1743

| id | category | type | severity | location | planted error |
|---|---|---|---|---|---|
| C1 | table | a | minor | Table 3, detid 089885, col. 9 (R500) | R500 665.42 kpc; from M500 = 9.23e13 Msun and z = 0.5383 via Eq. (2): 565.5 kpc. |
| C2 | table | a | minor | Table 3 (cont.), detid 090256, col. 21 (M500) | M500 38.71e13; from L500 = 1167.06e42 via Eq. (1) (with h(z)^-7/3): 48.71e13; R500 = 1102.8 kpc is also consistent only with 48.71e13. |
| C3 | table | d | typo | Table 3, detid 034903, col. 7 (scale) | Scale 5.18 kpc/arcsec at z=0.4576; correct 5.81 (digit transposition). |
| C4 | equation | c | minor | Eq. (1), Sect. 4 step (i) | L-M relation printed with h(z)^-1; the tabulated M500 values follow h(z)^-7/3 (Pratt et al. 2009). Printed equation inconsistent with the table. |
| C5 | consistency | c | minor | Abstract | Abstract: 149 new X-ray discoveries; Summary: 139; Sect. 4: 80 per cent of 175 = 140. |
| C6 | table | c | minor | Table 1, WHL row, last column | Cumulative column sums to 123+82+20+60 = 285, but total (and text) is 275. |
| C7 | side-statement | a | major | Sect. 4, L-T slope comparison | Paper claims its slope 3.41 +- 0.15 is consistent with Maughan et al. (2012) slope, now quoted as 4.23 +- 0.27; difference 0.82, combined error 0.31: 2.6 sigma, so 'consistent' does not hold. (Original value 3.63.) |
| C8 | reference | a | minor | Sect. 1, second paragraph | SZ effect attributed to Voges et al. 1999 (ROSAT All-Sky Survey bright source catalogue) instead of Sunyaev & Zeldovich (1972, 1980). Side effect: both Sunyaev entries now uncited in the reference list. |

## Pre-existing (in the original)

- C-pre1 (paper_C, Sect. 2.2 vs Table 1): WHL catalogue size: 39,668 in text, 39,688 in Table 1 (present in the original arXiv source).
