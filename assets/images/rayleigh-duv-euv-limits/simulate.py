import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Configure publication-grade matplotlib style with CJK support
plt.rcParams['font.sans-serif'] = ['Heiti SC', 'Arial Unicode MS', 'Hiragino Sans GB', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['mathtext.fontset'] = 'stix'
plt.rcParams['figure.dpi'] = 300
plt.rcParams['savefig.dpi'] = 300
plt.rcParams['axes.linewidth'] = 1.0
plt.rcParams['xtick.direction'] = 'in'
plt.rcParams['ytick.direction'] = 'in'

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT_DIR, exist_ok=True)

h = 6.62607015e-34
c = 2.99792458e8
eV = 1.602176634e-19
hc_eV_nm = (h * c / eV) * 1e9
E_euv_J = (hc_eV_nm / 13.5) * eV
E_arf_J = (hc_eV_nm / 193.368) * eV

# =============================================================================
# 0. Quantitative First-Principles Verification Printout
# =============================================================================
# Non-paraxial immersion DOF gain at NA = 0.90
na_cmp = 0.90
n_w = 1.4366
dof_gain_090 = (1.0 - np.sqrt(1.0 - na_cmp**2)) / (n_w - np.sqrt(n_w**2 - na_cmp**2))
print(f"Non-paraxial DOF gain (water vs dry at NA=0.90): {dof_gain_090:.3f}x (paraxial = {n_w:.3f}x)")

# Unpolarized contrast at ArF-i NA=1.35 (n_r=1.70)
V_tm_135 = 1.0 - 2.0 * (1.35 / 1.70)**2
C_unpol_135 = 0.5 * (1.0 + V_tm_135)
print(f"ArF-i 1.35 NA: V_TM = {V_tm_135:.3f}, Unpolarized relative contrast = {C_unpol_135:.3f}")

# Secondary electron Gaussian blur MTF attenuation: exp(-2 * pi^2 * (sigma/P)^2)
for P_nm in [27.0, 16.0, 12.0, 8.0]:
    for sig in [1.5, 2.0]:
        att = np.exp(-2.0 * (np.pi * sig / P_nm)**2)
        print(f"Blur MTF (P={P_nm:4.1f} nm, CD={P_nm/2:4.1f} nm, sigma={sig:.1f} nm): {att*100:5.1f}%")

# Required dose to achieve N_abs = 500 photons per pixel (CD x CD) in 15 nm resist
for resist, alpha_um in [("CAR (4.5/um)", 4.5), ("MOR (18/um)", 18.0)]:
    abs_f = 1.0 - np.exp(-alpha_um * 1e-3 * 15.0)
    for cd in [13.0, 8.0, 6.0]:
        # N_abs = (D * 1e-3 / 1e14 / E_euv_J) * cd^2 * abs_f = 500
        D_req = 500.0 * E_euv_J * 1e17 / (cd**2 * abs_f)
        print(f"Dose for N_abs=500 ({resist}, CD={cd:4.1f}nm): {D_req:6.1f} mJ/cm^2")

# =============================================================================
# Helper: Exact 1D Abbe Aerial Image Simulator
# =============================================================================
x_norm = np.linspace(-1.5, 1.5, 600)

def simulate_aerial_image(k1, mode='disk', sigma=0.6, att_trans=0.0):
    """Exact 1D Abbe summation for 1:1 line/space grating.
    att_trans = 0.0 -> binary mask (t_dark = 0)
    att_trans = 0.06 -> 6% Att-PSM (t_dark = -sqrt(0.06))
    """
    t_dark = -np.sqrt(att_trans) if att_trans > 0 else 0.0
    orders = np.arange(-15, 16)
    coeffs = np.array([
        0.5 * (1.0 + t_dark) if m == 0 else (1.0 - t_dark) * np.sin(m * np.pi / 2.0) / (m * np.pi)
        for m in orders
    ])
    if mode == 'coherent':
        s_pts = np.linspace(-0.05, 0.05, 11)
        weights = np.ones_like(s_pts)
    elif mode == 'disk':
        s_pts = np.linspace(-sigma, sigma, 121)
        weights = np.sqrt(np.maximum(0.0, sigma**2 - s_pts**2))
    elif mode == 'annular':
        # 2D annular ring (sigma_in=0.6, sigma_out=0.9) projected onto 1D kx
        s_pts = np.linspace(-0.90, 0.90, 181)
        w_out = np.sqrt(np.maximum(0.0, 0.90**2 - s_pts**2))
        w_in = np.sqrt(np.maximum(0.0, 0.60**2 - s_pts**2))
        weights = np.maximum(0.0, w_out - w_in)
    elif mode == 'dipole':
        s_pos = np.linspace(0.84, 0.96, 40)
        s_pts = np.concatenate([-s_pos, s_pos])
        weights = np.ones_like(s_pts)
    weights = weights / np.sum(weights)

    I_total = np.zeros_like(x_norm)
    for s, w in zip(s_pts, weights):
        E = np.zeros_like(x_norm, dtype=np.complex128)
        for m, a_m in zip(orders, coeffs):
            f_pupil = s + m / (2.0 * k1)
            if abs(f_pupil) <= 1.0:
                E += a_m * np.exp(1j * 2.0 * np.pi * m * x_norm)
        I_total += w * (np.abs(E) ** 2)
    return I_total

