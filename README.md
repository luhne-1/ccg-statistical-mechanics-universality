# Statistical-Mechanical Origin and Universal Data Collapse of Bounded Gravity (Paper IV)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25332628.svg)](https://doi.org/10.5281/zenodo.25332628)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Version](https://img.shields.io/badge/version-v1.4.2-blue.svg)](https://github.com/luhne-1/ccg-statistical-mechanics-universality/releases/tag/v1.4.2)

**Author:** K. Nagata (Independent Researcher)  
**Preprint / Manuscript:** `paper4.pdf` (`paper4.tex`, v1.4.2)  
**Primary Archive (Zenodo):** [10.5281/zenodo.25332628](https://doi.org/10.5281/zenodo.25332628)

---

## Overview

This repository contains the manuscript, reproducible Python simulation scripts, and verification figures for **Paper IV** of the *Computational Complexity Gravity (CCG 2.0)* pentalogy.

In **v1.4.2**, we eliminate all phenomenological channel ansätze and ad-hoc thermodynamic weightings by deriving the bounded transition function $\mu_d(z)$ and saturation ceiling $\Gamma_{\mathrm{th}}(d) = (d+1)/d$ in $D = d+1$ spacetime dimensions from two first-principles steps:
1. **ADM Constraints & Boundary Edge-Mode Counting:** Canonical Arnowitt–Deser–Misner (ADM) constraints restrict high-acceleration ($z \gg 1$) bulk gravitational coupling to $g_{\mathrm{bulk}} = d$ spatial channels ($\mu_d(\infty) = 1$), while breaking normal diffeomorphism invariance across the null horizon of a local causal diamond ($z \ll 1$) activates one physical boundary edge mode (the scalar khronon fluctuation $\theta$), yielding $g_{\mathrm{hor}} = d + 1$ and $\mu_d(0) = d/(d+1)$ ($\Gamma_{\mathrm{th}} = 4/3$ for $d=3$).
2. **Minimal $[1/1]$ Rational Uniqueness:** Without introducing auxiliary mass scales or free shape exponents, the unique minimal-degree rational function ($[1/1]$ Padé approximant) connecting both symmetry-locked endpoints is
   $$\mu_d(z) = \frac{d + (d+1)z}{(d+1)(1+z)}.$$

Combined with the quantum brachistochrone geodesic derivation of the dust potential $\mathcal{F}\_{\mathrm{dust}}(X) = \frac{1}{2}M\_{\mathrm{CCG}}^2[(X-X\_0)/X\_0]^2$ from short-time Krylov spread complexity, all $D$-dimensional boost curves collapse onto the parameter-free universal master curve:
$$\tilde{\eta}(\tilde{z}) = (1 + \tilde{z})^{-1}, \qquad \tilde{z} \equiv \frac{d+1}{d}\frac{g_N}{a_0}.$$

---

## Repository Contents

* `paper4.tex` / `paper4.pdf` — Complete 4-page REVTeX 4-2 manuscript (v1.4.2) including Appendix A (ADM Boundary Edge-Mode Counting & Minimal $[1/1]$ Rational Uniqueness) and Appendix B (Krylov Geodesic Action & Hamiltonian Positivity).
* `paper4_universal_collapse.png` — High-resolution two-panel figure showing theoretical dimensional data collapse ($d = 1 \dots 100$) and empirical collapse across *Gaia* DR4 wide binaries ($+6.50\sigma$) and 175 SPARC galaxies ($N = 3,389$ data points).
* `make_paper4_fig1.py` — Standalone script reproducing the theoretical and empirical data collapse curves and summary statistics.

---

## Changelog (v1.4.2)

* **Theoretical Upgrade (Appendix A & Section II):** Replaced the earlier maximum-entropy flux ansatz with a parameter-free derivation based on canonical ADM constraints, covariant phase-space boundary edge modes ($g_{\mathrm{bulk}} = d \to g_{\mathrm{hor}} = d+1$), and minimal $[1/1]$ Padé rational uniqueness.
* **Formatting & Cross-References:** Resolved equation overflow in Appendices A and B, standardized acknowledgments layout, and verified full cross-referencing across Papers I–V.

---

## The CCG 2.0 Pentalogy

* **Paper I (*Gaia* DR4 Wide Binaries):** https://github.com/luhne-1/gaia-dr4-wide-binaries-ccg | Concept DOI: `10.5281/zenodo.25059221`
* **Paper II (JWST High-$z$ Early Galaxies):** https://github.com/luhne-1/ccg-jwst-early-universe | Concept DOI: `10.5281/zenodo.25097900`
* **Paper III (Unified SPARC Halos, KiDS-1000 & DESI DR1):** https://github.com/luhne-1/ccg-unified-sparc-halos | Concept DOI: `10.5281/zenodo.25293043`
* **Paper IV (Statistical-Mechanical & Edge-Mode Origin — This Repo):** https://github.com/luhne-1/ccg-statistical-mechanics-universality | Concept DOI: `10.5281/zenodo.25332628`
* **Paper V (Full-Sky CMB Boltzmann Verification in `CLASS`):** https://github.com/luhne-1/ccg2-cmb-boltzmann-paper5 | Concept DOI: `10.5281/zenodo.25412850`

---

## AI Assistance & Transparency Disclosure

In accordance with modern open-science standards, large language models (LLMs) were utilized as collaborative research assistants for symbolic algebra verification, LaTeX typesetting, and Python script structuring. All physical hypotheses, theoretical derivations, code executions, and final manuscript validations were directed and verified by the author.
