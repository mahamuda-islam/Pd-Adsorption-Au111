import os
import csv

from ase import Atoms
from ase.io import read
from dftd4.ase import DFTD4


# Create output directory
output_dir = "results/D4"
os.makedirs(output_dir, exist_ok=True)


# Input structures from CHGNet calculations
files = {
    "Clean_Au": "results/CHGNet/CHGNet_clean_Au_relaxed.vasp",
    "Isolated_Pd": None,
    "FCC": "results/CHGNet/CHGNet_FCC_relaxed.vasp",
    "HCP": "results/CHGNet/CHGNet_HCP_relaxed.vasp",
    "Bridge": "results/CHGNet/CHGNet_Bridge_relaxed.vasp",
    "Top": "results/CHGNet/CHGNet_Top_relaxed.vasp"
}

results = []

for name, filename in files.items():

    print(f"\nCalculating D4: {name}")

    if name == "Isolated_Pd":
        atoms = Atoms(
            "Pd",
            positions=[[10, 10, 10]],
            cell=[20, 20, 20],
            pbc=False
        )
    else:
        atoms = read(filename)

    atoms.calc = DFTD4(method="PBE")

    energy = atoms.get_potential_energy()
    forces = atoms.get_forces()
    max_force = abs(forces).max()

    results.append([name, energy, max_force])

    print("D4 energy:", energy, "eV")
    print("Maximum D4 force:", max_force, "eV/Angstrom")


# Save results in CSV
with open(f"{output_dir}/D4_results.csv", "w", newline="") as f:

    writer = csv.writer(f)
    writer.writerow([
        "Structure",
        "D4 dispersion energy (eV)",
        "Maximum D4 force (eV/Angstrom)"
    ])
    writer.writerows(results)


print("\nAll D4 calculations completed.")
print(f"Results saved in {output_dir}/")
