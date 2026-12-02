import numpy as np
from ase.io import read
from ase.geometry import find_mic

# EMT-relaxed structures
emt_files = {
    "Clean Au": "structures/relaxed_clean_Au.vasp",
    "FCC": "structures/relaxed_structure.vasp",
    "HCP": "structures/relaxed_hcp.vasp",
    "Bridge": "structures/relaxed_bridge.vasp",
    "Top": "structures/relaxed_ontop.vasp"
}

# MACE-relaxed structures
mace_files = {
    "Clean Au": "results/MACE/clean_Au_relaxed.vasp",
    "FCC": "results/MACE/FCC_relaxed.vasp",
    "HCP": "results/MACE/HCP_relaxed.vasp",
    "Bridge": "results/MACE/Bridge_relaxed.vasp",
    "Top": "results/MACE/Top_relaxed.vasp"
}

print("\nGEOMETRY COMPARISON: EMT vs MACE")
print("-" * 65)

for name in emt_files:

    emt = read(emt_files[name])
    mace = read(mace_files[name])

    if emt.get_chemical_symbols() != mace.get_chemical_symbols():
        print(f"{name}: Atom ordering mismatch. Skipping.")
        continue

    if len(emt) != len(mace):
        print(f"{name}: Atom count mismatch. Skipping.")
        continue

    # Calculate displacement with periodic boundary correction
    displacement = mace.positions - emt.positions

    mic_displacement, distances = find_mic(
        displacement,
        cell=emt.cell,
        pbc=emt.pbc
    )

    symbols = np.array(emt.get_chemical_symbols())

    # Separate Au and Pd atoms
    au_distances = distances[symbols == "Au"]
    pd_distances = distances[symbols == "Pd"]

    print(f"\n{name}")

    print(
        f"Au RMS displacement: "
        f"{np.sqrt(np.mean(au_distances**2)):.6f} Angstrom"
    )

    print(
        f"Maximum Au displacement: "
        f"{np.max(au_distances):.6f} Angstrom"
    )

    if len(pd_distances) > 0:
        print(
            f"Pd displacement: "
            f"{pd_distances[0]:.6f} Angstrom"
        )

print("\nGeometry comparison completed.")
