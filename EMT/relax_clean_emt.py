from ase.io import read, write
from ase.optimize import BFGS
from ase.calculators.emt import EMT

# Read clean Au slab
atoms = read('structures/clean_Au.vasp')

# Attach EMT
atoms.calc = EMT()

# Geometry optimisation
opt = BFGS(atoms, trajectory='results/EMT/clean_Au.traj',
           logfile='results/EMT/clean_Au.log')

opt.run(fmax=0.01)

# Calculate final energy
energy = atoms.get_potential_energy()
print("Clean Au slab energy (eV):", energy)

# Save relaxed structure
write('structures/relaxed_clean_Au.vasp', atoms, format='vasp', direct=False)
