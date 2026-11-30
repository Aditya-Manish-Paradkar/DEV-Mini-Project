import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df = pd.read_csv('water_consumption_india_synthetic_20000.csv')

cols = [
    'Water_Consumption_Liters',
    'Temperature_C',
    'Rainfall_mm',
    'Days_in_Billing_Period',
    'Current_Charges_INR',
    'Cost_per_1000L_INR',
]
pretty_labels = [
    'Water Consumption (L)',
    'Temperature (°C)',
    'Rainfall (mm)',
    'Billing Days',
    'Current Charges (INR)',
    'Cost / 1000L (INR)',
]

corr = df[cols].corr()
dark_navy = '#1E1B4B'

# Diverging palette centered at 0, anchored on the #5551FF / #1E1B4B office theme
div_cmap = mcolors.LinearSegmentedColormap.from_list(
    'indigo_div', ['#DC2626', '#FEE2E2', '#FFFFFF', '#8582FF', '#5551FF', '#1E1B4B']
)

fig, ax = plt.subplots(figsize=(9, 7.2), dpi=300)
fig.patch.set_facecolor('white')
ax.set_facecolor('white')

im = ax.imshow(corr.values, cmap=div_cmap, vmin=-1, vmax=1, aspect='equal')

for i in range(len(cols)):
    for j in range(len(cols)):
        val = corr.values[i, j]
        text_color = '#FFFFFF' if val >= 0.45 or val <= -0.55 else dark_navy
        ax.text(
            j,
            i,
            f'{val:.2f}',
            ha='center',
            va='center',
            fontsize=10,
            fontweight='bold',
            color=text_color,
        )

ax.set_xticks(np.arange(len(cols)))
ax.set_yticks(np.arange(len(cols)))
ax.set_xticklabels(
    pretty_labels, rotation=35, ha='right', fontsize=10, fontweight='bold', color=dark_navy
)
ax.set_yticklabels(
    pretty_labels, fontsize=10, fontweight='bold', color=dark_navy
)
ax.set_xticks(np.arange(-0.5, len(cols), 1), minor=True)
ax.set_yticks(np.arange(-0.5, len(cols), 1), minor=True)
ax.grid(which='minor', color='white', linestyle='-', linewidth=2.5)
ax.tick_params(which='minor', bottom=False, left=False)

for spine in ax.spines.values():
    spine.set_visible(False)

cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
cbar.outline.set_visible(False)
cbar.ax.tick_params(labelsize=9.5, colors=dark_navy)
cbar.set_label(
    'Pearson Correlation (r)',
    fontsize=10.5,
    fontweight='bold',
    color=dark_navy,
    labelpad=10,
)

ax.set_title(
    'Multivariate Correlation: Consumption, Climate & Billing',
    fontsize=14,
    fontweight='bold',
    color=dark_navy,
    pad=18,
)

plt.tight_layout()
plt.savefig('correlation_heatmap_indigo.png', transparent=True, dpi=300)
print('Saved correlation_heatmap_indigo.png')
