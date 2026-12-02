import os
import csv


# Create output directory
output_dir = "results/EMT"
os.makedirs(output_dir, exist_ok=True)


clean_au_energy = 7.557532556099807
isolated_pd_energy = 3.900000000000000

total_energies = {
    "FCC": 8.176096084821232,
    "HCP": 8.174644323657,
    "Bridge": 8.271097137493,
    "Top": 8.714582207499
}


output_file = f"{output_dir}/emt_adsorption_results.csv"

with open(output_file, "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Adsorption site",
        "Total energy (eV)",
        "Adsorption energy (eV)"
    ])

    for site, total_energy in total_energies.items():

        adsorption_energy = (
            total_energy - clean_au_energy - isolated_pd_energy
        )

        writer.writerow([
            site,
            f"{total_energy:.12f}",
            f"{adsorption_energy:.12f}"
        ])

        print(f"{site}: {adsorption_energy:.12f} eV")


print(f"\nResults saved to {output_file}")
