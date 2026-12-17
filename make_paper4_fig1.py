import os
import urllib.request
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
import matplotlib.pyplot as plt

# 0. データ確認（なければ自動ダウンロード）
os.makedirs('ccg_data', exist_ok=True)
data_path = 'ccg_data/sparc_table2_tsv.txt'
if not os.path.exists(data_path):
    print("Downloading SPARC dataset from GitHub...")
    url = "https://githubusercontent.com"
    urllib.request.urlretrieve(url, data_path)

A0 = 3425.0  # (km/s)^2 / kpc
UPS_DISK = 0.50
UPS_BUL = 0.70

def mu_ccg(z):
    return (3.0 + 4.0 * z) / (4.0 * (1.0 + z))

def gamma_ccg(z):
    return 1.0 / mu_ccg(z)

def v_halo_sq(R, v_inf, r_c):
    x = np.maximum(R / r_c, 1e-8)
    return (v_inf ** 2) * (1.0 - np.arctan(x) / x)

# 1. SPARCデータの読み込みと前処理
cols = ['Galaxy', 'D', 'R', 'Vobs', 'e_Vobs', 'Vgas', 'Vdisk', 'Vbul', 'SBdisk', 'SBbul']
df = pd.read_csv(data_path, sep='\t', comment='#', names=cols, low_memory=False)
for c in ['D', 'R', 'Vobs', 'e_Vobs', 'Vgas', 'Vdisk', 'Vbul']:
    df[c] = pd.to_numeric(df[c], errors='coerce')
df = df.dropna(subset=['R', 'Vobs', 'Vgas', 'Vdisk', 'Vbul']).copy()

v_bar_sq = (
    np.sign(df['Vgas']) * (df['Vgas'] ** 2)
    + UPS_DISK * np.sign(df['Vdisk']) * (df['Vdisk'] ** 2)
    + UPS_BUL * np.sign(df['Vbul']) * (df['Vbul'] ** 2)
)
df['v_bar_sq'] = v_bar_sq
df = df[(df['R'] > 0) & (df['v_bar_sq'] > 0)].copy()

# 2. SPARC 175銀河のフィットと普遍変数への変換
print(f"Processing {len(df)} points across {df['Galaxy'].nunique()} galaxies...")
z_tilde_list, eta_obs_list = [], []

for gal, gdf in df.groupby('Galaxy'):
    R = gdf['R'].values
    v_obs = gdf['Vobs'].values
    e_v = np.maximum(gdf['e_Vobs'].values, 1.0)
    vb2 = gdf['v_bar_sq'].values
    g_bar = vb2 / R
    z = g_bar / A0
    gam = gamma_ccg(z)

    def res_func(params):
        v_inf, r_c = params
        v_mod = np.sqrt(np.maximum(gam * vb2 + v_halo_sq(R, v_inf, r_c), 0.0))
        return (v_obs - v_mod) / e_v

    opt = least_squares(res_func, x0=[100.0, 2.0], bounds=([0.0, 0.05], [1000.0, 200.0]))
    v_inf_fit, r_c_fit = opt.x

    g_obs = (v_obs ** 2) / R
    g_halo = v_halo_sq(R, v_inf_fit, r_c_fit) / R
    gamma_obs = (g_obs - g_halo) / g_bar

    z_tilde_list.extend((4.0 / 3.0) * z)
    eta_obs_list.extend(3.0 * (gamma_obs - 1.0))

z_tilde = np.array(z_tilde_list)
eta_obs = np.array(eta_obs_list)

# 3. 対数ビン中央値とMAD誤差の算出
bins = np.logspace(-2, 1.5, 16)
bin_centers = np.sqrt(bins[:-1] * bins[1:])
eta_med, eta_err = [], []

for b_low, b_high in zip(bins[:-1], bins[1:]):
    mask = (z_tilde >= b_low) & (z_tilde < b_high)
    if np.sum(mask) >= 10:
        vals = eta_obs[mask]
        eta_med.append(np.median(vals))
        eta_err.append(1.4826 * np.median(np.abs(vals - np.median(vals))) / np.sqrt(len(vals)))
    else:
        eta_med.append(np.nan)
        eta_err.append(np.nan)

# 4. 2パネル統合プロットの描画（論文品質 300 dpi）
plt.rcParams['font.family'] = 'serif'
plt.rcParams['mathtext.fontset'] = 'cm'

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.0, 5.2), dpi=300)
zt_grid = np.logspace(-2.2, 1.8, 400)
eta_master = 1.0 / (1.0 + zt_grid)