def contrast(I):
    return (np.max(I) - np.min(I)) / (np.max(I) + np.min(I)) if (np.max(I) + np.min(I)) > 0 else 0.0

def nils_at_quarter_pitch(I):
    # Target edge for 1:1 grating is at x_norm = 0.25 (half-pitch = 0.50 in pitch units)
    idx = np.argmin(np.abs(x_norm - 0.25))
    dx = x_norm[1] - x_norm[0]
    dI_dx = (I[idx + 1] - I[idx - 1]) / (2.0 * dx)
    # NILS = CD * |d(ln I)/dx| = 0.5 * |dI/dx| / I(x_e)
    return 0.5 * abs(dI_dx) / I[idx] if I[idx] > 1e-9 else 0.0

# =============================================================================
# FIG 1: Abbe Spatial Frequency Filtering & First-Principles Aerial Image
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.2), gridspec_kw={'width_ratios': [1.05, 1.15]})
fig.patch.set_facecolor('white')

ax1.set_xlim(-2.45, 2.45)
ax1.set_ylim(-1.82, 1.62)
ax1.set_aspect('equal')
ax1.axis('off')
ax1.set_title("(a) 阿贝成像物镜光瞳面滤波：正入射 vs 极限离轴照明", fontsize=11.5, pad=10)

centers = [(-1.18, 0.14), (1.18, 0.14)]
titles_sub = ["正入射相干照明\n$k_{1,\\min} = 0.50$ ($P=\\lambda/NA$)", "极限离轴双光束干涉 (OAI)\n$k_{1,\\min} = 0.25$ ($P=\\lambda/2NA$)"]
R = 0.80

for idx, (cx, cy) in enumerate(centers):
    pupil = patches.Circle((cx, cy), R, facecolor='#EAF2F8', edgecolor='#1B4F72', linewidth=2.0, zorder=2)
    ax1.add_patch(pupil)
    ax1.plot([cx - R*1.20, cx + R*1.20], [cy, cy], color='#95A5A6', lw=0.8, ls='--', zorder=1)
    ax1.plot([cx, cx], [cy - R*1.15, cy + R*1.15], color='#95A5A6', lw=0.8, ls='--', zorder=1)
    ax1.text(cx, cy + R + 0.22, titles_sub[idx], ha='center', va='bottom', fontsize=9.5, color='#17202A')
    ax1.text(cx, cy - R - 0.13, "物镜光瞳半径 $= NA/\\lambda$", ha='center', va='top', fontsize=8.4, color='#1B4F72')

cx, cy = centers[0]
d_on = R * 0.78
ax1.scatter([cx], [cy], s=85, color='#C0392B', zorder=5, edgecolor='white', lw=0.8)
ax1.scatter([cx - d_on, cx + d_on], [cy, cy], s=72, color='#2980B9', zorder=5, edgecolor='white', lw=0.8)
ax1.text(cx, cy + 0.16, "0级", ha='center', fontsize=8.6, color='#C0392B')
ax1.text(cx - d_on + 0.08, cy + 0.16, "-1级", ha='center', fontsize=8.6, color='#2980B9')
ax1.text(cx + d_on - 0.08, cy + 0.16, "+1级", ha='center', fontsize=8.6, color='#2980B9')
ax1.annotate("", xy=(cx + d_on, cy - 0.34), xytext=(cx, cy - 0.34),
             arrowprops=dict(arrowstyle='<->', color='#2C3E50', lw=1.2))
ax1.text(cx + d_on/2, cy - 0.50, "$\\Delta f = 1/P \\leq NA/\\lambda$", ha='center', fontsize=7.9, color='#2C3E50')
ax1.text(cx, cy - 1.48, "0级 + $\\pm 1$级三光束干涉\n最大频移 $= NA/\\lambda$", ha='center', va='center', fontsize=8.3, color='#424949',
         bbox=dict(boxstyle='round,pad=0.35', facecolor='#F8F9F9', edgecolor='#D5DBDB'))

cx, cy = centers[1]
d_oai = R * 0.80
ax1.scatter([cx + d_oai], [cy], s=85, color='#C0392B', zorder=5, edgecolor='white', lw=0.8)
ax1.scatter([cx - d_oai], [cy], s=72, color='#27AE60', zorder=5, edgecolor='white', lw=0.8)
ax1.text(cx + d_oai - 0.08, cy + 0.16, "0级", ha='center', fontsize=8.6, color='#C0392B')
ax1.text(cx - d_oai + 0.08, cy + 0.16, "-1级", ha='center', fontsize=8.6, color='#27AE60')
ax1.annotate("", xy=(cx + d_oai, cy - 0.34), xytext=(cx - d_oai, cy - 0.34),
             arrowprops=dict(arrowstyle='<->', color='#1E8449', lw=1.4))
ax1.text(cx, cy - 0.50, "$\\Delta f_{\\max} = 1/P_{\\min} = 2NA/\\lambda$", ha='center', fontsize=7.9, color='#1E8449')
ax1.text(cx, cy - 1.48, "0级 + -1级极限双光束干涉\n频宽翻倍 $\\Rightarrow CD_{\\min} = 0.25\\,\\lambda/NA$", ha='center', va='center', fontsize=8.3, color='#145A32',
         bbox=dict(boxstyle='round,pad=0.35', facecolor='#EAFAF1', edgecolor='#A9DFBF'))

