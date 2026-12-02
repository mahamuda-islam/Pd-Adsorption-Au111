from ase.io import read
from dftd4.ase import DFTD4

# Read clean Au slab
atoms = read("structures/clean_Au.vasp")

print("Number of atoms:", len(atoms))
print("Periodic boundary conditions:", atoms.pbc)

# Attach DFT-D4 calculator using PBE parameters
atoms.calc = DFTD4(method="PBE")

# Calculate dispersion energy and forces
energy = atoms.get_potential_energy()
forces = atoms.get_forces()

print("\nD4 calculation successful")
print("D4 dispersion energy:", energy, "eV")
print("Maximum D4 force:", abs(forces).max(), "eV/Angstrom")
