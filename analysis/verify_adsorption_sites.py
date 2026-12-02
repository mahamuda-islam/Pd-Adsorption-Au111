import numpy as np
from ase.io import read
from ase.geometry import find_mic

# MACE-relaxed structures
structures = {
    "FCC": "results/MACE/FCC_relaxed.vasp",
    "HCP": "results/MACE/HCP_relaxed.vasp",
    "Bridge": "results/MACE/Bridge_relaxed.vasp",
    "On-top": "results/MACE/Top_relaxed.vasp"
}

print("\nADSORPTION SITE GEOMETRY VERIFICATION")
print("=" * 65)

for site, filename in structures.items():

    atoms = read(filename)

    symbols = np.array(atoms.get_chemical_symbols())
    positions = atoms.get_positions()

    au_positions = positions[symbols == "Au"]
    pd_position = positions[symbols == "Pd"][0]

    # Identify the topmost Au layer
    highest_au_z = np.max(au_positions[:, 2])

    top_layer = au_positions[
        au_positions[:, 2] > highest_au_z - 1.5
    ]

    # Calculate lateral distances using periodic boundaries
    distances = []

    for au_position in top_layer:

        displacement = pd_position - au_position

        mic_displacement, distance = find_mic(
            displacement,
            cell=atoms.cell,
            pbc=[True, True, False]
        )

        lateral_distance = np.linalg.norm(
            mic_displacement[:2]
        )

        distances.append(lateral_distance)

    distances = sorted(distances)

    print(f"\n{site}")
    print("-" * 40)
    print("Number of top-layer Au atoms:", len(top_layer))
    print("Nearest lateral distances (Angstrom):")

    for i, distance in enumerate(distances[:5], start=1):
        print(f"  {i}. {distance:.6f}")

print("\nGeometry verification completed.")