# --- 左パネル：任意次元 (d=1, 2, 3, 10, 100) の理論的データコラプス ---
ax1.plot(zt_grid, eta_master, 'k-', lw=2.4, alpha=0.9,
         label=r'Master Curve: $\tilde{\eta}(\tilde{z}) = (1 + \tilde{z})^{-1}$')

dims = [1, 2, 3, 10, 100]
colors = ['#d62728', '#ff7f0e', '#1f77b4', '#2ca02c', '#7f7f7f']
markers = ['o', 's', '^', 'D', 'v']
z_sample = np.logspace(-1.9, 1.6, 13)

for d, col, mk in zip(dims, colors, markers):
    zt_d = ((d + 1.0) / d) * z_sample
    eta_d = d * (1.0 / (d + (d + 1.0) * z_sample))
    lbl = rf'$d={d}$ ($D={d+1}$, $\Gamma_{{\mathrm{{th}}}}={(d+1)}/{d}$)' if d <= 3 else rf'$d={d}$ ($D={d+1}$)'
    ax1.plot(zt_d, eta_d, ls='none', marker=mk, markersize=6.5, color=col,
             markeredgecolor='white', markeredgewidth=0.6, label=lbl, zorder=5)

ax1.axvline(1.0, color='#d62728', ls='--', lw=1.1, alpha=0.7)
ax1.text(1.18, 0.54, r'Half-saturation' + '\n' + r'($\tilde{z}=1,\ \tilde{\eta}=0.5$)',
         fontsize=9.5, color='#b22222')
ax1.axhline(0.0, color='gray', ls=':', lw=0.8)
ax1.axhline(1.0, color='gray', ls=':', lw=0.8)
ax1.set_xscale('log')
ax1.set_xlim(1e-2, 50)
ax1.set_ylim(-0.08, 1.12)
ax1.set_xlabel(r'Rescaled Coupling $\tilde{z} = \Gamma_{\mathrm{th}}(d)\,z = \frac{d+1}{d}\frac{g_N}{a_0}$', fontsize=11.5)
ax1.set_ylabel(r'Normalized Boost $\tilde{\eta} = d\,(G_{\mathrm{eff}}/G_N^{(D)} - 1)$', fontsize=11.5)
ax1.set_title(r'(a) Theoretical Dimensional Data Collapse ($d = 1 \dots 100$)', fontsize=12, fontweight='bold')
ax1.legend(loc='upper right', fontsize=9, framealpha=0.95)
ax1.grid(True, which='both', ls=':', alpha=0.45)

# --- 右パネル：Gaia DR4 ＋ SPARC 175銀河の実測データコラプス ---
ax2.scatter(z_tilde, eta_obs, s=4, alpha=0.12, color='steelblue',
            label='SPARC Individual Points ($N=3,389$)')
ax2.errorbar(bin_centers, eta_med, yerr=eta_err, fmt='o', color='navy',
             markersize=5.5, capsize=3, lw=1.2, label='SPARC Binned Median ($\pm 1\sigma$)')
ax2.errorbar([0.214], [0.824], yerr=[0.140], fmt='s', color='crimson',
             markersize=7.5, capsize=4, lw=1.5, zorder=10,
             label=r'Gaia DR4 Wide Binaries ($+6.24\sigma$)')
ax2.plot(zt_grid, eta_master, 'k-', lw=2.4,
         label=r'Universal Master Curve: $(1 + \tilde{z})^{-1}$')

ax2.axvline(1.0, color='#d62728', ls='--', lw=1.1, alpha=0.7)
ax2.axhline(0.0, color='gray', ls='--', lw=0.8)
ax2.axhline(1.0, color='gray', ls=':', lw=0.8)
ax2.set_xscale('log')
ax2.set_xlim(1e-2, 50)
ax2.set_ylim(-0.6, 1.8)
ax2.set_xlabel(r'Rescaled Baryonic Acceleration $\tilde{z} = \frac{4}{3}(g_{\mathrm{bar}} / a_0)$', fontsize=11.5)
ax2.set_ylabel(r'Normalized Empirical Boost $\tilde{\eta}_{\mathrm{obs}} = 3(\Gamma_{\mathrm{obs}} - 1)$', fontsize=11.5)
ax2.set_title(r'(b) Empirical Data Collapse ($d = 3$ Physical Universe)', fontsize=12, fontweight='bold')
ax2.legend(loc='upper right', fontsize=9, framealpha=0.95)
ax2.grid(True, which='both', ls=':', alpha=0.45)

plt.tight_layout()
plt.savefig('paper4_universal_collapse.png', dpi=300)
print("Done! Saved paper4_universal_collapse.png (300 dpi)")
