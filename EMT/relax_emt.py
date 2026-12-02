from ase.io import read, write
from ase.optimize import BFGS
from ase.calculators.emt import EMT

# Read the initial Pd/Au structure
atoms = read('structures/ads.vasp')

# Attach EMT calculator
atoms.calc = EMT()

# Geometry optimisation
opt = BFGS(
    atoms,
    trajectory='results/EMT/relax.traj',
    logfile='results/EMT/relax.log'
)

opt.run(fmax=0.01)

# Print final energy
energy = atoms.get_potential_energy()
print("Final energy (eV):", energy)

# Save relaxed structure
write('structures/relaxed_structure.vasp', atoms, format='vasp', direct=False)
