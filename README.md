# Statistical-Mechanical Origin and Universal Data Collapse of Bounded Gravity (CCG 2.0 — Paper IV)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Overview
This repository contains the manuscript (`paper4.tex`, `paper4.pdf`) and reproducible Python verification pipeline (`make_paper4_fig1.py`) for **Paper IV (v1.3.0)** of the Bounded Scalar Computational Complexity Gravity (CCG 2.0) pentalogy.

Building upon the relativistic scalar-khronon effective field theory established in Paper III, this work formulates a parameter-free statistical-mechanical foundation for both the bounded transition function $\mu_d(z)$ and the temporal dust potential $\mathcal{F}_{\mathrm{dust}}(X)$, motivated by **Quantum Null Energy Condition (QNEC) entanglement equilibrium** and **Krylov spread complexity quantum speed limits** in $D = d + 1$ spacetime dimensions:

$$\mathcal{Z}_d(z) = d + (d+1)z \implies \mu_d(z) = \frac{d + (d+1)z}{(d+1)(1+z)}, \qquad \Gamma_{\mathrm{th}}(d) = \frac{d+1}{d},$$

$$\mathcal{F}_{\mathrm{dust}}(X) = \frac{M_{\mathrm{CCG}}^2}{2}\left(\frac{X - X_0}{X_0}\right)^2.$$

![Universal Data Collapse](paper4_universal_collapse.png)

## Key Results

* **QNEC Entanglement Equilibrium & Maximum-Entropy Channel Ansatz:** Under Jacobson's entanglement equilibrium ($`\delta S_{\mathrm{gen}} = 0`$) on a local causal diamond ($`\ell \ll R_{\mathrm{curv}}`$), QNEC saturation ($`T_{\mu\nu}k^\mu k^\nu = \frac{\hbar}{2\pi}S''_{\mathrm{EE}}`$) and holographic qubit counting ($`n \in \{0,1\}`$) motivate a maximum-entropy allocation ($`g_0 = d`$, $`g_1 = d+1`$) with $`a_0(\Theta) \equiv \Theta/(2\pi d)`$, uniquely fixing $`\Gamma_{\mathrm{th}} = 4/3`$ for $`d=3`$ and the spatial action without free shape parameters (Appendix A).
* **Krylov Complexity & Quantum Brachistochrone:** Interpreting $`\theta(x)`$ as the modular clock phase around baseline rate $`X_0 = 1`$, short-time universal Krylov spread growth $`\mathcal{C}_K(\tau) = (\sigma_E^2/\hbar^2)\tau^2 + \mathcal{O}(\tau^4)`$ and the Mandelstam–Tamm speed limit map the Fubini–Study geodesic action onto $`\mathcal{F}_{\mathrm{dust}}(X) = \frac{1}{2}M_{\mathrm{CCG}}^2[(X - X_0)/X_0]^2`$, guaranteeing positive-definite energy density ($`\mathcal{H}^{(2)} > 0`$) in Lorentzian signature (Appendix B) and UV invariance across $`10^9 \lesssim M_{\mathrm{CCG}} \lesssim 10^{25}\,\mathrm{Mpc}^{-1}`$.
* **Tangherlini Black Hole Consistency:** Preserves Bekenstein–Hawking area entropy $`S_{\mathrm{BH}} = A_{d-1}/(4G_N^{(D)}\hbar)`$ across all $`d \ge 3`$ ($`z_H \gg 1`$ for $`r_s \ll R_H`$).
* **Universal Data Collapse:** Both sub-parsec Gaia DR4 ultra-wide binaries ($`\tilde{\eta}_{\mathrm{obs}} = 0.824 \pm 0.140`$ at $`\tilde{z} \approx 0.214`$) and halo-subtracted 175 SPARC galaxies ($`N=3,389`$ points) collapse onto the single master curve $`\tilde{\eta}(\tilde{z}) = (1+\tilde{z})^{-1}`$.


## Reproducibility
Run the verification script to regenerate Figure 1 (`paper4_universal_collapse.png`) directly from the official SPARC dataset:

```bash
pip install numpy pandas scipy matplotlib
python make_paper4_fig1.py
```

## Repository Structure
* `paper4.pdf` / `paper4.tex` — REVTeX 4.2 manuscript with Appendices A & B (v1.3.0).
* `make_paper4_fig1.py` — Standalone script for theoretical & empirical data collapse.
* `paper4_universal_collapse.png` — High-resolution (300 dpi) two-panel Figure 1.
* `ccg_data/sparc_table2_tsv.txt` — Official SPARC mass models (Lelli et al. 2016).

## CCG 2.0 Pentalogy Series

| Paper | Scale / Focus | Repository | Zenodo DOI |
| :--- | :--- | :--- | :--- |
| **Paper I** | Sub-parsec Gaia DR4 Wide Binaries | [gaia-dr4-wide-binaries-ccg](https://github.com/luhne-1/gaia-dr4-wide-binaries-ccg) | `10.5281/zenodo.25240680` |
| **Paper II** | High-$z$ JWST Galaxy Maturation | [ccg-jwst-early-universe](https://github.com/luhne-1/ccg-jwst-early-universe) | `10.5281/zenodo.25129480` |
| **Paper III (v1.2.0)** | Unified Scalar-Khronon EFT & SPARC | [ccg-unified-sparc-halos](https://github.com/luhne-1/ccg-unified-sparc-halos) | `10.5281/zenodo.25446297` |
| **Paper IV (v1.3.0)** | Statistical Mechanics & Data Collapse | **This Repository** | `10.5281/zenodo.25523350` |
| **Paper V (v1.1.0)** | Full-Sky CMB Boltzmann Verification | [ccg2-cmb-boltzmann-paper5](https://github.com/luhne-1/ccg2-cmb-boltzmann-paper5) | `10.5281/zenodo.25436594` |

## Citation
```bibtex
@misc{Nagata2026_Paper4,
  author       = {Nagata, K.},
  title        = {{Statistical-Mechanical Origin and Universal Data Collapse of Bounded Gravity}},
  year         = {2026},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25451469},
  url          = {https://doi.org/10.5281/zenodo.25451469}
}
```

## License
This project is licensed under the MIT License. Empirical galaxy data is sourced from the SPARC database (Lelli et al. 2016, AJ, 152, 157).

## AI Assistance & Transparency Disclosure

This research series, including the theoretical formulations, LaTeX manuscripts, and Python/C verification pipelines, was developed through an iterative human–AI collaborative workflow using Large Language Models (LLMs). The human author conceived the core conceptual direction, guided the multi-scale verification strategy, and executed the data analysis pipelines, while AI tools assisted in mathematical derivation, CLASS Boltzmann code implementation, and manuscript drafting. All data, scripts, and reproduction pipelines are openly provided here for independent verification and exploration by the community.
