from ase.io import read
import numpy as np

files = {
    "FCC": "results/CHGNet/CHGNet_FCC_relaxed.vasp",
    "HCP": "results/CHGNet/CHGNet_HCP_relaxed.vasp",
    "Bridge": "results/CHGNet/CHGNet_Bridge_relaxed.vasp",
    "Top": "results/CHGNet/CHGNet_Top_relaxed.vasp"
}

for site, filename in files.items():

    atoms = read(filename)

    pd_indices = [
        i for i, atom in enumerate(atoms)
        if atom.symbol == "Pd"
    ]

    au_indices = [
        i for i, atom in enumerate(atoms)
        if atom.symbol == "Au"
    ]

    pd_index = pd_indices[0]
    pd_position = atoms.positions[pd_index]

    au_positions = atoms.positions[au_indices]

    distances = atoms.get_distances(
        pd_index, au_indices, mic=True
    )

    nearest = np.argsort(distances)[:6]

    top_au_z = max(au_positions[:, 2])
    height = pd_position[2] - top_au_z

    print("\n", site)
    print("Pd position:", pd_position)
    print("Height above highest Au atom:", height, "Angstrom")
    print("Nearest Au distances:", distances[nearest])
    print("Nearest Au vertical differences:",
          pd_position[2] - au_positions[nearest, 2])
