import os

from ase.io import read, write
from ase.optimize import BFGS
from chgnet.model import CHGNet
from chgnet.model.dynamics import CHGNetCalculator


# Create output directory
output_dir = "results/CHGNet"
os.makedirs(output_dir, exist_ok=True)


# Read clean Au slab
atoms = read("structures/clean_Au.vasp")

# Load CHGNet
model = CHGNet.load()
atoms.calc = CHGNetCalculator(model=model)

# Optimise clean Au slab
opt = BFGS(
    atoms,
    trajectory=f"{output_dir}/CHGNet_clean_Au.traj",
    logfile=f"{output_dir}/CHGNet_clean_Au.log"
)

opt.run(fmax=0.05)

# Save relaxed structure
write(f"{output_dir}/CHGNet_clean_Au_relaxed.vasp", atoms)

print("Clean Au optimisation completed")
print("Final energy:", atoms.get_potential_energy(), "eV")
print("Maximum force:", abs(atoms.get_forces()).max(), "eV/Å")
