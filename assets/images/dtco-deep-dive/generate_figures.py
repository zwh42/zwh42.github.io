import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

# Configure publication-grade matplotlib style with CJK support
plt.rcParams['font.sans-serif'] = ['Heiti SC', 'Arial Unicode MS', 'Hiragino Sans GB', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['mathtext.fontset'] = 'stix'
plt.rcParams['figure.dpi'] = 300
plt.rcParams['savefig.dpi'] = 300
plt.rcParams['axes.linewidth'] = 0.9

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT_DIR, exist_ok=True)

# Harmonized scientific palette (matches site editorial dark/light legibility on clean white figure card)
C_NAVY   = '#1B365D'
C_BLUE   = '#2B6CB0'
C_SKY    = '#63B3ED'
C_TEAL   = '#0F766E'
C_MINT   = '#5EEAD4'
C_AMBER  = '#D97706'
C_CORAL  = '#C53030'
C_PURPLE = '#6B46C1'
C_SLATE  = '#475569'
C_BG_SUB = '#F8FAFC'
C_GRID   = '#E2E8F0'


def draw_box(ax, x, y, w, h, text, fc='#FFFFFF', ec=C_NAVY, lw=1.2,
             fontsize=8.5, fontweight='normal', text_color='#0F172A',
             radius=0.02, zorder=3, va='center', ha='center'):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.008,rounding_size={radius}",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=zorder
    )
    ax.add_patch(box)
    ax.text(x + w / 2, y + h / 2, text, ha=ha, va=va,
            fontsize=fontsize, fontweight=fontweight, color=text_color,
            zorder=zorder + 1, linespacing=1.35)
    return box


def draw_arrow(ax, x1, y1, x2, y2, color=C_SLATE, lw=1.3, style='-|>',
               rad=0.0, ls='-', zorder=4, mutation_scale=11):
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle=style,
        connectionstyle=f"arc3,rad={rad}",
        color=color, linewidth=lw, linestyle=ls,
        mutation_scale=mutation_scale, zorder=zorder
    )
    ax.add_patch(arr)
    return arr


