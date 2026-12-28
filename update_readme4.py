with open("README.md", "r", encoding="utf-8") as f:
    text = f.read()

# 1. 著者名のイニシャル化
text = text.replace("Kazuhide Nagata", "K. Nagata")

# 2. バージョン表記と数値の統一
text = text.replace("v1.4.1", "v1.4.2").replace("v1.4.0", "v1.4.2")
text = text.replace("+6.24\\sigma", "+6.50\\sigma")

# 3. 5つの Concept DOI の一括置換
doi_map = {
    "25240680": "25059221",
    "25129480": "25097900",
    "25446297": "25293043",
    "25451469": "25332628",
    "25436594": "25412850",
}
for old_doi, new_doi in doi_map.items():
    text = text.replace(old_doi, new_doi)

# 4. Pentalogy セクションのリンク補完と Concept DOI 表記統一
gh = "https://github.com"
pentalogy_old = text.split("## The CCG 2.0 Pentalogy")[1].split("---")[0]
pentalogy_new = f"""

* **Paper I (*Gaia* DR4 Wide Binaries):** {gh}gaia-dr4-wide-binaries-ccg | Concept DOI: `10.5281/zenodo.25059221`
* **Paper II (JWST High-$z$ Early Galaxies):** {gh}ccg-jwst-early-universe | Concept DOI: `10.5281/zenodo.25097900`
* **Paper III (Unified SPARC Halos, KiDS-1000 & DESI DR1):** {gh}ccg-unified-sparc-halos | Concept DOI: `10.5281/zenodo.25293043`
* **Paper IV (Statistical-Mechanical & Edge-Mode Origin — This Repo):** {gh}ccg-statistical-mechanics-universality | Concept DOI: `10.5281/zenodo.25332628`
* **Paper V (Full-Sky CMB Boltzmann Verification in `CLASS`):** {gh}ccg2-cmb-boltzmann-paper5 | Concept DOI: `10.5281/zenodo.25412850`

"""
text = text.replace(pentalogy_old, pentalogy_new)

with open("README.md", "w", encoding="utf-8") as f:
    f.write(text)

print("README.md updated successfully!")
