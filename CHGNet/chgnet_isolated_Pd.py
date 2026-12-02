from ase import Atoms
from chgnet.model import CHGNet
from chgnet.model.dynamics import CHGNetCalculator

# Create an isolated Pd atom in a large vacuum box
pd = Atoms(
    "Pd",
    positions=[[10, 10, 10]],
    cell=[20, 20, 20],
    pbc=False
)

# Load CHGNet
model = CHGNet.load()
pd.calc = CHGNetCalculator(model=model)

# Calculate isolated Pd energy
energy = pd.get_potential_energy()

print("Isolated Pd calculation completed")
print("Pd reference energy:", energy, "eV")
