from ase.build import fcc111, add_adsorbate
from ase.io import write

# Build Au(111) slab: 4 layers, 4x4 supercell
slab = fcc111('Au', size=(4, 4, 4), vacuum=10.0)

# Add Pd adsorbate at fcc hollow site
add_adsorbate(slab, 'Pd', height=2.0, position='fcc')

# Save as VASP POSCAR
write('structures/ads.vasp', slab, format='vasp')

print("Structure generated successfully.")
print("Number of atoms:", len(slab))
print("Number of Au atoms:", sum(slab.get_chemical_symbols().count('Au') for _ in []))
print("Number of Pd atoms:", slab.get_chemical_symbols().count('Pd'))
