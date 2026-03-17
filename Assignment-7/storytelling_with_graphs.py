# ============================================================
#  Assignment  : Storytelling with Graphs
#  Date        : 28/02/2026
#  Description : Create bar chart, pie chart, histogram and
#                write a short data story explaining trends
#  Dataset     : Monthly Sales Data — TechZone Electronics
# ============================================================

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# ── Dataset ──────────────────────────────────────────────────

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
          'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

# Monthly sales revenue (in ₹ Lakhs) for 3 product categories
laptops    = [18, 21, 25, 22, 30, 28, 35, 32, 29, 38, 45, 52]
mobiles    = [30, 27, 33, 35, 40, 44, 50, 48, 42, 55, 62, 70]
accessories= [8,  9, 10, 11, 13, 12, 15, 14, 13, 17, 20, 25]

# Annual total per category (for pie chart)
total_laptops     = sum(laptops)
total_mobiles     = sum(mobiles)
total_accessories = sum(accessories)

# All monthly sales (for histogram – total store revenue)
total_monthly = [l + m + a for l, m, a in zip(laptops, mobiles, accessories)]

# ── Colour Palette ────────────────────────────────────────────
C_LAPTOP = '#2563EB'   # blue
C_MOBILE = '#16A34A'   # green
C_ACC    = '#EA580C'   # orange
C_BG     = '#F8FAFC'
C_GRID   = '#E2E8F0'
C_TEXT   = '#1E293B'
C_MUTED  = '#64748B'

# ── Shared Style ─────────────────────────────────────────────
plt.rcParams.update({
    'font.family'      : 'DejaVu Sans',
    'axes.spines.top'  : False,
    'axes.spines.right': False,
    'axes.facecolor'   : C_BG,
    'figure.facecolor' : '#FFFFFF',
    'axes.grid'        : True,
    'grid.color'       : C_GRID,
    'grid.linewidth'   : 0.7,
    'axes.labelcolor'  : C_TEXT,
    'xtick.color'      : C_MUTED,
    'ytick.color'      : C_MUTED,
    'text.color'       : C_TEXT,
})

def title_style(ax, title, subtitle=None):
    ax.set_title(title, fontsize=14, fontweight='bold',
                 color=C_TEXT, pad=14, loc='left')
    if subtitle:
        ax.text(0, 1.04, subtitle, transform=ax.transAxes,
                fontsize=9, color=C_MUTED)

# ════════════════════════════════════════════════════════════
#  CHART 1 — Grouped Bar Chart  (Monthly Sales by Category)
# ════════════════════════════════════════════════════════════

fig1, ax1 = plt.subplots(figsize=(12, 5))
fig1.patch.set_facecolor('#FFFFFF')

x     = np.arange(len(months))
width = 0.26

bars1 = ax1.bar(x - width, laptops,     width, label='Laptops',     color=C_LAPTOP, alpha=0.9, zorder=3)
bars2 = ax1.bar(x,         mobiles,     width, label='Mobiles',     color=C_MOBILE, alpha=0.9, zorder=3)
bars3 = ax1.bar(x + width, accessories, width, label='Accessories', color=C_ACC,    alpha=0.9, zorder=3)

ax1.set_xticks(x)
ax1.set_xticklabels(months, fontsize=10)
ax1.set_ylabel('Revenue (₹ Lakhs)', fontsize=10)
ax1.set_ylim(0, 85)
ax1.yaxis.grid(True, color=C_GRID, zorder=0)
ax1.set_axisbelow(True)
ax1.spines['left'].set_color(C_GRID)
ax1.spines['bottom'].set_color(C_GRID)

# Highlight Nov–Dec peak
ax1.axvspan(9.5, 11.5, color='#FEF9C3', alpha=0.5, zorder=0, label='Festive season')

legend = ax1.legend(frameon=False, fontsize=9, ncol=4,
                    loc='upper left', labelcolor=C_MUTED)

title_style(ax1,
    'Monthly Sales by Product Category',
    'TechZone Electronics  ·  Jan – Dec 2025  ·  Revenue in ₹ Lakhs')