mask_ideal = np.where((np.abs((x_norm + 0.5) % 1.0 - 0.5)) < 0.25, 1.0, 0.0)
I_k08 = simulate_aerial_image(0.80, 'disk', sigma=0.6)
I_k040_disk = simulate_aerial_image(0.40, 'disk', sigma=0.6)
I_k030_dip = simulate_aerial_image(0.30, 'dipole')
I_k026_dip = simulate_aerial_image(0.26, 'dipole')

ax2.fill_between(x_norm, 0, mask_ideal, color='#EAEDED', alpha=0.85, label='理想掩模透射图形 (1:1 线/距)')
ax2.plot(x_norm, I_k08, color='#1F618D', lw=2.1, label=f'$k_1=0.80$ (传统圆盘, 对比度={contrast(I_k08):.2f})')
ax2.plot(x_norm, I_k040_disk, color='#5DADE2', lw=1.9, ls='--', label=f'$k_1=0.40$ (传统圆盘退化, 对比度={contrast(I_k040_disk):.2f})')
ax2.plot(x_norm, I_k030_dip, color='#D35400', lw=2.2, label=f'$k_1=0.30$ (偶极 OAI 挽救, 对比度={contrast(I_k030_dip):.2f})')
ax2.plot(x_norm, I_k026_dip, color='#C0392B', lw=1.9, ls=':', label=f'$k_1=0.26$ (逼近 0.25 物理墙, 对比度={contrast(I_k026_dip):.2f})')

ax2.axhline(0.28, color='#566573', ls='-.', lw=1.0)
ax2.text(0.50, 0.305, '光刻胶曝光阈值线', ha='center', fontsize=8.0, color='#566573',
         bbox=dict(boxstyle='round,pad=0.15', facecolor='white', edgecolor='none', alpha=0.8))
ax2.set_xlim(-1.5, 1.5)
ax2.set_ylim(-0.02, 1.32)
ax2.set_xlabel("晶圆表面归一化位置 $x / P$（周期 $P = 2\\,CD$）", fontsize=10)
ax2.set_ylabel("归一化像面光强 $I(x)$", fontsize=10)
ax2.set_title("(b) 傅里叶光学仿真：不同 $k_1$ 与照明下的空间像退化", fontsize=11.5, pad=10)
ax2.legend(loc='upper right', fontsize=7.8, framealpha=0.94)
ax2.grid(True, alpha=0.25, ls='--')

plt.tight_layout(pad=1.5)
plt.savefig(os.path.join(OUT_DIR, "fig1_abbe_rayleigh_first_principles.png"), bbox_inches='tight')
plt.close()

# =============================================================================
# FIG 2: Wavelength Evolution, Photon Energy & Optical Material Absorption Cliffs
# =============================================================================
fig, ax = plt.subplots(figsize=(12.0, 5.4))
fig.patch.set_facecolor('white')

ax.set_xscale('log')
ax.set_xlim(550, 4.5)
ax.set_ylim(0, 102)

ax.axvspan(550, 350, color='#EBF5FB', alpha=0.55)
ax.axvspan(350, 190, color='#E8F8F5', alpha=0.55)
ax.axvspan(190, 150, color='#FEF9E7', alpha=0.75)
ax.axvspan(150, 15, color='#FDEDEC', alpha=0.65)
ax.axvspan(15, 4.5, color='#F4ECF7', alpha=0.65)

lam_sio2 = np.geomspace(500, 155, 200)
T_sio2 = 91.0 / (1.0 + np.exp((168.0 - lam_sio2) / 3.8))
ax.plot(lam_sio2, T_sio2, color='#2980B9', lw=2.3, label='熔融石英 $\\mathrm{SiO}_2$ 透射窗口（吸收边 ~160 nm）')

lam_caf2 = np.geomspace(500, 122, 200)
T_caf2 = 88.5 / (1.0 + np.exp((132.0 - lam_caf2) / 3.2))
ax.plot(lam_caf2, T_caf2, color='#16A085', lw=2.0, ls='--', label='氟化钙 $\\mathrm{CaF}_2$ 透射窗口（157 nm 遇本征双折射）')

lam_euv = np.linspace(11.0, 17.0, 350)
R_mosi = np.where(lam_euv < 12.4, 2.0 * np.exp(-((12.4 - lam_euv)/0.4)**2), 70.0 * np.exp(-0.5 * ((lam_euv - 13.5) / 0.35)**2))
ax.plot(lam_euv, R_mosi, color='#8E44AD', lw=2.5, label='Mo/Si 多层布拉格镜峰值反射率（13.5 nm 约 70%）')

lam_beuv = np.linspace(5.5, 8.0, 200)
R_lab = 55.0 * np.exp(-0.5 * ((lam_beuv - 6.7) / 0.14)**2)
ax.plot(lam_beuv, R_lab, color='#C0392B', lw=2.2, ls='-.', label='$\\mathrm{La/B}_4\\mathrm{C}$ 反射峰（6.7 nm 实验约 45–60%，11镜总透过崩塌）')

milestones = [
    (436, "g-line\n436 nm", 80, '#2C3E50', 'o', -11),
    (365, "i-line\n365 nm", 66, '#2C3E50', 'o', 10),
    (248, "KrF\n248 nm", 80, '#1F618D', 'o', -11),
    (193.4, "ArF\n193 nm", 66, '#1F618D', 's', 11),
    (157.6, "$\\mathrm{F}_2$ (放弃) 157 nm", 38, '#B7950B', 'X', -7.5),
    (13.5, "EUV (Sn)\n13.5 nm", 76, '#6C3483', 'D', 10),
    (6.7, "BEUV\n6.7 nm", 60, '#922B21', '^', 10),
]

