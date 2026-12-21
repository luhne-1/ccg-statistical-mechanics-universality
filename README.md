# Statistical-Mechanical Origin and Universal Data Collapse of Bounded Gravity (CCG 2.0 — Paper IV)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Overview
This repository contains the manuscript (`paper4.tex`, `paper4.pdf`) and reproducible Python verification pipeline (`make_paper4_fig1.py`) for **Paper IV (v1.2.0)** of the Bounded Scalar Computational Complexity Gravity (CCG 2.0) pentalogy.

Building upon the relativistic scalar-khronon effective field theory established in Paper III, this work derives both the parameter-free bounded transition function $\mu_d(z)$ and the temporal dust potential $\mathcal{F}_{\mathrm{dust}}(X)$ from **local causal-diamond (null-cone) Raychaudhuri focusing** and **leading-order Nielsen complexity geometry** in $D = d + 1$ spacetime dimensions:

$$\mathcal{Z}_d(z) = d + (d+1)z \implies \mu_d(z) = \frac{d + (d+1)z}{(d+1)(1+z)}, \qquad \Gamma_{\mathrm{th}}(d) = \frac{d+1}{d},$$

$$\mathcal{F}_{\mathrm{dust}}(X) = \frac{M_{\mathrm{CCG}}^2}{2}\left(\frac{X - X_0}{X_0}\right)^2.$$

![Universal Data Collapse](paper4_universal_collapse.png)

## Key Results

* **Null-Cone Raychaudhuri Focusing & Thermodynamic Action:** Counting null-boundary gate channels on a local causal diamond ($\ell \ll R_{\mathrm{curv}}$, where Weyl-tensor shear $\sigma_{\mu\nu}\sigma^{\mu\nu} \sim \mathcal{O}(\ell^2)$ is subleading) under Lloyd's hard-core capacity bound yields $\Gamma_{\mathrm{th}} = 4/3$ for $d=3$ with covariant background rate $a_0(\Theta) \equiv \Theta/(2\pi d)$, uniquely fixing the spatial-gradient action without free shape parameters.
* **Nielsen Complexity Geometry & Dust Sector:** Interpreting $\theta(x)$ as the dimensionless circuit-depth phase along null generators, leading-order geodesic costs around the baseline clock rate $X_0$ fix the quadratic dust potential $\mathcal{F}_{\mathrm{dust}}(X) \propto (X - X_0)^2$, ensuring a positive-definite Hamiltonian density ($\mathcal{H} > 0$) in Lorentzian signature $(-,+,+,+)$.
* **Tangherlini Black Hole Consistency:** Preserves Bekenstein–Hawking area entropy $S_{\mathrm{BH}} = A_{d-1}/(4G_N^{(D)}\hbar)$ across all $d \ge 3$ ($z_H \gg 1$ for $r_s \ll R_H$).
* **Universal Data Collapse:** Both sub-parsec Gaia DR4 ultra-wide binaries ($\tilde{\eta}_{\mathrm{obs}} = 0.824 \pm 0.140$ at $\tilde{z} \approx 0.214$) and halo-subtracted 175 SPARC galaxies ($N=3,389$ points) collapse onto the single master curve $\tilde{\eta}(\tilde{z}) = (1+\tilde{z})^{-1}$.

## Reproducibility
Run the verification script to regenerate Figure 1 (`paper4_universal_collapse.png`) directly from the official SPARC dataset:

```bash
pip install numpy pandas scipy matplotlib
python make_paper4_fig1.py
```

## Repository Structure
* `paper4.pdf` / `paper4.tex` — REVTeX 4.2 manuscript (v1.2.0).
* `make_paper4_fig1.py` — Standalone script for theoretical & empirical data collapse.
* `paper4_universal_collapse.png` — High-resolution (300 dpi) two-panel Figure 1.
* `ccg_data/sparc_table2_tsv.txt` — Official SPARC mass models (Lelli et al. 2016).

## CCG 2.0 Pentalogy Series

| Paper | Scale / Focus | Repository | Zenodo DOI |
| :--- | :--- | :--- | :--- |
| **Paper I** | Sub-parsec Gaia DR4 Wide Binaries | [gaia-dr4-wide-binaries-ccg](https://github.com/luhne-1/gaia-dr4-wide-binaries-ccg) | `10.5281/zenodo.25240680` |
| **Paper II** | High-$z$ JWST Galaxy Maturation | [ccg-jwst-early-universe](https://github.com/luhne-1/ccg-jwst-early-universe) | `10.5281/zenodo.25129480` |
| **Paper III (v1.1.0)** | Unified Scalar-Khronon EFT & SPARC | [ccg-unified-sparc-halos](https://github.com/luhne-1/ccg-unified-sparc-halos) | `10.5281/zenodo.25446297` |
| **Paper IV (v1.2.0)** | Statistical Mechanics & Data Collapse | **This Repository** | `10.5281/zenodo.25451469` |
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
