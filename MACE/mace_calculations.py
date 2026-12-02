kkimport os
import csv

from ase.io import read, write
from ase import Atoms
from mace.calculators import mace_mp
from ase.optimize import BFGS


# Initialise MACE calculator
calc = mace_mp(
    model="medium",
    device="cpu",
    default_dtype="float32"
)

# Create output directory
output_dir = "results/MACE"
os.makedirs(output_dir, exist_ok=True)


# Function to optimise a structure
def optimise_structure(filename, name, fmax=0.05):

    atoms = read(filename)
    atoms.calc = calc

    trajectory = f"{output_dir}/{name}.traj"
    logfile = f"{output_dir}/{name}.log"

    optimiser = BFGS(
        atoms,
        trajectory=trajectory,
        logfile=logfile
    )

    optimiser.run(fmax=fmax)

    energy = atoms.get_potential_energy()

    write(f"{output_dir}/{name}_relaxed.vasp", atoms)

    print(f"{name}: {energy:.8f} eV")

    return energy


# 1. Optimise clean Au slab using MACE
e_slab = optimise_structure(
    "structures/relaxed_clean_Au.vasp",
    "clean_Au"
)


# 2. Calculate isolated Pd atom energy using MACE
pd_atom = Atoms(
    "Pd",
    positions=[[10.0, 10.0, 10.0]],
    cell=[20.0, 20.0, 20.0],
    pbc=True
)

pd_atom.calc = calc

e_atom = pd_atom.get_potential_energy()

print(f"Isolated Pd atom: {e_atom:.8f} eV")


# 3. Optimise Pd adsorption configurations
structures = {
    "FCC": "structures/relaxed_structure.vasp",
    "HCP": "structures/relaxed_hcp.vasp",
    "Bridge": "structures/relaxed_bridge.vasp",
    "Top": "structures/relaxed_ontop.vasp"
}

results = []

for site, filename in structures.items():

    e_total = optimise_structure(filename, site)

    e_ads = e_total - e_slab - e_atom

    results.append([
        site,
        e_total,
        e_ads
    ])

    print(f"{site} adsorption energy: {e_ads:.8f} eV")


# 4. Save results in CSV file
with open(f"{output_dir}/mace_adsorption_results.csv",
          "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Adsorption Site",
        "Total Energy (eV)",
        "Adsorption Energy (eV)"
    ])

    writer.writerows(results)


print("\nAll MACE calculations completed.")
print(f"Results saved in {output_dir}/")
