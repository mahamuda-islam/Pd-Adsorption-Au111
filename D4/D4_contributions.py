import os
import csv

output_dir = "results/D4"
os.makedirs(output_dir, exist_ok=True)

d4_energies = {
    "Clean_Au": -33.66123942785557,
    "Isolated_Pd": 0.0,
    "FCC": -34.08095669642652,
    "HCP": -34.051551805814384,
    "Bridge": -34.018755626226486,
    "Top": -33.77384837266394
}

reference = (
    d4_energies["Clean_Au"]
    + d4_energies["Isolated_Pd"]
)

output_file = f"{output_dir}/D4_contributions.csv"

with open(output_file, "w", newline="") as f:
    writer = csv.writer(f)

    writer.writerow([
        "Site",
        "D4 contribution (eV)"
    ])

    for site in ["FCC", "HCP", "Bridge", "Top"]:
        contribution = d4_energies[site] - reference
        writer.writerow([site, contribution])
        print(site, ":", round(contribution, 6), "eV")

print(f"\nSaved as {output_file}")