for lam_m, txt, y_m, col, mk, dy in milestones:
    ax.axvline(lam_m, color=col, ls=':', lw=1.0, alpha=0.65)
    ax.scatter([lam_m], [y_m], color=col, s=62, marker=mk, zorder=6, edgecolor='white', lw=0.8)
    ax.text(lam_m, y_m + dy, txt, ha='center', va='center', fontsize=8.4, color=col,
            bbox=dict(boxstyle='round,pad=0.22', facecolor='white', edgecolor=col, alpha=0.92, lw=0.8))

ax.annotate("", xy=(134.6, 47), xytext=(193.4, 47),
            arrowprops=dict(arrowstyle='->', color='#0E6251', lw=2.6))
ax.text(105, 55, "193i 水浸没 ($n=1.437$)\n等效 $\\lambda_{\\mathrm{eff}}=134.6\\,\\mathrm{nm}$\n绕开并终结 157 nm",
        ha='center', va='center', fontsize=8.2, color='#0E6251',
        bbox=dict(boxstyle='round,pad=0.3', facecolor='#E8F8F5', edgecolor='#0E6251', alpha=0.95, lw=0.9))
ax.annotate("", xy=(134.6, 47.5), xytext=(116, 51),
            arrowprops=dict(arrowstyle='-', color='#0E6251', lw=1.0, ls='--'))

ax.axvline(190.0, color='#B7950B', ls='--', lw=1.1, alpha=0.7)
ax.annotate("$\\mathrm{O}_2$ 真空紫外吸收壁 (~190 nm)", xy=(190, 94), xytext=(112, 95),
            ha='center', va='center', fontsize=8.3, color='#9A7D0A',
            bbox=dict(boxstyle='round,pad=0.22', facecolor='#FEF9E7', edgecolor='#D4AC0D', lw=0.8),
            arrowprops=dict(arrowstyle='->', color='#B7950B', lw=1.0))

ax.text(44, 30, "光学吸收荒漠 (150–15 nm)\n\n• 几乎所有固体/气体剧烈吸收光子\n• 既无透射材料，也无高反布拉格镜\n• 迫使波长跨越 14.3 倍直跃 13.5 nm",
        ha='center', va='center', fontsize=8.9, color='#922B21',
        bbox=dict(boxstyle='round,pad=0.45', facecolor='#FFF5F5', edgecolor='#E6B0AA', lw=1.1))

ax.set_xlabel("曝光波长 $\\lambda$ (nm，对数坐标，由长到短)", fontsize=10.5)
ax.set_ylabel("光学透射率 / 单镜峰值反射率 (%)", fontsize=10.5)
ax.set_title("光刻波长演进的物理枷锁：光源离散能级、材料吸收悬崖与多层反射窗口", fontsize=12.0, pad=28)

ax_top = ax.twiny()
ax_top.set_xscale('log')
ax_top.set_xlim(ax.get_xlim())
energy_ticks_lam = [436, 248, 193.4, 157.6, 50, 13.5, 6.7]
ax_top.set_xticks(energy_ticks_lam)
ax_top.set_xticklabels([f"{hc_eV_nm/l:.1f} eV" for l in energy_ticks_lam], fontsize=8.5, color='#34495E')
ax_top.set_xlabel("单光子能量 $E_\\gamma = hc/\\lambda$ (eV)", fontsize=10, color='#34495E', labelpad=6)

ax.legend(loc='lower left', fontsize=8.2, framealpha=0.95)
ax.grid(True, which='major', alpha=0.25, ls='--')

plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, "fig2_wavelength_material_cliffs.png"), bbox_inches='tight')
plt.close()

# =============================================================================
# FIG 3: NA Physical Limits — Vector Polarization (TE vs TM) & DOF Avalanche
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 5.1))
fig.patch.set_facecolor('white')

na_duv = np.linspace(0.05, 1.50, 300)
n_resist_arf = 1.70
tm_arf = 1.0 - 2.0 * (na_duv / n_resist_arf)**2

na_euv = np.linspace(0.05, 0.90, 300)
n_resist_euv = 0.97
tm_euv = 1.0 - 2.0 * (na_euv / n_resist_euv)**2

ax1.axhline(1.0, color='#1F618D', lw=2.3, label='TE 偏振（电场垂直入射面，对比度恒为 1）')
ax1.plot(na_duv, tm_arf, color='#D35400', lw=2.3, label='TM 偏振（ArF 193i, 光刻胶 $n\\approx 1.70$）')
ax1.plot(na_euv, tm_euv, color='#8E44AD', lw=2.3, ls='--', label='TM 偏振（EUV 13.5 nm, 光刻胶 $n\\approx 0.97$）')
ax1.axhline(0.0, color='#2C3E50', lw=1.2, ls=':')
ax1.fill_between([0, 1.55], -0.8, 0.0, color='#FDEDEC', alpha=0.45)
ax1.text(0.09, -0.56, "对比度反转区 ($\\theta > 45^\\circ, \\cos 2\\theta < 0$)\nTM 分量破坏干涉，必须采用 TE 偏振控制", fontsize=8.2, color='#922B21')

