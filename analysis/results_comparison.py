kimport os
import csv
import matplotlib.pyplot as plt
import numpy as np

# Create output directories
os.makedirs("results", exist_ok=True)
os.makedirs("results/figures", exist_ok=True)

# Results from EMT and MACE calculations

sites = ["FCC", "HCP", "Bridge", "On-top"]

emt_energy = [-3.281436, -3.282888, -3.186435, -2.742950]
mace_energy = [-2.195266, -2.181549, -2.171798, -1.884185]

emt_height = [2.004284, 2.005002, 1.965497, 2.339429]
mace_height = [1.948500, 1.959373, 1.858343, 1.844982]

# Save all results in a CSV file

with open("results/results_comparison.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Adsorption Site",
        "EMT Energy (eV)",
        "MACE Energy (eV)",
        "EMT Height (Angstrom)",
        "MACE Height (Angstrom)"
    ])

    for i in range(len(sites)):
        writer.writerow([
            sites[i],
            emt_energy[i],
            mace_energy[i],
            emt_height[i],
            mace_height[i]
        ])

# Plot 1: Adsorption energy comparison

x = np.arange(len(sites))
width = 0.35

plt.figure(figsize=(9, 5))

plt.bar(x - width/2, emt_energy, width, label="EMT")
plt.bar(x + width/2, mace_energy, width, label="MACE")

plt.xlabel("Adsorption Site")
plt.ylabel("Adsorption Energy (eV)")
plt.title("Comparison of Adsorption Energies")
plt.xticks(x, sites)
plt.axhline(0, color="black", linewidth=0.8)
plt.legend()
plt.tight_layout()

plt.savefig(
    "results/figures/adsorption_energy_comparison.png",
    dpi=300
)
plt.close()

# Plot 2: Adsorption height comparison

plt.figure(figsize=(9, 5))

plt.bar(x - width/2, emt_height, width, label="EMT")
plt.bar(x + width/2, mace_height, width, label="MACE")

plt.xlabel("Adsorption Site")
plt.ylabel("Adsorption Height (Angstrom)")
plt.title("Comparison of Adsorption Heights")
plt.xticks(x, sites)
plt.legend()
plt.tight_layout()

plt.savefig(
    "results/figures/adsorption_height_comparison.png",
    dpi=300
)
plt.close()

print("Comparison completed successfully.")
print("CSV and both plots have been saved.")
