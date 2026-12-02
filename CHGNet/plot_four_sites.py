import os
import numpy as np
import matplotlib.pyplot as plt
from itertools import product
from ase.io import read
from ase.data.colors import jmol_colors


# Output directory
output_dir = "results/figures"
os.makedirs(output_dir, exist_ok=True)


files = {
    "FCC": "results/CHGNet/CHGNet_FCC_relaxed.vasp",
    "HCP": "results/CHGNet/CHGNet_HCP_relaxed.vasp",
    "Bridge": "results/CHGNet/CHGNet_Bridge_relaxed.vasp",
    "On-top": "results/CHGNet/CHGNet_Top_relaxed.vasp"
}


fig = plt.figure(figsize=(13, 11))

for i, (site, filename) in enumerate(files.items(), 1):

    atoms = read(filename)
    positions = atoms.get_positions()
    symbols = atoms.get_chemical_symbols()

    # Actual simulation cell
    cell = atoms.cell.array

    # Eight corners of the parallelepiped
    corners = np.array([
        np.array(fraction) @ cell
        for fraction in product([0, 1], repeat=3)
    ])

    ax = fig.add_subplot(2, 2, i, projection="3d")

    # Draw Au and Pd atoms
    for symbol, pos in zip(symbols, positions):

        if symbol == "Au":
            ax.scatter(
                *pos, color=jmol_colors[79],
                s=130, edgecolors="black",
                linewidths=0.4, depthshade=True
            )

        elif symbol == "Pd":
            ax.scatter(
                *pos, color="red",
                s=260, edgecolors="black",
                linewidths=0.7, depthshade=True
            )

    # Draw the red simulation-cell wireframe
    for a in range(8):
        for b in range(a + 1, 8):
            if bin(a ^ b).count("1") == 1:
                ax.plot(
                    [corners[a, 0], corners[b, 0]],
                    [corners[a, 1], corners[b, 1]],
                    [corners[a, 2], corners[b, 2]],
                    color="red", linewidth=1.2
                )

    # Viewing angle
    ax.view_init(elev=25, azim=-55)

    # Fit the complete simulation cell
    minimum = corners.min(axis=0)
    maximum = corners.max(axis=0)

    ax.set_xlim(minimum[0], maximum[0])
    ax.set_ylim(minimum[1], maximum[1])
    ax.set_zlim(minimum[2], maximum[2])

    ax.set_box_aspect(np.ptp(corners, axis=0))
    ax.set_title(f"{site} adsorption site", pad=12)
    ax.set_axis_off()

plt.tight_layout()

plt.savefig(
    f"{output_dir}/CHGNet_four_adsorption_sites_3D.png",
    dpi=400,
    bbox_inches="tight"
)

plt.show()
