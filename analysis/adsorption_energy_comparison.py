import os
import matplotlib.pyplot as plt
import numpy as np

# Create output directory
os.makedirs("results/figures", exist_ok=True)

# Adsorption sites
sites = ['FCC', 'HCP', 'Bridge', 'On-top']

# Adsorption energies (eV)
emt = [-3.281436, -3.282888, -3.186435, -2.742950]
mace = [-2.195266, -2.181549, -2.171798, -1.884185]
chgnet = [-2.142460, -2.147430, -2.204480, -2.124980]

x = np.arange(len(sites))
width = 0.25

# Create grouped bar graph
fig, ax = plt.subplots(figsize=(9, 6))

ax.bar(x - width, emt, width, label='EMT')
ax.bar(x, mace, width, label='MACE')
ax.bar(x + width, chgnet, width, label='CHGNet')

# Labels and formatting
ax.set_xlabel('Adsorption Site')
ax.set_ylabel('Adsorption Energy (eV)')
ax.set_title('Comparison of Adsorption Energies')
ax.set_xticks(x)
ax.set_xticklabels(sites)
ax.axhline(0, linewidth=0.8)
ax.legend()
ax.grid(axis='y', linestyle='--', alpha=0.4)

plt.tight_layout()

# Save graph
plt.savefig(
    'results/figures/adsorption_energy_comparison.png',
    dpi=300
)

plt.show()
