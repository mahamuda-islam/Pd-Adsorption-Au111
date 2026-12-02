import os

from ase.io import read, write
from ase.optimize import BFGS
from ase.calculators.emt import EMT


# Create output directory
output_dir = "results/EMT"
os.makedirs(output_dir, exist_ok=True)

sites = ["hcp", "bridge", "ontop"]

for site in sites:

    print("\nRelaxing", site.upper(), "site")

    atoms = read(f"structures/ads_{site}.vasp")
    atoms.calc = EMT()

    opt = BFGS(
        atoms,
        trajectory=f"{output_dir}/relax_{site}.traj",
        logfile=f"{output_dir}/relax_{site}.log"
    )

    opt.run(fmax=0.01)

    energy = atoms.get_potential_energy()

    print(f"{site.upper()} final energy: {energy:.12f} eV")

    write(
        f"structures/relaxed_{site}.vasp",
        atoms,
        format="vasp",
        direct=False
    )