# =============================================================================
# Figure 1: Evolution of Scaling Paradigms & Area Scaling Drivers (28nm -> A7)
# =============================================================================
def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.0, 6.2), gridspec_kw={'width_ratios': [1.05, 1.15]})
    fig.patch.set_facecolor('white')

    # --- Panel (a): Quantitative Scaling Driver Shift & Standard Cell Track Height ---
    nodes = ['28nm\nPlanar', '16/14nm\nFinFET', '7nm\nFinFET', '5nm\nFinFET',
             '3nm\nFinFET/GAA', '2nm/18A\nGAA+BSPDN', 'A14/14A\nGAA+High-NA', 'A7\nCFET']
    x = np.arange(len(nodes))

    # Indicative share (%) of generational logic density gain from pure pitch shrink vs DTCO/STCO boosters
    # Grounded in industry disclosures (imec, Intel, TSMC, Applied Materials / SPIE DTCO reviews)
    pitch_share = np.array([78, 56, 48, 45, 38, 30, 28, 22])
    dtco_share  = np.array([22, 44, 52, 55, 62, 62, 58, 53])
    stco_share  = np.array([ 0,  0,  0,  0,  0,  8, 14, 25])

    tracks = np.array([12.0, 9.0, 6.5, 6.0, 5.5, 5.0, 4.5, 3.5])

    w = 0.56
    ax1.bar(x, pitch_share, w, label='纯几何节距微缩 (CPP × MMP)', color='#3B82F6', edgecolor='#1D4ED8', linewidth=0.7, zorder=3)
    ax1.bar(x, dtco_share, w, bottom=pitch_share, label='DTCO 架构助推器 (Track/SDB/COAG/BSPDN/CFET)', color='#0D9488', edgecolor='#0F766E', linewidth=0.7, zorder=3)
    ax1.bar(x, stco_share, w, bottom=pitch_share + dtco_share, label='STCO / 3D 异构系统协同 (混合键合 / CMOS 2.0)', color='#8B5CF6', edgecolor='#6D28D9', linewidth=0.7, zorder=3)

    ax1.set_ylim(0, 118)
    ax1.set_ylabel('世代逻辑密度微缩贡献占比（示意口径, %）', fontsize=10, fontweight='bold', color=C_NAVY)
    ax1.set_xticks(x)
    ax1.set_xticklabels(nodes, fontsize=8.0, color='#1E293B')
    ax1.grid(axis='y', linestyle='--', alpha=0.5, color='#CBD5E1', zorder=0)
    ax1.set_facecolor(C_BG_SUB)

    # Secondary axis: Standard Cell Track Height
    ax1_r = ax1.twinx()
    ax1_r.plot(x, tracks, color=C_CORAL, marker='o', markersize=6.5, linewidth=2.2,
               markerfacecolor='white', markeredgewidth=2.0, label='标准单元高度 (Tracks)', zorder=5)
    for xi, tr in zip(x, tracks):
        ax1_r.annotate(f'{tr:g}T', (xi, tr), textcoords='offset points', xytext=(0, 8),
                       ha='center', fontsize=8.0, fontweight='bold', color=C_CORAL,
                       bbox=dict(boxstyle='round,pad=0.15', fc='white', ec='none', alpha=0.82), zorder=6)
    ax1_r.set_ylim(0, 14.5)
    ax1_r.set_ylabel('典型高密度标准单元高度（Metal Tracks）', fontsize=10, fontweight='bold', color=C_CORAL)
    ax1_r.tick_params(axis='y', colors=C_CORAL)

    ax1.axvline(1.5, color='#64748B', linestyle=':', linewidth=1.2, zorder=2)
    ax1.text(1.58, 108, 'DTCO 接棒主力\n(>50% 微缩贡献)', fontsize=8.0, color=C_TEAL, fontweight='bold',
             bbox=dict(boxstyle='round,pad=0.25', fc='#F0FDFA', ec=C_TEAL, lw=0.8))

    # Combined legend
    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax1_r.get_legend_handles_labels()
    ax1.legend(h1 + h2, l1 + l2, loc='lower left', fontsize=7.6, framealpha=0.95, edgecolor='#CBD5E1')
    ax1.set_title('(a) 逻辑微缩驱动力迁移与标准单元高度压缩趋势', fontsize=11.2, fontweight='bold', color=C_NAVY, pad=10)

    # --- Panel (b): Four-Era Paradigm Evolution Swimlanes ---
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    ax2.axis('off')
    ax2.set_title('(b) 四代半导体设计–工艺协同范式演进对比', fontsize=11.2, fontweight='bold', color=C_NAVY, pad=10)

    eras = [
        {
            'y': 0.77, 'h': 0.19, 'fc': '#EFF6FF', 'ec': '#2563EB', 'badge_fc': '#1D4ED8',
            'era': '1. 快乐微缩时代\n(1970s–2004)\n≥ 90 nm',
            'flow': [('工艺 / 器件\n(等比例微缩)', 0.28, 0.20), ('单向交付 PDK\n(黑盒设计规则)', 0.53, 0.20), ('电路 / 版图设计\n(自由二维绘制)', 0.78, 0.20)],
            'arrow_mode': 'oneway',
            'note': '物理特征：Dennard 缩放成立，λ 与特征尺寸同步缩小，工艺与设计解耦。'
        },
        {
            'y': 0.53, 'h': 0.19, 'fc': '#FEF3C7', 'ec': '#D97706', 'badge_fc': '#B45309',
            'era': '2. DFM / RET 时代\n(2005–2012)\n65 nm – 28 nm',
            'flow': [('工艺定义 +\n193i 光刻窗口', 0.28, 0.20), ('复杂规则墙 +\nOPC / RET 补丁', 0.53, 0.20), ('版图设计 +\nDFM 热点修补', 0.78, 0.20)],
            'arrow_mode': 'patch',
            'note': '物理特征：193 nm 波长停滞、亚波长成像失真，靠单向“设计后修补”难以为继。'
        },
        {
            'y': 0.29, 'h': 0.19, 'fc': '#CCFBF1', 'ec': '#0F766E', 'badge_fc': '#0F766E',
            'era': '3. DTCO 时代\n(2012–2024)\n20 nm – 2 nm',
            'flow': [('FEOL/MOL/BEOL\nFinFET/GAA/EUV', 0.28, 0.20), ('冻结前双向寻优\nTCAD↔vPDK↔SMO', 0.53, 0.20), ('标准单元架构\nSDB/COAG/BSPDN', 0.78, 0.20)],
            'arrow_mode': 'bidir',
            'note': '物理特征：多曝/FinFET/EUV 迫使工艺与标准单元在节点定义期联合优化 PPAC。'
        },
        {
            'y': 0.05, 'h': 0.19, 'fc': '#F3E8FF', 'ec': '#7C3AED', 'badge_fc': '#6D28D9',
            'era': '4. STCO / CMOS 2.0\n(2025–2035+)\nA14 / A7 及以后',
            'flow': [('系统架构 / AI负载\nChiplet 与功能切分', 0.28, 0.20), ('3D 混合键合 +\n双面加工/热电协同', 0.53, 0.20), ('异构工艺层\nCFET/High-NA/内存', 0.78, 0.20)],
            'arrow_mode': 'full3d',
            'note': '物理特征：跳出单一 2D 工艺平面，将系统架构、3D 堆叠与定制工艺层全栈联合优化。'
        }
    ]

    for e in eras:
        # Outer lane
        lane = FancyBboxPatch((0.01, e['y']), 0.98, e['h'],
                              boxstyle="round,pad=0.005,rounding_size=0.015",
                              facecolor=e['fc'], edgecolor=e['ec'], linewidth=1.2, zorder=1)
        ax2.add_patch(lane)
        # Left Era Badge
        draw_box(ax2, 0.025, e['y'] + 0.035, 0.215, e['h'] - 0.055, e['era'],
                 fc=e['badge_fc'], ec=e['badge_fc'], text_color='white',
                 fontsize=7.8, fontweight='bold', radius=0.012, zorder=3)
        # Three boxes in row
        for label, bx, bw in e['flow']:
            draw_box(ax2, bx, e['y'] + 0.055, bw, e['h'] - 0.075, label,
                     fc='white', ec=e['ec'], lw=1.0, fontsize=7.6, fontweight='bold',
                     text_color='#0F172A', radius=0.010, zorder=3)

        # Arrows between boxes
        mid_y = e['y'] + 0.055 + (e['h'] - 0.075) / 2
        if e['arrow_mode'] == 'oneway':
            draw_arrow(ax2, 0.485, mid_y, 0.525, mid_y, color=e['ec'], lw=1.5)
            draw_arrow(ax2, 0.735, mid_y, 0.775, mid_y, color=e['ec'], lw=1.5)
        elif e['arrow_mode'] == 'patch':
            draw_arrow(ax2, 0.485, mid_y + 0.012, 0.525, mid_y + 0.012, color=e['ec'], lw=1.4)
            draw_arrow(ax2, 0.735, mid_y + 0.012, 0.775, mid_y + 0.012, color=e['ec'], lw=1.4)
            draw_arrow(ax2, 0.775, mid_y - 0.016, 0.735, mid_y - 0.016, color=C_CORAL, lw=1.1, ls='--')
        else:
            draw_arrow(ax2, 0.485, mid_y, 0.525, mid_y, color=e['ec'], lw=1.6, style='<|-|>')
            draw_arrow(ax2, 0.735, mid_y, 0.775, mid_y, color=e['ec'], lw=1.6, style='<|-|>')

        # Bottom summary note inside lane
        ax2.text(0.28, e['y'] + 0.016, e['note'], fontsize=7.3, color='#334155', va='bottom', ha='left', zorder=4)

    plt.tight_layout(w_pad=2.0)
    out = os.path.join(OUT_DIR, 'fig1_dtco_paradigm_evolution.png')
    plt.savefig(out, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print("Saved:", out)


# =============================================================================
# Figure 2: Anatomy of DTCO Scaling Boosters (Cell Width & Track Height)
# =============================================================================
def make_fig2():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.0, 6.4), gridspec_kw={'width_ratios': [1.22, 1.0]})
    fig.patch.set_facecolor('white')

    # --- Panel (a): Visual Anatomy of Standard Cell Scaling Boosters ---
    ax1.set_xlim(0, 1)
    ax1.set_ylim(0, 1)
    ax1.axis('off')
    ax1.set_title('(a) 标准单元核心 DTCO 助推器（Scaling Boosters）几何机理', fontsize=11.0, fontweight='bold', color=C_NAVY, pad=10)

    # Top half: Horizontal shrink (DDB -> SDB)
    top_bg = FancyBboxPatch((0.01, 0.57), 0.98, 0.41, boxstyle="round,pad=0.005,rounding_size=0.015",
                            facecolor='#F8FAFC', edgecolor='#CBD5E1', lw=1.1, zorder=1)
    ax1.add_patch(top_bg)
    ax1.text(0.03, 0.945, '横向宽度微缩：双扩散断口 (DDB)  →  单扩散断口 (SDB)，单单元节省 1 个 CPP (~15–20% 宽度)',
             fontsize=8.6, fontweight='bold', color=C_NAVY, va='center')

    # DDB diagram (left)
    ax1.text(0.24, 0.89, '传统 DDB（需 2 根 Dummy Gate 隔离）', fontsize=8.0, fontweight='bold', color=C_SLATE, ha='center')
    # Active regions
    ax1.add_patch(patches.Rectangle((0.04, 0.65), 0.14, 0.17, fc='#BFDBFE', ec='#2563EB', lw=1.0, zorder=2))
    ax1.add_patch(patches.Rectangle((0.28, 0.65), 0.14, 0.17, fc='#FBCFE8', ec='#DB2777', lw=1.0, zorder=2))
    # Gates: active + 2 dummy + active
    for gx, is_dummy in [(0.08, False), (0.14, False), (0.20, True), (0.26, True), (0.32, False), (0.38, False)]:
        fc = '#94A3B8' if is_dummy else '#1E293B'
        ax1.add_patch(patches.Rectangle((gx - 0.011, 0.635), 0.022, 0.215, fc=fc, ec='none', zorder=3))
        if is_dummy:
            ax1.text(gx, 0.858, 'D', fontsize=6.8, ha='center', color='#475569', fontweight='bold')
    ax1.text(0.11, 0.614, 'Cell A 有源区', fontsize=6.8, ha='center', va='center', color='#1E3A8A', fontweight='bold', zorder=5)
    ax1.text(0.35, 0.614, 'Cell B 有源区', fontsize=6.8, ha='center', va='center', color='#831843', fontweight='bold', zorder=5)
    # Bracket for 2 CPP overhead
    draw_arrow(ax1, 0.19, 0.618, 0.27, 0.618, color=C_CORAL, lw=1.3, style='<|-|>', mutation_scale=8)
    ax1.text(0.23, 0.592, '2 CPP 浪费', fontsize=7.0, ha='center', va='center', color=C_CORAL, fontweight='bold')

    # Transition arrow
    draw_arrow(ax1, 0.455, 0.74, 0.525, 0.74, color=C_TEAL, lw=2.2, mutation_scale=14)
    ax1.text(0.49, 0.785, '深槽刻蚀\n填介质隔离', fontsize=7.0, ha='center', color=C_TEAL, fontweight='bold')

    # SDB diagram (right)
    ax1.text(0.75, 0.895, 'SDB（仅 1 根隔离沟槽，节省 1 CPP）', fontsize=8.0, fontweight='bold', color=C_TEAL, ha='center')
    ax1.add_patch(patches.Rectangle((0.55, 0.65), 0.14, 0.17, fc='#BFDBFE', ec='#2563EB', lw=1.0, zorder=2))
    ax1.add_patch(patches.Rectangle((0.73, 0.65), 0.14, 0.17, fc='#FBCFE8', ec='#DB2777', lw=1.0, zorder=2))
    for gx in [0.59, 0.65, 0.77, 0.83]:
        ax1.add_patch(patches.Rectangle((gx - 0.011, 0.635), 0.022, 0.215, fc='#1E293B', ec='none', zorder=3))
    ax1.text(0.62, 0.614, 'Cell A', fontsize=6.8, ha='center', va='center', color='#1E3A8A', fontweight='bold', zorder=5)
    ax1.text(0.80, 0.614, 'Cell B', fontsize=6.8, ha='center', va='center', color='#831843', fontweight='bold', zorder=5)
    # Single dielectric cut
    ax1.add_patch(patches.Rectangle((0.71 - 0.012, 0.635), 0.024, 0.215, fc='#FEF08A', ec='#CA8A04', lw=1.0, hatch='///', zorder=3))
    ax1.text(0.71, 0.862, 'SDB 介质切槽', fontsize=6.8, ha='center', color='#854D0E', fontweight='bold')
    # Saved space
    ax1.add_patch(patches.Rectangle((0.89, 0.635), 0.065, 0.215, fc='#DCFCE7', ec='#16A34A', lw=1.0, ls='--', zorder=2))
    ax1.text(0.922, 0.742, '净省\n1 CPP', fontsize=7.3, ha='center', va='center', color='#15803D', fontweight='bold')

    # Bottom half: Vertical shrink (7.5T -> 5T BSPDN+COAG -> 3.5T CFET)
    bot_bg = FancyBboxPatch((0.01, 0.02), 0.98, 0.51, boxstyle="round,pad=0.005,rounding_size=0.015",
                            facecolor='#F8FAFC', edgecolor='#CBD5E1', lw=1.1, zorder=1)
    ax1.add_patch(bot_bg)
    ax1.text(0.03, 0.495, '纵向高度微缩：COAG + Fin 减鳍/GAA 调宽 + 背面供电 (BSPDN) + CFET 垂直堆叠（7.5T → 3.5T）',
             fontsize=8.6, fontweight='bold', color=C_NAVY, va='center')

    # Three vertical cell cartoons side-by-side
    # 1) 7.5T Traditional FinFET
    cx, cy, cw, ch = 0.04, 0.06, 0.26, 0.37
    ax1.add_patch(patches.Rectangle((cx, cy), cw, ch, fc='white', ec='#64748B', lw=1.1, zorder=2))
    ax1.text(cx + cw/2, cy + ch + 0.018, '7.5T 传统前道供电 FinFET', fontsize=7.8, fontweight='bold', ha='center', color=C_SLATE)
    # VDD/VSS frontside thick rails
    ax1.add_patch(patches.Rectangle((cx, cy + ch - 0.045), cw, 0.045, fc='#FCA5A5', ec='#DC2626', lw=0.8, zorder=3))
    ax1.add_patch(patches.Rectangle((cx, cy), cw, 0.045, fc='#93C5FD', ec='#2563EB', lw=0.8, zorder=3))
    ax1.text(cx + cw/2, cy + ch - 0.022, '前道 VDD (占宽轨)', fontsize=6.6, ha='center', va='center', color='#7F1D1D', fontweight='bold', zorder=4)
    ax1.text(cx + cw/2, cy + 0.022, '前道 VSS (占宽轨)', fontsize=6.6, ha='center', va='center', color='#1E3A8A', fontweight='bold', zorder=4)
    # pMOS & nMOS active with big gap in middle for gate contact
    ax1.add_patch(patches.Rectangle((cx + 0.02, cy + 0.22), cw - 0.04, 0.085, fc='#FDE68A', ec='#D97706', lw=0.8, zorder=3))
    ax1.add_patch(patches.Rectangle((cx + 0.02, cy + 0.065), cw - 0.04, 0.085, fc='#BAE6FD', ec='#0284C7', lw=0.8, zorder=3))
    ax1.text(cx + cw/2, cy + 0.262, 'pMOS (3 Fins)', fontsize=7.0, ha='center', va='center', zorder=4)
    ax1.text(cx + cw/2, cy + 0.107, 'nMOS (3 Fins)', fontsize=7.0, ha='center', va='center', zorder=4)
    # Gate contact stuck in middle gap
    ax1.add_patch(patches.Rectangle((cx + 0.09, cy + 0.165), 0.08, 0.04, fc='#E2E8F0', ec='#475569', lw=0.8, zorder=3))
    ax1.text(cx + cw/2, cy + 0.185, '栅接触占位', fontsize=6.3, ha='center', va='center', color='#334155', zorder=4)

    draw_arrow(ax1, 0.31, 0.245, 0.355, 0.245, color=C_TEAL, lw=1.8, mutation_scale=11)

    # 2) 5T GAA + COAG + BSPDN
    cx2, cy2, cw2, ch2 = 0.365, 0.11, 0.26, 0.27
    ax1.add_patch(patches.Rectangle((cx2, cy2), cw2, ch2, fc='white', ec=C_TEAL, lw=1.3, zorder=2))
    ax1.text(cx2 + cw2/2, cy2 + ch2 + 0.018, '5T GAA + COAG + BSPDN', fontsize=7.8, fontweight='bold', ha='center', color=C_TEAL)
    # Thin signal tracks only; power moved to backside
    ax1.add_patch(patches.Rectangle((cx2 + 0.02, cy2 + 0.155), cw2 - 0.04, 0.095, fc='#FDE68A', ec='#D97706', lw=0.8, zorder=3))
    ax1.add_patch(patches.Rectangle((cx2 + 0.02, cy2 + 0.02), cw2 - 0.04, 0.095, fc='#BAE6FD', ec='#0284C7', lw=0.8, zorder=3))
    ax1.text(cx2 + cw2/2 + 0.014, cy2 + 0.205, 'pMOS 纳米片 (可调宽)', fontsize=6.6, ha='center', va='center', zorder=4)
    ax1.text(cx2 + cw2/2 + 0.014, cy2 + 0.068, 'nMOS 纳米片 (可调宽)', fontsize=6.6, ha='center', va='center', zorder=4)
    # COAG directly on active (crisp square contact pad on left edge of active)
    ax1.add_patch(patches.Rectangle((cx2 + 0.026, cy2 + 0.191), 0.022, 0.028, fc=C_CORAL, ec='white', lw=0.8, zorder=5))
    ax1.text(cx2 + cw2/2, cy2 + 0.135, 'COAG 直接落孔于有源区上方', fontsize=6.4, ha='center', va='center', color=C_CORAL, fontweight='bold', zorder=4)
    # Backside power badge below
    draw_box(ax1, cx2, cy2 - 0.055, cw2, 0.042, '背面供电轨 (PowerVia / SPR)', fc='#CCFBF1', ec=C_TEAL, lw=0.8, fontsize=6.6, fontweight='bold', text_color=C_TEAL, radius=0.006)

    draw_arrow(ax1, 0.635, 0.245, 0.68, 0.245, color=C_PURPLE, lw=1.8, mutation_scale=11)

    # 3) 3.5T CFET (n/p stacked vertically)
    cx3, cy3, cw3, ch3 = 0.69, 0.155, 0.26, 0.18
    ax1.add_patch(patches.Rectangle((cx3, cy3), cw3, ch3, fc='white', ec=C_PURPLE, lw=1.3, zorder=2))
    ax1.text(cx3 + cw3/2, cy3 + ch3 + 0.018, '3.5T/3T CFET + 双面互联', fontsize=7.8, fontweight='bold', ha='center', color=C_PURPLE)
    # Stacked box showing pMOS on top of nMOS in Z-axis
    ax1.add_patch(patches.Rectangle((cx3 + 0.025, cy3 + 0.03), cw3 - 0.05, 0.12, fc='#EDE9FE', ec=C_PURPLE, lw=1.0, zorder=3))
    ax1.text(cx3 + cw3/2, cy3 + 0.115, '顶层 pMOS (正面信号)', fontsize=6.8, ha='center', va='center', color='#4C1D95', fontweight='bold', zorder=4)
    ax1.plot([cx3 + 0.035, cx3 + cw3 - 0.035], [cy3 + 0.09, cy3 + 0.09], color=C_PURPLE, ls='--', lw=0.9, zorder=4)
    ax1.text(cx3 + cw3/2, cy3 + 0.06, '底层 nMOS (垂直叠放)', fontsize=6.8, ha='center', va='center', color='#4C1D95', fontweight='bold', zorder=4)
    draw_box(ax1, cx3, cy3 - 0.065, cw3, 0.05, '彻底消除 n-p 平面间距\n+ 背面供电/局域互联', fc='#F3E8FF', ec=C_PURPLE, lw=0.8, fontsize=6.4, fontweight='bold', text_color='#5B21B6', radius=0.006)

    # --- Panel (b): Quantitative Standard Cell Area Bridge (14nm -> A7 CFET) ---
    # Cell Area = (N_CPP * CPP) * (N_Tracks * MMP), representative NAND2/INV2x logic cell (effective width = 4 CPP under DDB -> 3 CPP under SDB)
    stages = [
        '16/14nm\n(9T, DDB)\nCPP70/M64',
        '仅几何缩\n→7nm 节距\nCPP54/M40',
        '+ DTCO:\nSDB+COAG\n(9T→6T)',
        '仅几何缩\n→2nm 节距\nCPP45/M24',
        '+ DTCO:\nGAA+BSPDN\n(6T→5T)',
        '+ DTCO:\nCFET 3D\n(3.5T, M16)'
    ]
    # Exact calculation in um^2 * 1000 (= 10^-3 um^2 = 1000 nm^2)
    # 16nm: (4*70) * (9*64) = 280 * 576 = 161,280 nm^2 -> 100%
    # 7nm pitch only (keep 4 CPP, 9T): (4*54)*(9*40) = 216 * 360 = 77,760 nm^2 -> 48.2%
    # 7nm + SDB(3 CPP) + COAG/6T: (3*54)*(6*40) = 162 * 240 = 38,880 nm^2 -> 24.1%
    # 2nm pitch only (keep 3 CPP, 6T): (3*45)*(6*24) = 135 * 144 = 19,440 nm^2 -> 12.1%
    # 2nm + BSPDN/5T: (3*45)*(5*24) = 135 * 120 = 16,200 nm^2 -> 10.0%
    # A7 CFET (3*40)*(3.5*16) = 120 * 56 = 6,720 nm^2 -> 4.2%
    areas_nm2 = np.array([161.3, 77.8, 38.9, 19.4, 16.2, 6.7])  # in 10^3 nm^2
    colors_b = ['#64748B', '#3B82F6', '#0D9488', '#3B82F6', '#0D9488', '#7C3AED']

    xb = np.arange(len(stages))
    bars = ax2.bar(xb, areas_nm2, width=0.58, color=colors_b, edgecolor='#1E293B', linewidth=0.8, zorder=3)
    ax2.set_yscale('log')
    ax2.set_ylim(3.5, 320)
    ax2.set_ylabel(r'等效典型 2 输入逻辑单元面积（$10^3\,\mathrm{nm}^2$，对数坐标）', fontsize=9.8, fontweight='bold', color=C_NAVY)
    ax2.set_xticks(xb)
    ax2.set_xticklabels(stages, fontsize=7.6, color='#1E293B')
    ax2.grid(axis='y', which='both', linestyle='--', alpha=0.45, color='#CBD5E1', zorder=0)
    ax2.set_facecolor(C_BG_SUB)

    # Annotate exact values and step reduction percentages
    for i, (val, b) in enumerate(zip(areas_nm2, bars)):
        rel = val / areas_nm2[0] * 100
        ax2.text(i, val * 1.12, f'{val:.1f}k\n({rel:.1f}%)', ha='center', va='bottom',
                 fontsize=7.6, fontweight='bold', color='#0F172A', zorder=5)
        if i > 0:
            drop = (1 - val / areas_nm2[i - 1]) * 100
            tag_c = C_TEAL if i in [2, 4] else (C_PURPLE if i == 5 else C_BLUE)
            ax2.annotate(f'-{drop:.0f}%', xy=(i - 0.5, np.sqrt(val * areas_nm2[i - 1]) * 1.18),
                         ha='center', va='center', fontsize=7.4, fontweight='bold', color=tag_c,
                         bbox=dict(boxstyle='round,pad=0.15', fc='white', ec=tag_c, lw=0.7), zorder=6)

    # Legend patches for Panel (b)
    leg_p = [
        patches.Patch(fc='#64748B', ec='#1E293B', label='基准节点 (16/14nm FinFET)'),
        patches.Patch(fc='#3B82F6', ec='#1E293B', label='仅靠光刻节距微缩 (CPP / MMP)'),
        patches.Patch(fc='#0D9488', ec='#1E293B', label='平面 DTCO 助推器 (SDB / COAG / BSPDN)'),
        patches.Patch(fc='#7C3AED', ec='#1E293B', label='三维器件架构跃迁 (CFET + 高密度 BSPDN)')
    ]
    ax2.legend(handles=leg_p, loc='upper right', fontsize=7.6, framealpha=0.95, edgecolor='#CBD5E1')
    ax2.set_title(r'(b) 定量分解：$\mathrm{Area}=(N_{\mathrm{CPP}}\cdot\mathrm{CPP})\times(N_{\mathrm{T}}\cdot\mathrm{MMP})$',
                  fontsize=10.8, fontweight='bold', color=C_NAVY, pad=10)

    plt.tight_layout(w_pad=1.8)
    out = os.path.join(OUT_DIR, 'fig2_dtco_scaling_boosters_cell.png')
    plt.savefig(out, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print("Saved:", out)


# =============================================================================
# Figure 3: Fab-Scale End-to-End DTCO Closed-Loop (SW/HW & Cross-Process)
# =============================================================================
def make_fig3():
    fig, ax = plt.subplots(figsize=(15.5, 8.2))
    fig.patch.set_facecolor('white')
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    ax.text(0.5, 0.975, '晶圆厂量产级 DTCO 全链路协同架构：软件/EDA 工具栈与 Fab 跨工艺模块闭环',
            ha='center', va='center', fontsize=13.0, fontweight='bold', color=C_NAVY)

    # --- Top Band: 6 Lifecycle Stages ---
    stage_bg = FancyBboxPatch((0.01, 0.80), 0.98, 0.145, boxstyle="round,pad=0.004,rounding_size=0.012",
                              facecolor='#EFF6FF', edgecolor='#3B82F6', lw=1.1, zorder=1)
    ax.add_patch(stage_bg)
    ax.text(0.022, 0.922, '第一层：节点全生命周期阶段（T-48 个月至 T0 量产，持续迭代）',
            fontsize=9.0, fontweight='bold', color='#1D4ED8', ha='left', va='center')

    stages = [
        ('Stage 1\nPathfinding 探路', 'T-48m ~ T-36m\n器件/光刻/电源架构'),
        ('Stage 2\n虚拟晶圆厂与 vPDK', 'T-36m ~ T-24m\nTCAD + 预测模型'),
        ('Stage 3\n单元与 PPA 闭环', 'T-24m ~ T-18m\nRO / Mini-Block'),
        ('Stage 4\n早期 PDK & 测试片', 'T-18m ~ T-12m\nPDK 0.1–0.5 Shuttle'),
        ('Stage 5\n硅片校准与良率爬坡', 'T-12m ~ T-3m\n热点清除 / 统计角'),
        ('Stage 6\n量产 PDK 1.0 & HVM', 'T0+\n全厂 APC / 持续微调'),
    ]
    sw = 0.144
    gap = 0.017
    sx0 = 0.024
    for i, (t1, t2) in enumerate(stages):
        sx = sx0 + i * (sw + gap)
        fc = '#1E3A8A' if i in [0, 5] else '#2563EB'
        draw_box(ax, sx, 0.818, sw, 0.084, f'{t1}\n{t2}', fc=fc, ec=fc,
                 text_color='white', fontsize=7.6, fontweight='bold', radius=0.010, zorder=3)
        if i < len(stages) - 1:
            draw_arrow(ax, sx + sw + 0.002, 0.86, sx + sw + gap - 0.002, 0.86, color='#1D4ED8', lw=1.6, mutation_scale=10)

    # --- Middle Band: Software / TCAD / EDA / Computational Lithography Stack ---
    sw_bg = FancyBboxPatch((0.01, 0.455), 0.98, 0.315, boxstyle="round,pad=0.004,rounding_size=0.012",
                           facecolor='#F0FDFA', edgecolor='#0F766E', lw=1.2, zorder=1)
    ax.add_patch(sw_bg)
    ax.text(0.022, 0.748, '第二层：软件、TCAD、EDA 与计算光刻协同栈（虚拟制造 → 设计使能 → 物理签核 → 掩模反演）',
            fontsize=9.0, fontweight='bold', color=C_TEAL, ha='left', va='center')

    sw_blocks = [
        ('1. 物理与工艺仿真\n(TCAD / Virtual Fab)',
         '• Sentaurus TCAD / QuantumATK\n• SEMulator3D 虚拟三维工艺\n• 应力/沟道/接触电阻/自热建模',
         0.022, 0.172),
        ('2. 紧凑模型与寄生提取\n(Model & PEX)',
         '• BSIM-CMG / 统计变异性模型\n• ITF / ICT / MIPT 互连技术文件\n• MOL/BEOL 3D 寄生 RC 提取',
         0.218, 0.172),
        ('3. 标准单元与库特征化\n(Cell & vPDK)',
         '• SMT/AI 自动单元版图生成\n• 多单元高度 (FinFlex/NanoFlex)\n• SPICE / Liberty 时序功耗表征',
         0.414, 0.172),
        ('4. 块级 P&R 与多物理签核\n(EDA Signoff)',
         '• 拥塞/绕线率/引脚可达性评估\n• 前后道 IR-Drop & 电迁移 (EM)\n• 3D 热耦合与拼接区 Floorplan',
         0.610, 0.172),
        ('5. 计算光刻与可制造性\n(SMO / OPC / ILT)',
         '• Tachyon / Proteus / Calibre\n• 曲线 ILT + M3D + 随机缺陷模型\n• Full-Chip EPE / 热点数据库',
         0.806, 0.172),
    ]
    for title, body, bx, bw in sw_blocks:
        draw_box(ax, bx, 0.642, bw, 0.080, title, fc='#0F766E', ec='#0F766E',
                 text_color='white', fontsize=7.8, fontweight='bold', radius=0.008, zorder=3)
        draw_box(ax, bx, 0.478, bw, 0.158, body, fc='white', ec='#0F766E', lw=0.9,
                 text_color='#1E293B', fontsize=7.3, radius=0.008, zorder=3)

    # Data contract arrows between SW blocks
    contracts = ['SPICE\nModel', 'ITF/ICT\nNetlist', 'LEF/GDS\nLiberty', 'GDS/DRC\nHotspot']
    for i in range(4):
        x_end = sw_blocks[i][2] + sw_blocks[i][3]
        x_nxt = sw_blocks[i+1][2]
        draw_arrow(ax, x_end + 0.002, 0.545, x_nxt - 0.002, 0.545, color=C_TEAL, lw=1.3, style='<|-|>', mutation_scale=8)
        ax.text((x_end + x_nxt) / 2, 0.592, contracts[i], ha='center', va='center',
                fontsize=6.2, fontweight='bold', color='#115E59',
                bbox=dict(boxstyle='round,pad=0.08', fc='#CCFBF1', ec='none'), zorder=6)

    # --- Bottom Band: Fab Hardware & Cross-Process Module Collaboration ---
    hw_bg = FancyBboxPatch((0.01, 0.092), 0.98, 0.295, boxstyle="round,pad=0.004,rounding_size=0.012",
                           facecolor='#FFFBEB', edgecolor='#D97706', lw=1.2, zorder=1)
    ax.add_patch(hw_bg)
    ax.text(0.022, 0.367, '第三层：晶圆厂硬件设备与跨工艺模块深度协同（FEOL ↔ MOL ↔ BEOL/BSPDN ↔ Litho/Etch ↔ Metrology）',
            fontsize=9.0, fontweight='bold', color='#B45309', ha='left', va='center')

    hw_blocks = [
        ('FEOL 晶体管与外延\n(Device / Epi / Gate)',
         '• Si/SiGe 超晶格与纳米片释放\n• SDB 深槽刻蚀与高 k 金属栅\n• 沟道应变与多阈值电压 (Vt)',
         0.022, 0.172),
        ('MOL / MEOL 局域互连\n(Middle-of-Line)',
         '• 自对准接触 (SAC) 与 COAG\n• 金属硅化物接触电阻 (R_c)\n• 栅极/源漏极端面防桥连',
         0.218, 0.172),
        ('BEOL & BSPDN 前后道\n(Interconnect / Bonding)',
         '• 超细 M0/M1 (Ru/Mo 替代 Cu)\n• 晶圆减薄 + nTSV / 直接背面接触\n• 亚微米 W2W 混合键合与散热',
         0.414, 0.172),
        ('光刻、掩模与图形化\n(Litho / Etch / CMP)',
         '• 0.33/0.55 NA EUV + 193i 混用\n• 多束曲线掩模 + Low-n 吸收层\n• ALE 原子层刻蚀 / MOR 干法显影',
         0.610, 0.172),
        ('量测、检测与良率分析\n(Metrology / FA)',
         '• 多束电镜 E-Beam / CD-SEM 轮廓\n• 光学/衍射套刻 (Overlay) & EPE\n• 物理失效分析 (PFA) 与电性定位',
         0.806, 0.172),
    ]
    for title, body, bx, bw in hw_blocks:
        draw_box(ax, bx, 0.265, bw, 0.078, title, fc='#D97706', ec='#D97706',
                 text_color='white', fontsize=7.8, fontweight='bold', radius=0.008, zorder=3)
        draw_box(ax, bx, 0.108, bw, 0.151, body, fc='white', ec='#D97706', lw=0.9,
                 text_color='#1E293B', fontsize=7.3, radius=0.008, zorder=3)

    for i in range(4):
        x_end = hw_blocks[i][2] + hw_blocks[i][3]
        x_nxt = hw_blocks[i+1][2]
        draw_arrow(ax, x_end + 0.002, 0.19, x_nxt - 0.002, 0.19, color='#B45309', lw=1.3, style='<|-|>', mutation_scale=8)

    # Vertical Bidirectional Couplings cleanly in the gap between Band 2 (y=0.455) and Band 3 (y=0.387)
    couplings = [
        (0.108, '器件/工艺标定'),
        (0.304, '接触/电容实测'),
        (0.500, 'RC/IR/热反标'),
        (0.696, 'Mask Tape-out / SMO'),
        (0.892, 'SEM/EPE/良率回灌'),
    ]
    for cx, clab in couplings:
        draw_arrow(ax, cx, 0.456, cx, 0.388, color=C_NAVY, lw=1.6, style='<|-|>', mutation_scale=9)
        ax.text(cx, 0.422, clab, ha='center', va='center', fontsize=7.1, fontweight='bold', color=C_NAVY,
                bbox=dict(boxstyle='round,pad=0.16', fc='white', ec=C_NAVY, lw=0.8), zorder=7)

    # Bottom Global Feedback Loop Banner
    fb = FancyBboxPatch((0.022, 0.015), 0.956, 0.054, boxstyle="round,pad=0.004,rounding_size=0.010",
                        facecolor='#FEF2F2', edgecolor=C_CORAL, lw=1.2, zorder=2)
    ax.add_patch(fb)
    ax.text(0.50, 0.042,
            '全厂闭环反馈：晶圆实测 SEM 轮廓 / 随机缺陷率 / 环振 (RO) 硅片数据 / 良率图谱  →  反向修正 TCAD、紧凑模型、设计规则 (DRC/DR)、OPC/SMO 模型与标准单元架构',
            ha='center', va='center', fontsize=8.3, fontweight='bold', color='#991B1B', zorder=3)
    draw_arrow(ax, 0.892, 0.100, 0.892, 0.070, color=C_CORAL, lw=1.8, mutation_scale=10)
    draw_arrow(ax, 0.108, 0.070, 0.108, 0.100, color=C_CORAL, lw=1.8, mutation_scale=10)

    plt.tight_layout()
    out = os.path.join(OUT_DIR, 'fig3_fab_dtco_closed_loop.png')
    plt.savefig(out, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print("Saved:", out)


# =============================================================================
# Figure 4: DUV vs. 0.33 NA EUV vs. 0.55 NA High-NA EUV DTCO Physics & Layout
# =============================================================================
def make_fig4():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.2, 6.4), gridspec_kw={'width_ratios': [1.0, 1.15]})
    fig.patch.set_facecolor('white')

    # --- Panel (a): Mask Optics & M3D Shadowing Physics (DUV vs 0.33 NA vs 0.55 NA) ---
    ax1.set_xlim(0, 1)
    ax1.set_ylim(0, 1)
    ax1.axis('off')
    ax1.set_title('(a) 掩模成像物理剧变：DUV 透射 vs. EUV 斜入射 M3D 阴影与变形光学',
                  fontsize=10.6, fontweight='bold', color=C_NAVY, pad=10)

    # Top sub-box: DUV Transmissive Mask
    ax1.add_patch(FancyBboxPatch((0.02, 0.67), 0.96, 0.29, boxstyle="round,pad=0.005,rounding_size=0.012",
                                 fc='#EFF6FF', ec='#3B82F6', lw=1.1, zorder=1))
    ax1.text(0.04, 0.93, 'DUV 193i：透射式石英掩模（垂直正入射，4× 等比例缩小，无几何阴影）',
             fontsize=8.3, fontweight='bold', color='#1D4ED8', va='center')
    # Quartz substrate + Cr absorber
    ax1.add_patch(patches.Rectangle((0.08, 0.79), 0.46, 0.055, fc='#DBEAFE', ec='#2563EB', lw=0.9, zorder=2))
    ax1.text(0.31, 0.818, '熔融石英基板 (Quartz)', fontsize=7.0, ha='center', va='center', color='#1E40AF',
             bbox=dict(boxstyle='round,pad=0.12', fc='#DBEAFE', ec='none', alpha=0.92), zorder=5)
    for cx in [0.11, 0.275, 0.44]:
        ax1.add_patch(patches.Rectangle((cx, 0.765), 0.07, 0.025, fc='#334155', ec='none', zorder=3))
    # Vertical rays
    for rx in [0.225, 0.395]:
        draw_arrow(ax1, rx, 0.895, rx, 0.70, color='#2563EB', lw=1.4, mutation_scale=10, zorder=4)
    ax1.text(0.58, 0.80, '• 掩模近似薄片（2D Kirchhoff）\n• 核心瓶颈：193 nm 波长导致 $k_1$ 触底\n• 被迫引入 SADP/SAQP 与多色切分',
             fontsize=7.6, color='#1E293B', va='center', linespacing=1.45)

    # Middle sub-box: 0.33 NA EUV Reflective Mask (6 deg CRAO, 4x/4x)
    ax1.add_patch(FancyBboxPatch((0.02, 0.35), 0.96, 0.29, boxstyle="round,pad=0.005,rounding_size=0.012",
                                 fc='#F0FDFA', ec='#0F766E', lw=1.1, zorder=1))
    ax1.text(0.04, 0.61, '0.33 NA EUV：反射式 Mo/Si 掩模（6° 斜入射 CRAO，4×/4×，显著 M3D 阴影）',
             fontsize=8.3, fontweight='bold', color=C_TEAL, va='center')
    # Mo/Si multilayer + tall Ta absorber
    ax1.add_patch(patches.Rectangle((0.08, 0.395), 0.46, 0.048, fc='#99F6E4', ec='#0F766E', lw=0.9, hatch='---', zorder=2))
    ax1.text(0.31, 0.419, '40 对 Mo/Si 布拉格反射多层膜', fontsize=6.7, ha='center', va='center', color='#134E4A', fontweight='bold',
             bbox=dict(boxstyle='round,pad=0.10', fc='#CCFBF1', ec='none', alpha=0.92), zorder=5)
    for cx in [0.14, 0.38]:
        ax1.add_patch(patches.Rectangle((cx, 0.443), 0.08, 0.055, fc='#475569', ec='#0F172A', lw=0.8, zorder=3))
        ax1.text(cx + 0.04, 0.470, 'Ta 60nm', fontsize=6.2, ha='center', va='center', color='white', fontweight='bold', zorder=4)
    # Shadow triangle next to absorber
    ax1.add_patch(patches.Polygon([[0.22, 0.443], [0.265, 0.443], [0.22, 0.498]], fc='#FCA5A5', alpha=0.72, ec='none', zorder=2))
    # Oblique incident & reflected rays
    draw_arrow(ax1, 0.24, 0.575, 0.30, 0.446, color='#0F766E', lw=1.5, mutation_scale=10)
    draw_arrow(ax1, 0.30, 0.446, 0.36, 0.575, color='#D97706', lw=1.5, mutation_scale=10)
    ax1.text(0.20, 0.535, '6° 斜入射阴影', fontsize=6.5, color=C_CORAL, fontweight='bold', ha='center')
    ax1.text(0.58, 0.485, '• 吸收体高厚比产生 H–V 线宽偏置\n• 远心误差导致最佳焦面漂移 (BF Shift)\n• 必须导入全三维严密电磁场 M3D 模型',
             fontsize=7.6, color='#1E293B', va='center', linespacing=1.45)

    # Bottom sub-box: 0.55 NA High-NA EUV (Anamorphic 4x / 8x + Low-n Absorber)
    ax1.add_patch(FancyBboxPatch((0.02, 0.03), 0.96, 0.29, boxstyle="round,pad=0.005,rounding_size=0.012",
                                 fc='#F5F3FF', ec='#7C3AED', lw=1.1, zorder=1))
    ax1.text(0.04, 0.29, '0.55 NA High-NA EUV：变形光学 (4×/8×) + 更薄 Low-n 相移吸收层',
             fontsize=8.3, fontweight='bold', color='#6D28D9', va='center')
    ax1.add_patch(patches.Rectangle((0.08, 0.075), 0.46, 0.048, fc='#DDD6FE', ec='#7C3AED', lw=0.9, hatch='---', zorder=2))
    ax1.text(0.31, 0.099, 'Mo/Si 反射膜（角度带宽优化）', fontsize=6.7, ha='center', va='center', color='#4C1D95', fontweight='bold',
             bbox=dict(boxstyle='round,pad=0.10', fc='#EDE9FE', ec='none', alpha=0.92), zorder=5)
    # Thinner low-n absorber
    for cx in [0.14, 0.38]:
        ax1.add_patch(patches.Rectangle((cx, 0.123), 0.08, 0.036, fc='#7C3AED', ec='#4C1D95', lw=0.8, zorder=3))
        ax1.text(cx + 0.04, 0.141, 'Low-n', fontsize=6.2, ha='center', va='center', color='white', fontweight='bold', zorder=4)
    draw_arrow(ax1, 0.245, 0.255, 0.30, 0.126, color='#6D28D9', lw=1.5, mutation_scale=10)
    draw_arrow(ax1, 0.30, 0.126, 0.355, 0.255, color='#D97706', lw=1.5, mutation_scale=10)
    ax1.text(0.58, 0.165, '• 扫描向 8× 缩小避免反射镜角重叠\n• 代价：曝光视场减半 (26×16.5 mm)\n• Low-n / High-k 薄吸收层抬高 NILS\n  并压制 M3D 阴影与焦面漂移',
             fontsize=7.5, color='#1E293B', va='center', linespacing=1.4)

    # --- Panel (b): Layout & EDA DTCO Paradigm Shift (DUV SAQP -> 0.33 EUV -> 0.55 High-NA) ---
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    ax2.axis('off')
    ax2.set_title('(b) 三代光刻下的版图设计规则与 EDA 协同模式重构',
                  fontsize=10.6, fontweight='bold', color=C_NAVY, pad=10)

    # 3 vertical columns inside Panel (b)
    # Col 1: DUV SAQP 1D + Coloring + Cuts
    ax2.add_patch(FancyBboxPatch((0.015, 0.04), 0.305, 0.91, boxstyle="round,pad=0.004,rounding_size=0.012",
                                 fc='#F8FAFC', ec='#3B82F6', lw=1.1, zorder=1))
    draw_box(ax2, 0.03, 0.855, 0.275, 0.075, '1. DUV 193i 多重曝光\n(SADP / SAQP 规则墙)',
             fc='#2563EB', ec='#2563EB', text_color='white', fontsize=8.0, fontweight='bold', radius=0.008)
    # 1D grid lines with alternating colors + cut boxes
    colors_mp = ['#2563EB', '#EA580C', '#0D9488', '#7C3AED', '#2563EB', '#EA580C']
    for k, col in enumerate(colors_mp):
        ly = 0.50 + k * 0.052
        ax2.add_patch(patches.Rectangle((0.045, ly), 0.245, 0.022, fc=col, ec='none', zorder=3))
    # Cut masks (red hatched boxes)
    for cx, cy in [(0.13, 0.545), (0.21, 0.649), (0.10, 0.701)]:
        ax2.add_patch(patches.Rectangle((cx, cy), 0.035, 0.036, fc='#FEE2E2', ec=C_CORAL, lw=1.1, hatch='xxx', zorder=4))
    ax2.text(0.168, 0.455, '刚性 1D 网格 + 着色 + Cut 掩模', ha='center', fontsize=7.4, fontweight='bold', color='#1E40AF')
    ax2.text(0.035, 0.25,
             'DTCO 核心痛点：\n'
             '• 强制单向 1D 布线，禁 2D 拐弯\n'
             '• EDA 必须求解着色冲突\n'
             '  (Odd-Cycle Coloring)\n'
             '• 多张 Cut/Block 掩模叠加导致\n'
             '  EPE 爆炸与掩模成本飙升\n'
             '• Pitch Walking 线距交替漂移',
             fontsize=7.3, color='#334155', va='center', linespacing=1.42)

    # Col 2: 0.33 NA EUV 2D + Stochastic Guardbands
    ax2.add_patch(FancyBboxPatch((0.348, 0.04), 0.305, 0.91, boxstyle="round,pad=0.004,rounding_size=0.012",
                                 fc='#F8FAFC', ec='#0F766E', lw=1.1, zorder=1))
    draw_box(ax2, 0.363, 0.855, 0.275, 0.075, '2. 0.33 NA EUV 单曝\n(2D 自由度 vs 随机缺陷)',
             fc='#0F766E', ec='#0F766E', text_color='white', fontsize=8.0, fontweight='bold', radius=0.008)
    # 2D bidirectional routing shapes
    ax2.add_patch(patches.Rectangle((0.38, 0.74), 0.11, 0.024, fc='#0F766E', zorder=3))
    ax2.add_patch(patches.Rectangle((0.466, 0.63), 0.024, 0.134, fc='#0F766E', zorder=3))
    ax2.add_patch(patches.Rectangle((0.52, 0.74), 0.10, 0.024, fc='#0F766E', zorder=3))
    ax2.add_patch(patches.Rectangle((0.38, 0.56), 0.24, 0.024, fc='#0F766E', zorder=3))
    ax2.add_patch(patches.Rectangle((0.52, 0.63), 0.10, 0.024, fc='#0F766E', zorder=3))
    # Tip-to-tip & stochastic hotspot markers
    ax2.add_patch(patches.Circle((0.505, 0.752), 0.020, fc='none', ec=C_CORAL, lw=1.3, ls='--', zorder=5))
    ax2.text(0.505, 0.798, 'T2T 桥连风险', fontsize=6.6, ha='center', color=C_CORAL, fontweight='bold')
    # Via redundancy
    ax2.add_patch(patches.Rectangle((0.40, 0.563), 0.02, 0.018, fc='#FDE047', ec='#854D0E', lw=0.8, zorder=4))
    ax2.add_patch(patches.Rectangle((0.43, 0.563), 0.02, 0.018, fc='#FDE047', ec='#854D0E', lw=0.8, zorder=4))
    ax2.text(0.425, 0.532, '冗余双孔防漏孔', fontsize=6.6, ha='center', color='#854D0E', fontweight='bold')
    ax2.text(0.50, 0.455, '2D 双向布线 + 随机缺陷护栏', ha='center', fontsize=7.4, fontweight='bold', color=C_TEAL)
    ax2.text(0.368, 0.25,
             'DTCO 核心转变：\n'
             '• 砍掉多张掩模，恢复 2D 拐弯\n'
             '  与更紧凑的标准单元布线\n'
             '• 失效模式从确定性套刻转向\n'
             '  概率性随机缺陷（桥连/断线）\n'
             '• 导入随机敏感度感知 DRC、\n'
             '  最小通孔面积与曲线 ILT 补偿',
             fontsize=7.3, color='#334155', va='center', linespacing=1.42)

    # Col 3: 0.55 NA High-NA EUV Block-and-Route Stitching
    ax2.add_patch(FancyBboxPatch((0.680, 0.04), 0.305, 0.91, boxstyle="round,pad=0.004,rounding_size=0.012",
                                 fc='#F8FAFC', ec='#7C3AED', lw=1.1, zorder=1))
    draw_box(ax2, 0.695, 0.855, 0.275, 0.075, '3. 0.55 NA High-NA EUV\n(Block & Route 拼接)',
             fc='#6D28D9', ec='#6D28D9', text_color='white', fontsize=8.0, fontweight='bold', radius=0.008)
    # Top Half-Field & Bottom Half-Field with Stitch Zone in middle
    ax2.add_patch(patches.Rectangle((0.71, 0.675), 0.245, 0.135, fc='#EDE9FE', ec='#7C3AED', lw=1.0, zorder=2))
    ax2.text(0.832, 0.77, 'Top Half-Field (26×16.5 mm)', fontsize=6.6, ha='center', color='#4C1D95', fontweight='bold')
    draw_box(ax2, 0.725, 0.69, 0.095, 0.055, 'Logic\nBlock A', fc='white', ec='#7C3AED', lw=0.8, fontsize=6.4, radius=0.005)
    draw_box(ax2, 0.845, 0.69, 0.095, 0.055, 'SRAM\nMacro', fc='white', ec='#7C3AED', lw=0.8, fontsize=6.4, radius=0.005)

    # Stitching Exclusion Zone
    ax2.add_patch(patches.Rectangle((0.71, 0.625), 0.245, 0.045, fc='#FEF3C7', ec='#D97706', lw=1.0, hatch='///', zorder=3))
    ax2.text(0.832, 0.648, 'Stitching 禁布区 (底层避让)', fontsize=6.3, ha='center', va='center', color='#92400E', fontweight='bold',
             bbox=dict(boxstyle='round,pad=0.10', fc='#FFFBEB', ec='#D97706', lw=0.6), zorder=8)

    ax2.add_patch(patches.Rectangle((0.71, 0.485), 0.245, 0.135, fc='#EDE9FE', ec='#7C3AED', lw=1.0, zorder=2))
    ax2.text(0.832, 0.505, 'Bottom Half-Field (26×16.5 mm)', fontsize=6.6, ha='center', color='#4C1D95', fontweight='bold')
    draw_box(ax2, 0.725, 0.535, 0.095, 0.055, 'Logic\nBlock B', fc='white', ec='#7C3AED', lw=0.8, fontsize=6.4, radius=0.005)
    draw_box(ax2, 0.845, 0.535, 0.095, 0.055, 'AI Core\nTile', fc='white', ec='#7C3AED', lw=0.8, fontsize=6.4, radius=0.005)

    # Upper-layer wide metal routes bridging stitch zone
    for rx in [0.745, 0.785, 0.88, 0.915]:
        ax2.plot([rx, rx], [0.59, 0.69], color='#0F766E', lw=1.8, zorder=6)
    ax2.text(0.832, 0.455, '顶层宽金属跨越拼接缝 (Block & Route)', ha='center', fontsize=7.0, fontweight='bold', color='#6D28D9')
    ax2.text(0.70, 0.25,
             'DTCO 新约束与红利：\n'
             '• 单曝重回 16 nm 节距，砍掉\n'
             '  0.33 NA 多曝，大幅简化 EPE\n'
             '• 变形光学带来方向不对称解析力\n'
             '• 超大 AI Die 需 EDA 拼接感知\n'
             '  规划 + 拼接区剂量/OPC 补偿\n'
             '• 超薄 MOR 胶要求抗蚀刻协同',
             fontsize=7.3, color='#334155', va='center', linespacing=1.42)

    plt.tight_layout(w_pad=1.6)
    out = os.path.join(OUT_DIR, 'fig4_duv_vs_euv_highna_dtco.png')
    plt.savefig(out, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print("Saved:", out)


if __name__ == '__main__':
    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4()
    print("All 4 custom DTCO figures generated successfully.")
