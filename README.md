# Statistical-Mechanical Origin and Universal Data Collapse of Bounded Gravity (Paper IV)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25332628.svg)](https://doi.org/10.5281/zenodo.25332628)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Version](https://img.shields.io/badge/version-v1.6.0-blue.svg)](https://github.com/luhne-1/ccg-statistical-mechanics-universality/releases/tag/v1.6.0)

**Author:** K. Nagata (Independent Researcher)  
**Preprint / Manuscript:** `paper4.pdf` (`paper4.tex`, v1.6.0) 
**Primary Archive (Zenodo):** [10.5281/zenodo.25332628](https://doi.org/10.5281/zenodo.25332628)

---

## Overview

This repository contains the manuscript, reproducible Python simulation scripts, and verification figures for **Paper IV** of the *Computational Complexity Gravity (CCG 2.0)* pentalogy.

In **v1.6.0**, we establish a parameter-free foundation directly from general relativity and horizon thermodynamics while demonstrating its exact information-theoretic duality with bounded Krylov spread complexity, deriving $\mu_d(z)$ and $\Gamma_{\mathrm{th}}(d) = (d+1)/d$ in $D = d+1$ dimensions from two first-principles steps:
1. **ADM Constraints & Boundary Edge-Mode Counting:** Canonical Arnowitt–Deser–Misner (ADM) constraints restrict high-acceleration ($z \gg 1$) bulk gravitational coupling to $g_{\mathrm{bulk}} = d$ spatial channels ($\mu_d(\infty) = 1$), while breaking normal diffeomorphism invariance across the null horizon of a local causal diamond ($z \ll 1$) promotes a single physical boundary edge mode (the scalar khronon fluctuation $\theta$), yielding $g_{\mathrm{hor}} = d + 1$ and $\mu_d(0) = d/(d+1)$ ($\Gamma_{\mathrm{th}} = 4/3$ for $d=3$).
2. **Exact Unruh-to-Horizon $z^1$ Scaling & Two-State Canonical Averaging:** Without introducing auxiliary mass scales or free shape exponents, the strict linear scaling of both local Unruh temperature ($T_{\mathrm{bulk}} \propto g_N$) and cosmic horizon temperature ($T_0 \propto a_0$) fixes the thermal weight ratio without approximation to $T_{\mathrm{bulk}}/T_0 = z^1$, and two-state canonical ensemble averaging yields:
   $$\mu_d(z) = \frac{d + (d+1)z}{(d+1)(1+z)}.$$

Combined with the exact information-theoretic duality mapping short-time Krylov spread complexity and quantum brachistochrone geodesic evolution onto the dust potential $\mathcal{F}_{\mathrm{dust}}(X) = \frac{1}{2}M_{\mathrm{CCG}}^2[(X-X_0)/X_0]^2$, all $D$-dimensional boost curves collapse onto the parameter-free universal master curve:
$$\tilde{\eta}(\tilde{z}) = (1 + \tilde{z})^{-1}, \qquad \tilde{z} \equiv \frac{d+1}{d}\frac{g_N}{a_0}.$$

---

## Repository Contents

* `paper4.tex` / `paper4.pdf` — Complete 4-page REVTeX 4-2 manuscript (v1.6.0) including Appendix A (Boundary Edge-Mode Counting and Two-State Canonical Derivation of $\mu_d(z)$) and Appendix B (Krylov Geodesic Action & Hamiltonian Positivity).
* `paper4_universal_collapse.png` — High-resolution two-panel figure showing theoretical dimensional data collapse ($d = 1 \dots 100$) and empirical collapse across *Gaia* DR4 wide binaries ($+6.50\sigma$) and 175 SPARC galaxies ($N = 3,389$ data points).
* `make_paper4_fig1.py` — Standalone script reproducing the theoretical and empirical data collapse curves and summary statistics.

---

## Changelog

### v1.6.0 (January 2027)
* **First-Principles Reframing & Exact Unruh Scaling (Abstract, Sections I–III, VII, & Appendix A.2):** Grounded the derivation of $\mu_d(z)$ strictly in general relativity (ADM constraints and Stueckelberg boundary edge modes) and exact Unruh-to-horizon temperature proportionality ($T_{\mathrm{bulk}}/T_0 = z^1$) without approximation, while formalizing Krylov spread complexity and quantum brachistochrone evolution as an exact information-theoretic duality.

### v1.5.0 (December 2026)
* **Theoretical Upgrade (Appendix A & Section II):** Replaced the earlier maximum-entropy flux ansatz with a parameter-free derivation based on canonical ADM constraints, covariant phase-space boundary edge modes ($g_{\mathrm{bulk}} = d \to g_{\mathrm{hor}} = d+1$), and Stueckelberg edge-mode promotion ($a_0 \to 0$ GR limit), Komar-to-holographic $z^1$ scaling, and two-state canonical averaging.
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
