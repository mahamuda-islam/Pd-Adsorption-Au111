import numpy as np
from ase.io import read


structures = {
    "FCC": "results/MACE/FCC_relaxed.vasp",
    "HCP": "results/MACE/HCP_relaxed.vasp",
    "Bridge": "results/MACE/Bridge_relaxed.vasp",
    "Top": "results/MACE/Top_relaxed.vasp"
}

print("\nMACE ADSORPTION HEIGHTS")
print("-" * 50)

for site, filename in structures.items():

    atoms = read(filename)

    symbols = np.array(atoms.get_chemical_symbols())
    positions = atoms.get_positions()

    au_positions = positions[symbols == "Au"]
    pd_positions = positions[symbols == "Pd"]

    top_au_z = np.max(au_positions[:, 2])
    pd_height = pd_positions[0, 2] - top_au_z

    print(f"{site}: {pd_height:.6f} Angstrom")

print("\nHeight comparison completed.")
