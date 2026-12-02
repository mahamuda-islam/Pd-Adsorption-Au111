import numpy as np
from ase.io import read


structures = {
    "FCC": "structures/relaxed_structure.vasp",
    "HCP": "structures/relaxed_hcp.vasp",
    "Bridge": "structures/relaxed_bridge.vasp",
    "Top": "structures/relaxed_ontop.vasp"
}

print("\nEMT ADSORPTION HEIGHTS")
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
