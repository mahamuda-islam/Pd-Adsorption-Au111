import os

from ase.io import read, write
from ase.optimize import BFGS
from chgnet.model import CHGNet
from chgnet.model.dynamics import CHGNetCalculator


# Create output directory
output_dir = "results/CHGNet"
os.makedirs(output_dir, exist_ok=True)


# Read initial FCC structure
atoms = read("structures/ads.vasp")

# Load CHGNet
model = CHGNet.load()
atoms.calc = CHGNetCalculator(model=model)

# Geometry optimisation
opt = BFGS(
    atoms,
    trajectory=f"{output_dir}/CHGNet_FCC.traj",
    logfile=f"{output_dir}/CHGNet_FCC.log"
)

opt.run(fmax=0.05)

# Save relaxed structure
write(f"{output_dir}/CHGNet_FCC_relaxed.vasp", atoms)

print("CHGNet FCC optimisation completed")
print("Final energy:", atoms.get_potential_energy(), "eV")
print("Final maximum force:", abs(atoms.get_forces()).max(), "eV/Å")
