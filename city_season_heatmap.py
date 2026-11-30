import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df = pd.read_csv('water_consumption_india_synthetic_20000.csv')
df['Daily_Consumption_Liters'] = (
    df['Water_Consumption_Liters'] / df['Days_in_Billing_Period']
)

season_order = ['Summer', 'Monsoon', 'Post-Monsoon', 'Winter']
pivot = df.pivot_table(
    index='City',
    columns='Season',
    values='Daily_Consumption_Liters',
    aggfunc='mean',
)[season_order]

# Sort cities by overall average daily consumption (highest at top)
pivot = pivot.loc[pivot.mean(axis=1).sort_values(ascending=False).index]

dark_navy = '#1E1B4B'
indigo_cmap = mcolors.LinearSegmentedColormap.from_list(
    'indigo_heat', ['#E4E3FF', '#8582FF', '#5551FF', '#322EC7', '#1E1B4B']
)

fig, ax = plt.subplots(figsize=(9.5, 5.8), dpi=300)
fig.patch.set_facecolor('white')
ax.set_facecolor('white')

vmin, vmax = pivot.values.min(), pivot.values.max()
im = ax.imshow(pivot.values, cmap=indigo_cmap, vmin=vmin, vmax=vmax, aspect='auto')

midpoint = vmin + (vmax - vmin) * 0.45
for i in range(pivot.shape[0]):
    for j in range(pivot.shape[1]):
        val = pivot.values[i, j]
        text_color = '#FFFFFF' if val >= midpoint else dark_navy
        ax.text(
            j,
            i,
            f'{val:,.0f} L/d',
            ha='center',
            va='center',
            fontsize=10.5,
            fontweight='bold',
            color=text_color,
        )

ax.set_xticks(np.arange(len(pivot.columns)))
ax.set_yticks(np.arange(len(pivot.index)))
ax.set_xticklabels(
    pivot.columns, fontsize=11, fontweight='bold', color=dark_navy
)
ax.set_yticklabels(
    pivot.index, fontsize=11, fontweight='bold', color=dark_navy
)
ax.set_xticks(np.arange(-0.5, len(pivot.columns), 1), minor=True)
ax.set_yticks(np.arange(-0.5, len(pivot.index), 1), minor=True)
ax.grid(which='minor', color='white', linestyle='-', linewidth=3)
ax.tick_params(which='minor', bottom=False, left=False)

for spine in ax.spines.values():
    spine.set_visible(False)

cbar = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.03)
cbar.outline.set_visible(False)
cbar.ax.tick_params(labelsize=9.5, colors=dark_navy)
cbar.set_label(
    'Mean Daily Consumption (Liters/Day)',
    fontsize=10.5,
    fontweight='bold',
    color=dark_navy,
    labelpad=10,
)

ax.set_title(
    'Average Daily Water Consumption by City & Season',
    fontsize=14.5,
    fontweight='bold',
    color=dark_navy,
    pad=18,
)

plt.tight_layout()
plt.savefig('city_season_heatmap_indigo.png', transparent=True, dpi=300)
print('Saved city_season_heatmap_indigo.png')
