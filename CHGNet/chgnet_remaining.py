import os
import csv

from ase.io import read, write
from ase.optimize import BFGS
from chgnet.model import CHGNet
from chgnet.model.dynamics import CHGNetCalculator


# Create output directory
output_dir = "results/CHGNet"
os.makedirs(output_dir, exist_ok=True)


# Load CHGNet model once
model = CHGNet.load()


# Remaining adsorption configurations
sites = {
    "HCP": "structures/ads_hcp.vasp",
    "Bridge": "structures/ads_bridge.vasp",
    "Top": "structures/ads_ontop.vasp"
}

results = []

for site, filename in sites.items():

    print(f"\nStarting CHGNet optimisation: {site}")

    # Read initial structure
    atoms = read(filename)

    # Attach CHGNet calculator
    atoms.calc = CHGNetCalculator(model=model)

    # Geometry optimisation
    opt = BFGS(
        atoms,
        trajectory=f"{output_dir}/CHGNet_{site}.traj",
        logfile=f"{output_dir}/CHGNet_{site}.log"
    )

    opt.run(fmax=0.05)

    # Save relaxed structure
    write(f"{output_dir}/CHGNet_{site}_relaxed.vasp", atoms)

    # Extract final results
    energy = atoms.get_potential_energy()
    max_force = abs(atoms.get_forces()).max()

    results.append([site, energy, max_force])

    print(f"{site} optimisation completed")
    print("Final energy:", energy, "eV")
    print("Final maximum force:", max_force, "eV/Å")


# Save results in CSV
with open(f"{output_dir}/CHGNet_remaining_results.csv",
          "w", newline="") as f:

    writer = csv.writer(f)
    writer.writerow([
        "Site",
        "Total Energy (eV)",
        "Maximum Force (eV/Angstrom)"
    ])
    writer.writerows(results)


print("\nAll three optimisations finished.")
print(f"Results saved in {output_dir}/")