pts_a = [
    (0.93, 1 - 2*(0.93/1.70)**2, "ArF Dry 0.93", '#D35400', (8, 22)),
    (1.35, 1 - 2*(1.35/1.70)**2, "ArF-i 1.35", '#C0392B', (6, 22)),
    (0.33, 1 - 2*(0.33/0.97)**2, "EUV 0.33", '#6C3483', (-56, -22)),
    (0.55, 1 - 2*(0.55/0.97)**2, "High-NA 0.55", '#6C3483', (-84, -14)),
    (0.75, 1 - 2*(0.75/0.97)**2, "Hyper-NA 0.75", '#6C3483', (-88, -12)),
]
for x_p, y_p, lbl, col, ofs in pts_a:
    ax1.scatter([x_p], [y_p], color=col, s=55, zorder=6, edgecolor='white', lw=0.8)
    ax1.annotate(lbl, xy=(x_p, y_p), xytext=ofs, textcoords='offset points',
                 fontsize=8.0, color=col,
                 bbox=dict(boxstyle='round,pad=0.18', facecolor='white', edgecolor=col, alpha=0.88, lw=0.6),
                 arrowprops=dict(arrowstyle='->', color=col, lw=0.85))

ax1.set_xlim(0.05, 1.55)
ax1.set_ylim(-0.75, 1.16)
ax1.set_xlabel("投影物镜数值孔径 $NA$", fontsize=10)
ax1.set_ylabel("双光束矢量干涉因子 $\\vec{E}_1 \\cdot \\vec{E}_2 = \\cos(2\\theta_{\\mathrm{resist}})$", fontsize=10)
ax1.set_title("(a) 高 NA 下的矢量偏振退化：TM 偏振对比度消失与反转", fontsize=11.0, pad=10)
ax1.legend(loc='upper right', fontsize=7.8, framealpha=0.94)
ax1.grid(True, alpha=0.25, ls='--')

na_dry_arr = np.linspace(0.50, 0.96, 200)
dof_dry = 0.5 * 193.368 / (2.0 * (1.0 - np.sqrt(1.0 - na_dry_arr**2)))

na_imm_arr = np.linspace(0.75, 1.40, 200)
dof_imm = 0.5 * 193.368 / (2.0 * (n_w - np.sqrt(n_w**2 - na_imm_arr**2)))

na_euv_arr = np.linspace(0.25, 0.85, 200)
dof_euv = 0.5 * 13.5 / (2.0 * (1.0 - np.sqrt(1.0 - na_euv_arr**2)))

ax2.plot(na_dry_arr, dof_dry, color='#2980B9', lw=2.2, label='ArF 干式 (193 nm, $n=1.0$)')
ax2.plot(na_imm_arr, dof_imm, color='#16A085', lw=2.3, label='ArF 水浸没 (193 nm, $n=1.437$)')
ax2.plot(na_euv_arr, dof_euv, color='#8E44AD', lw=2.3, label='EUV 真空 (13.5 nm, $n=1.0$)')
ax2.set_yscale('log')
ax2.set_xlim(0.22, 1.45)
ax2.set_ylim(5, 620)

dof_pts = [
    (0.93, 0.5*193.368/(2*(1-np.sqrt(1-0.93**2))), "Dry 0.93 (~76 nm)", '#2980B9', (-76, -32)),
    (1.35, 0.5*193.368/(2*(n_w-np.sqrt(n_w**2-1.35**2))), "Imm 1.35 (~51 nm)", '#16A085', (-96, 24)),
    (0.33, 0.5*13.5/(2*(1-np.sqrt(1-0.33**2))), "EUV 0.33 (~60 nm)", '#6C3483', (16, 18)),
    (0.55, 0.5*13.5/(2*(1-np.sqrt(1-0.55**2))), "High-NA 0.55 (~20 nm)", '#6C3483', (18, 16)),
    (0.75, 0.5*13.5/(2*(1-np.sqrt(1-0.75**2))), "Hyper-NA 0.75 (~10 nm)", '#922B21', (20, 14)),
]
for x_p, y_p, lbl, col, ofs in dof_pts:
    ax2.scatter([x_p], [y_p], color=col, s=55, zorder=6, edgecolor='white', lw=0.8)
    ax2.annotate(lbl, xy=(x_p, y_p), xytext=ofs, textcoords='offset points',
                 fontsize=7.9, color=col,
                 bbox=dict(boxstyle='round,pad=0.18', facecolor='white', edgecolor=col, alpha=0.88, lw=0.6),
                 arrowprops=dict(arrowstyle='->', color=col, lw=0.9))

ax2.axhspan(5, 25, color='#FEF9E7', alpha=0.65)
ax2.text(0.835, 6.2, "超浅焦深区 (<25 nm)：迫使光刻胶减薄至 <15–20 nm，加剧 EUV 光子散粒噪声",
         ha='center', va='center', fontsize=7.8, color='#9A7D0A',
         bbox=dict(boxstyle='round,pad=0.2', facecolor='#FEF9E7', edgecolor='#F4D03F', alpha=0.95, lw=0.7))

ax2.set_xlabel("投影物镜数值孔径 $NA$", fontsize=10)
ax2.set_ylabel("实用焦深 $DOF$ (nm, 对数坐标, 取 $k_2=0.5$)", fontsize=10)
ax2.set_title("(b) 焦深随 $NA$ 的二次方雪崩：$DOF = \\frac{k_2 \\lambda}{2(n - \\sqrt{n^2-NA^2})}$", fontsize=11.0, pad=10)
ax2.legend(loc='upper right', fontsize=8.0, framealpha=0.94)
ax2.grid(True, which='both', alpha=0.22, ls='--')

