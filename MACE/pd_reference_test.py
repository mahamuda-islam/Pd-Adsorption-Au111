from ase import Atoms
from mace.calculators import mace_mp

calc = mace_mp(
    model="medium",
    device="cpu",
    default_dtype="float32"
)

for size in [20, 25, 30]:
    pd = Atoms(
        "Pd",
        positions=[[size/2, size/2, size/2]],
        cell=[size, size, size],
        pbc=True
    )

    pd.calc = calc
    energy = pd.get_potential_energy()

    print(f"Box size: {size} Angstrom | Pd energy: {energy:.8f} eV")
