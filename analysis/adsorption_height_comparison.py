import os
import matplotlib.pyplot as plt
import numpy as np

# Create output directory
os.makedirs("results/figures", exist_ok=True)

# Adsorption sites
sites = ['FCC', 'HCP', 'Bridge', 'On-top']

# Adsorption heights in Angstrom
emt = [2.004284, 2.005002, 1.965497, 2.339429]
mace = [1.9485, 1.959373, 1.858343, 1.844982]
chgnet = [1.8340, 1.8241, 1.6331, 1.2925]

x = np.arange(len(sites))
width = 0.25

# Create grouped bar graph
fig, ax = plt.subplots(figsize=(9, 6))

ax.bar(x - width, emt, width, label='EMT')
ax.bar(x, mace, width, label='MACE')
ax.bar(x + width, chgnet, width, label='CHGNet')

# Labels and formatting
ax.set_xlabel('Adsorption Site')
ax.set_ylabel('Adsorption Height (Å)')
ax.set_title('Comparison of Pd Adsorption Heights')
ax.set_xticks(x)
ax.set_xticklabels(sites)
ax.legend()
ax.grid(axis='y', linestyle='--', alpha=0.4)

plt.tight_layout()

# Save graph
plt.savefig(
    'results/figures/adsorption_height_comparison.png',
    dpi=300
)

plt.show()