plt.tight_layout(pad=1.5)
plt.savefig(os.path.join(OUT_DIR, "fig3_na_vector_polarization_dof.png"), bbox_inches='tight')
plt.close()

# =============================================================================
# FIG 4: DUV & EUV Ultimate Physical / Engineering Limits Panorama
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.8, 5.4), gridspec_kw={'width_ratios': [1.14, 1.05]})
fig.patch.set_facecolor('white')

categories = [
    "ArF Dry\n0.93 SE",
    "ArF-i 1.35\nSE",
    "ArF-i 1.35\nSADP",
    "ArF-i 1.35\nSAQP",
    "EUV 0.33\nSE",
    "EUV 0.33\nDP",
    "High-NA\n0.55 SE",
    "Hyper-NA\n0.75 SE",
]
x_pos = np.arange(len(categories))
cd_theory = [52.0, 35.8, 17.9, 9.0, 10.2, 5.1, 6.1, 4.5]
cd_hvm    = [60.0, 39.0, 19.5, 10.5, 13.5, 8.5, 8.0, 6.0]
colors_bar = ['#5DADE2', '#2E86C1', '#2874A6', '#1B4F72', '#AF7AC5', '#8E44AD', '#6C3483', '#4A235A']

ax1.bar(x_pos, cd_hvm, width=0.56, color=colors_bar, alpha=0.90, edgecolor='#17202A', lw=0.8, label='工业量产半节距极限 (HVM Half-Pitch)')
ax1.plot(x_pos, cd_theory, color='#E74C3C', marker='o', lw=1.8, ls='--', ms=5.5, label='纯光学理论底线 ($k_1=0.25/N$)')

for i, vh in enumerate(cd_hvm):
    ax1.text(i, vh + 1.2, f"{vh:.1f} nm", ha='center', va='bottom', fontsize=7.6, color='#17202A')

ax1.axvline(3.5, color='#7F8C8D', ls='--', lw=1.3)
ax1.text(1.7, 74, "DUV 193 nm 阵营\n(EPE 误差 + 成本墙)", ha='center', va='top', fontsize=8.6, color='#1B4F72',
         bbox=dict(boxstyle='round,pad=0.3', facecolor='#EBF5FB', edgecolor='#AED6F1'))
ax1.text(5.5, 74, "EUV 13.5 nm 阵营\n(光子散粒噪声 + 焦深墙)", ha='center', va='top', fontsize=8.6, color='#5B2C6F',
         bbox=dict(boxstyle='round,pad=0.3', facecolor='#F5EEF8', edgecolor='#D2B4DE'))

ax1.annotate("Micron 1β DRAM\nDUV SAQP 终极极限", xy=(3, 14.5), xytext=(2.4, 34),
             ha='center', fontsize=7.6, color='#1B4F72',
             bbox=dict(boxstyle='round,pad=0.22', facecolor='white', edgecolor='#AED6F1', alpha=0.92),
             arrowprops=dict(arrowstyle='->', color='#1B4F72', lw=1.0))
ax1.annotate("TSMC N2/A14 & Samsung SF2\n优先 0.33 NA EUV DP", xy=(5, 12.5), xytext=(4.85, 31),
             ha='center', fontsize=7.6, color='#6C3483',
             bbox=dict(boxstyle='round,pad=0.22', facecolor='white', edgecolor='#D2B4DE', alpha=0.92),
             arrowprops=dict(arrowstyle='->', color='#6C3483', lw=1.0))
ax1.annotate("Intel 14A / SK hynix\n率先导入 High-NA 0.55", xy=(6, 12.0), xytext=(6.05, 45),
             ha='center', fontsize=7.6, color='#4A235A',
             bbox=dict(boxstyle='round,pad=0.22', facecolor='white', edgecolor='#AF7AC5', alpha=0.92),
             arrowprops=dict(arrowstyle='->', color='#4A235A', lw=1.0))

ax1.set_xticks(x_pos)
ax1.set_xticklabels(categories, fontsize=7.7)
ax1.set_ylim(0, 78)
ax1.set_ylabel("最小特征半节距 $CD = P/2$ (nm)", fontsize=10)
ax1.set_title("(a) DUV 与 EUV 光学理论极限 vs 晶圆厂工程量产极限", fontsize=11.0, pad=10)
ax1.legend(loc='upper right', fontsize=7.7, framealpha=0.94, bbox_to_anchor=(0.99, 0.80))
ax1.grid(True, axis='y', alpha=0.25, ls='--')

cd_arr = np.linspace(4.0, 20.0, 300)
h_resist = 15.0
abs_car = 1.0 - np.exp(-4.5e-3 * h_resist)
abs_mor = 1.0 - np.exp(-18.0e-3 * h_resist)

def shot_noise_pct(cd_nm, dose_mJ, abs_f):
    phi = (dose_mJ * 1e-3 / 1e14) / E_euv_J
    N_abs = phi * (cd_nm**2) * abs_f
    return 100.0 / np.sqrt(N_abs)

