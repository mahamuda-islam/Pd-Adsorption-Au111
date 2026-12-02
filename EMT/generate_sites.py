import os

from ase.build import fcc111, add_adsorbate
from ase.io import write


# Create structures directory if needed
os.makedirs("structures", exist_ok=True)

sites = ["hcp", "bridge", "ontop"]

for site in sites:

    # Build the same Au(111) slab
    slab = fcc111("Au", size=(4, 4, 4), vacuum=10.0)

    # Add Pd at the selected adsorption site
    add_adsorbate(slab, "Pd", height=2.0, position=site)

    # Save the initial structure
    filename = f"structures/ads_{site}.vasp"
    write(filename, slab, format="vasp")

    print(f"{site.upper()} structure saved as {filename}")
    print(f"Number of atoms: {len(slab)}")
