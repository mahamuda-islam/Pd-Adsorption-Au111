from ase.build import fcc111
from ase.io import write

# Build clean Au(111) slab
slab = fcc111('Au', size=(4, 4, 4), vacuum=10.0)

# Save structure
write('structures/clean_Au.vasp', slab, format='vasp')

print("Clean Au slab generated.")
print("Number of atoms:", len(slab))