sn_car_30 = shot_noise_pct(cd_arr, 30.0, abs_car)
sn_car_60 = shot_noise_pct(cd_arr, 60.0, abs_car)
sn_mor_30 = shot_noise_pct(cd_arr, 30.0, abs_mor)
sn_mor_80 = shot_noise_pct(cd_arr, 80.0, abs_mor)

ax2.plot(cd_arr, sn_car_30, color='#C0392B', lw=2.3, label='传统 CAR 光刻胶 ($h=15\\,\\mathrm{nm}, 30\\,\\mathrm{mJ/cm}^2$)')
ax2.plot(cd_arr, sn_car_60, color='#E67E22', lw=2.0, ls='--', label='传统 CAR 光刻胶 ($h=15\\,\\mathrm{nm}, 60\\,\\mathrm{mJ/cm}^2$)')
ax2.plot(cd_arr, sn_mor_30, color='#2980B9', lw=2.3, label='金属氧化物 MOR ($h=15\\,\\mathrm{nm}, 30\\,\\mathrm{mJ/cm}^2$)')
ax2.plot(cd_arr, sn_mor_80, color='#1E8449', lw=2.1, ls='-.', label='金属氧化物 MOR ($h=15\\,\\mathrm{nm}, 80\\,\\mathrm{mJ/cm}^2$)')

ax2.axhspan(10.0, 35.0, color='#FDEDEC', alpha=0.50)
ax2.axhline(10.0, color='#922B21', ls=':', lw=1.3)
ax2.text(19.6, 10.6, "随机缺陷高危墙 ($\\sigma_N/N > 10\\%$：断线/桥连/漏孔急剧失控)", ha='right', va='bottom', fontsize=7.8, color='#922B21')

ax2.axvspan(4.0, 5.5, color='#EAECEE', alpha=0.80)
ax2.axvline(5.5, color='#2C3E50', ls='--', lw=1.3)
ax2.text(4.75, 26.8, "二次电子模糊\n(~2 nm) +\n原子尺度墙", ha='center', va='center', fontsize=7.6, color='#2C3E50',
         bbox=dict(boxstyle='round,pad=0.22', facecolor='#F8F9F9', edgecolor='#ABB2B9', alpha=0.95))

for x_c, y_c, lbl_c in [(13.5, 19.0, "0.33 NA\n13.5 nm"), (8.0, 19.0, "High-NA\n8 nm"), (6.0, 22.8, "Hyper-NA\n6 nm")]:
    ax2.axvline(x_c, color='#7F8C8D', ls=':', lw=0.95, alpha=0.75)
    ax2.text(x_c, y_c, lbl_c, ha='center', va='center', fontsize=7.6, color='#34495E',
             bbox=dict(boxstyle='round,pad=0.18', facecolor='white', edgecolor='#BDC3C7', alpha=0.92, lw=0.7))

ax2.set_xlim(4.0, 20.0)
ax2.set_ylim(0, 33)
ax2.set_xlabel("单像素特征半节距 $CD$ (nm，像素面积 $= CD^2$)", fontsize=10)
ax2.set_ylabel("单像素吸收 EUV 光子泊松涨落 $1/\\sqrt{N_{\\mathrm{abs}}}$ (%)", fontsize=10)
ax2.set_title("(b) EUV 终极物理壁垒：单光子 91.8 eV 引发的散粒噪声墙", fontsize=11.0, pad=10)
ax2.legend(loc='upper right', fontsize=7.5, framealpha=0.95)
ax2.grid(True, alpha=0.25, ls='--')

plt.tight_layout(pad=1.5)
plt.savefig(os.path.join(OUT_DIR, "fig4_duv_euv_physical_limits.png"), bbox_inches='tight')
plt.close()

# =============================================================================
# FIG 5: RET Impact on Contrast vs k1 (Singularity at 0.25) & EUV R^N Throughput Cliff
# =============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.1))
fig.patch.set_facecolor('white')

# --- Panel A: Aerial Image Contrast vs k1 across RET strategies ---
k1_grid = np.linspace(0.252, 0.72, 120)
c_coh = [contrast(simulate_aerial_image(k, 'coherent')) for k in k1_grid]
c_disk = [contrast(simulate_aerial_image(k, 'disk', sigma=0.6)) for k in k1_grid]
c_ann = [contrast(simulate_aerial_image(k, 'annular')) for k in k1_grid]
c_dip = [contrast(simulate_aerial_image(k, 'dipole')) for k in k1_grid]
c_dip_psm = [contrast(simulate_aerial_image(k, 'dipole', att_trans=0.06)) for k in k1_grid]

ax1.plot(k1_grid, c_coh, color='#7F8C8D', lw=1.9, ls=':', label='近相干正入射 ($\\sigma=0.05$, $k_1=0.50$ 陡崖)')
ax1.plot(k1_grid, c_disk, color='#2980B9', lw=2.1, ls='--', label='传统圆盘照明 ($\\sigma=0.60$, 二元掩模)')
ax1.plot(k1_grid, c_ann, color='#16A085', lw=2.2, label='环形离轴照明 (Annular $0.6/0.9$, 二元掩模)')
ax1.plot(k1_grid, c_dip, color='#D35400', lw=2.3, label='强偶极照明 (Dipole $0.84\\text{--}0.96$, 二元掩模)')
ax1.plot(k1_grid, c_dip_psm, color='#C0392B', lw=2.4, label='强偶极 + 6% 衰减相移掩模 (Att-PSM)')