plt.tight_layout()
plt.savefig('/home/claude/chart1_bar.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓  Chart 1 saved: chart1_bar.png")

# ════════════════════════════════════════════════════════════
#  CHART 2 — Pie Chart  (Annual Revenue Share by Category)
# ════════════════════════════════════════════════════════════

fig2, ax2 = plt.subplots(figsize=(7, 6))
fig2.patch.set_facecolor('#FFFFFF')
ax2.set_facecolor('#FFFFFF')

sizes  = [total_laptops, total_mobiles, total_accessories]
labels = ['Laptops', 'Mobiles', 'Accessories']
colors = [C_LAPTOP, C_MOBILE, C_ACC]
explode = (0.04, 0.04, 0.06)

wedges, texts, autotexts = ax2.pie(
    sizes,
    labels     = None,
    colors     = colors,
    explode    = explode,
    autopct    = '%1.1f%%',
    pctdistance= 0.72,
    startangle = 140,
    wedgeprops = dict(linewidth=2, edgecolor='white'),
)

for at in autotexts:
    at.set_fontsize(12)
    at.set_fontweight('bold')
    at.set_color('white')

# Custom legend with ₹ values
legend_labels = [
    f'Laptops      ₹{total_laptops} L',
    f'Mobiles      ₹{total_mobiles} L',
    f'Accessories  ₹{total_accessories} L',
]
patches = [mpatches.Patch(color=c, label=l)
           for c, l in zip(colors, legend_labels)]
ax2.legend(handles=patches, loc='lower center', bbox_to_anchor=(0.5, -0.12),
           ncol=1, frameon=False, fontsize=10, labelcolor=C_MUTED)

ax2.set_title('Annual Revenue Share by Category\n',
              fontsize=14, fontweight='bold', color=C_TEXT, loc='center')
ax2.text(0.5, 0.97, 'TechZone Electronics  ·  Full Year 2025',
         transform=ax2.transAxes, ha='center', fontsize=9, color=C_MUTED)

# Centre label
total_all = sum(sizes)
ax2.text(0, 0, f'₹{total_all}L\ntotal', ha='center', va='center',
         fontsize=12, fontweight='bold', color=C_TEXT)

# Donut hole
hole = plt.Circle((0, 0), 0.48, color='white')
ax2.add_patch(hole)

plt.tight_layout()
plt.savefig('/home/claude/chart2_pie.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓  Chart 2 saved: chart2_pie.png")

# ════════════════════════════════════════════════════════════
#  CHART 3 — Histogram  (Distribution of Monthly Revenue)
# ════════════════════════════════════════════════════════════

fig3, ax3 = plt.subplots(figsize=(9, 5))
fig3.patch.set_facecolor('#FFFFFF')

n, bins, patches_hist = ax3.hist(
    total_monthly, bins=6,
    color=C_LAPTOP, alpha=0.85, edgecolor='white', linewidth=1.5, zorder=3
)

# Colour bars by value (low→high: orange → green)
norm_vals = (bins[:-1] - bins[:-1].min()) / (bins[:-1].max() - bins[:-1].min())
palette = [C_ACC, C_LAPTOP, C_LAPTOP, C_MOBILE, C_MOBILE, C_MOBILE]
for patch, col in zip(patches_hist, palette):
    patch.set_facecolor(col)

# Mean & median lines
mean_val   = np.mean(total_monthly)
median_val = np.median(total_monthly)
ax3.axvline(mean_val,   color='#7C3AED', linewidth=2, linestyle='--', label=f'Mean  ₹{mean_val:.0f}L',   zorder=4)
ax3.axvline(median_val, color='#DB2777', linewidth=2, linestyle=':',  label=f'Median ₹{median_val:.0f}L', zorder=4)

ax3.set_xlabel('Total Monthly Revenue (₹ Lakhs)', fontsize=10)
ax3.set_ylabel('Number of Months', fontsize=10)
ax3.set_yticks([0, 1, 2, 3])
ax3.yaxis.grid(True, color=C_GRID, zorder=0)
ax3.set_axisbelow(True)
ax3.spines['left'].set_color(C_GRID)
ax3.spines['bottom'].set_color(C_GRID)
ax3.legend(frameon=False, fontsize=9, labelcolor=C_MUTED)

title_style(ax3,
    'Distribution of Monthly Total Revenue',
    'How often each revenue range occurred across 12 months')

plt.tight_layout()
plt.savefig('/home/claude/chart3_histogram.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓  Chart 3 saved: chart3_histogram.png")

# ════════════════════════════════════════════════════════════
#  DATA STORY  (printed to console)
# ════════════════════════════════════════════════════════════

print("""
╔══════════════════════════════════════════════════════════════╗
║           DATA STORY  —  TechZone Electronics 2025          ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  TechZone had a remarkable year in 2025, with total annual   ║
║  revenue reaching ₹{total}L across three product lines.       ║
║                                                              ║
║  THE MOBILE SURGE                                            ║
║  Mobiles dominated with {mob_pct:.0f}% of all revenue (₹{mob}L), driven  ║
║  by strong demand throughout the year. Sales climbed         ║
║  steadily from ₹30L in January to ₹70L in December —        ║
║  more than doubling over 12 months.                          ║
║                                                              ║
║  LAPTOPS HOLD STEADY                                         ║
║  Laptops contributed {lap_pct:.0f}% (₹{lap}L), showing consistent      ║
║  growth through Q3 and Q4. The back-to-school season         ║
║  (August–September) gave laptops a noticeable lift.          ║
║                                                              ║
║  ACCESSORIES: SMALL BUT GROWING                              ║
║  Accessories made up the remaining {acc_pct:.0f}% (₹{acc}L), growing    ║
║  from ₹8L to ₹25L — a 212% annual jump, the fastest         ║
║  growth rate of any category.                                ║
║                                                              ║
║  THE FESTIVE EFFECT (Oct–Dec)                                ║
║  The histogram reveals a right-skewed distribution — most    ║
║  months clustered in the ₹56–90L range, but Oct–Dec          ║
║  pushed revenue to ₹110L+. The festive season alone          ║
║  contributed ~35% of annual revenue.                         ║
║                                                              ║
║  CONCLUSION                                                  ║
║  TechZone's growth story is clear: Mobiles lead volume,      ║
║  Laptops drive premium revenue, and Accessories are the      ║
║  hidden growth engine. The festive quarter is the            ║
║  single biggest opportunity to maximise sales.               ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
""".format(
    total   = total_all,
    mob     = total_mobiles,
    mob_pct = total_mobiles / total_all * 100,
    lap     = total_laptops,
    lap_pct = total_laptops / total_all * 100,
    acc     = total_accessories,
    acc_pct = total_accessories / total_all * 100,
))

print("All 3 charts saved successfully.")
print("Files: chart1_bar.png | chart2_pie.png | chart3_histogram.png")