ax1.axvline(0.25, color='#922B21', ls='--', lw=1.5)
ax1.axvspan(0.22, 0.25, color='#FDEDEC', alpha=0.75)
ax1.text(0.235, 0.50, "经典单次曝光物理禁区\n($k_1 < 0.25$)", ha='center', va='center',
         fontsize=8.2, color='#922B21', rotation=90)
ax1.axvline(0.28, color='#2C3E50', ls=':', lw=1.1)
ax1.annotate("先进制程单曝量产极限\n($k_1 \\approx 0.28$)", xy=(0.28, 0.78), xytext=(0.35, 0.22),
             ha='center', fontsize=8.0, color='#17202A',
             bbox=dict(boxstyle='round,pad=0.22', facecolor='white', edgecolor='#ABB2B9', alpha=0.94),
             arrowprops=dict(arrowstyle='->', color='#2C3E50', lw=1.0))

ax1.set_xlim(0.22, 0.72)
ax1.set_ylim(-0.02, 1.06)
ax1.set_xlabel("无量纲工艺系数 $k_1 = CD \\cdot NA / \\lambda$", fontsize=10)
ax1.set_ylabel("像面光强对比度 $(I_{\\max}-I_{\\min})/(I_{\\max}+I_{\\min})$", fontsize=10)
ax1.set_title("(a) 不同 RET 策略如何挽救低 $k_1$ 对比度（及 0.25 奇点）", fontsize=11.0, pad=10)
ax1.legend(loc='lower right', fontsize=7.6, framealpha=0.94)
ax1.grid(True, alpha=0.25, ls='--')

# --- Panel B: EUV Optical Train Throughput R^N (13.5 nm Mo/Si vs 6.7 nm La/B4C) ---
N_mirrors = np.arange(1, 14)
T_mosi_70 = 100.0 * (0.70 ** N_mirrors)
T_lab_60 = 100.0 * (0.60 ** N_mirrors)
T_lab_55 = 100.0 * (0.55 ** N_mirrors)
T_lab_45 = 100.0 * (0.45 ** N_mirrors)

ax2.plot(N_mirrors, T_mosi_70, color='#6C3483', marker='o', ms=5, lw=2.4, label='13.5 nm Mo/Si 多层镜 ($R=70\\%$，量产成熟)')
ax2.plot(N_mirrors, T_lab_60, color='#2980B9', marker='s', ms=4.5, lw=2.0, ls='--', label='6.7 nm $\\mathrm{La/B}_4\\mathrm{C}$ 乐观上限 ($R=60\\%$)')
ax2.plot(N_mirrors, T_lab_55, color='#D35400', marker='^', ms=4.5, lw=2.2, ls='-.', label='6.7 nm $\\mathrm{La/B}_4\\mathrm{C}$ 典型实验 ($R=55\\%$)')
ax2.plot(N_mirrors, T_lab_45, color='#C0392B', marker='v', ms=4.5, lw=1.9, ls=':', label='6.7 nm $\\mathrm{La/B}_4\\mathrm{C}$ 界面退化 ($R=45\\%$)')

ax2.set_yscale('log')
ax2.axvline(11, color='#2C3E50', ls='--', lw=1.3)
ax2.axvspan(10, 12, color='#F4ECF7', alpha=0.55)
ax2.text(11.0, 52, "EUV 整机反射镜数\n($N \\approx 10$–$12$)", ha='center', va='center', fontsize=8.0, color='#4A235A',
         bbox=dict(boxstyle='round,pad=0.22', facecolor='white', edgecolor='#D2B4DE', alpha=0.94))

# Annotate 11-mirror gap (1.98% vs 0.14% -> 14.2x drop)
y_top_11 = 100.0 * (0.70 ** 11)
y_bot_11 = 100.0 * (0.55 ** 11)
ax2.annotate("", xy=(11, y_bot_11), xytext=(11, y_top_11),
             arrowprops=dict(arrowstyle='<->', color='#922B21', lw=1.8))
ax2.annotate("11 镜总透过率差 14.2 倍!\n(1.98% vs 0.14%)", xy=(11, np.sqrt(y_top_11 * y_bot_11)), xytext=(6.0, 0.25),
             ha='center', va='center', fontsize=8.2, color='#922B21',
             bbox=dict(boxstyle='round,pad=0.28', facecolor='#FFF5F5', edgecolor='#E6B0AA', alpha=0.95),
             arrowprops=dict(arrowstyle='->', color='#922B21', lw=1.1))

ax2.set_xlim(1, 13.5)
ax2.set_ylim(0.005, 110)
ax2.set_xticks(N_mirrors)
ax2.set_xlabel("光刻机整机布拉格反射镜数量 $N$（含照明 + 掩模 + 物镜）", fontsize=10)
ax2.set_ylabel("光学链路总光强透过率 $R^N$ (%，对数坐标)", fontsize=10)
ax2.set_title("(b) 为什么 6.7 nm BEUV 被阻击：多层镜 $R^N$ 指数雪崩", fontsize=11.0, pad=10)
ax2.legend(loc='lower left', fontsize=7.6, framealpha=0.94)
ax2.grid(True, which='both', alpha=0.22, ls='--')

plt.tight_layout(pad=1.5)
plt.savefig(os.path.join(OUT_DIR, "fig5_k1_ret_euv_throughput.png"), bbox_inches='tight')
plt.close()

print("All 5 figures generated successfully in:", OUT_DIR)
