# Computational Study of Pd Adsorption on Au(111)

## Overview

This project investigates the adsorption of a palladium (Pd) atom
on the Au(111) surface using computational atomistic methods.

The study compares the adsorption energies and relaxed geometries
obtained using three interatomic potentials:

- Effective Medium Theory (EMT)
- MACE (Multi-Atomic Cluster Expansion)
- CHGNet (Crystal Hamiltonian Graph Neural Network)

Additionally, the DFT-D4 dispersion correction is evaluated on
CHGNet-relaxed structures to examine its contribution to the
adsorption energy.

The calculations are performed using the Atomic Simulation
Environment (ASE) in Python.

## Objectives

- Construct and study Pd adsorption on Au(111).
- Investigate four adsorption sites: FCC, HCP, Bridge and On-top.
- Compare adsorption energies predicted by different potentials.
- Compare relaxed adsorption geometries and adsorption heights.
- Examine the contribution of the D4 dispersion correction.
- Analyse similarities and differences between the computational methods.

## Computational Methods

### 1. EMT

Effective Medium Theory is used as a computationally inexpensive
interatomic potential for atomic structure optimisation and
adsorption energy calculations.

### 2. MACE

MACE is a machine-learning interatomic potential used to study
the adsorption system and compare its predictions with EMT.

### 3. CHGNet

CHGNet is a graph neural network-based interatomic potential.
It is employed to calculate adsorption energies and optimise
the atomic structures.

### 4. DFT-D4

The D4 method accounts for dispersion interactions.
In this project, D4 contributions are evaluated on
CHGNet-relaxed geometries.

D4 is used as a dispersion correction analysis and is not
treated as an independent geometry optimisation method.

## Adsorption Sites

The following four adsorption configurations are investigated:

- FCC hollow site
- HCP hollow site
- Bridge site
- On-top site

## Results

### 1. Adsorption Energy Comparison

Adsorption energies obtained using EMT, MACE and CHGNet
are summarised below.

| Adsorption Site | EMT (eV) | MACE (eV) | CHGNet (eV) |
|---|---:|---:|---:|
| FCC | -3.281436 | -2.195266 | -2.142460 |
| HCP | -3.282888 | -2.181549 | -2.147430 |
| Bridge | -3.186435 | -2.171798 | -2.204480 |
| On-top | -2.742950 | -1.884185 | -2.124980 |

The preferred adsorption site differs between the methods.
EMT marginally favours HCP, MACE marginally favours FCC,
whereas CHGNet favours the Bridge site.

The FCC and HCP predictions from EMT and MACE are very close
in energy.

### 2. Adsorption Height Comparison

| Adsorption Site | EMT (Å) | MACE (Å) | CHGNet (Å) |
|---|---:|---:|---:|
| FCC | 2.0043 | 1.9485 | 1.8340 |
| HCP | 2.0050 | 1.9594 | 1.8241 |
| Bridge | 1.9655 | 1.8583 | 1.6331 |
| On-top | 2.3394 | 1.8450 | 1.2925 |

### 3. D4 Dispersion Contributions

D4 contributions evaluated on CHGNet-relaxed geometries:

| Adsorption Site | D4 Contribution (eV) |
|---|---:|
| FCC | -0.419717 |
| HCP | -0.390312 |
| Bridge | -0.357516 |
| On-top | -0.112609 |

These values represent the D4 contribution relative to the
clean Au slab and isolated Pd reference. They are not
D4-corrected CHGNet adsorption energies.

## Repository Structure

```text
Pd-Adsorption-Au111/
│
├── EMT/
│   ├── clean_slab.py
│   ├── slab.py
│   ├── generate_sites.py
│   ├── relax_clean_emt.py
│   ├── relax_emt.py
│   ├── relax_other_sites.py
│   ├── adsorption_results.py
│   └── emt_adsorption_geometry.py
│
├── MACE/
│   ├── mace_calculations.py
│   └── adsorption_geometry.py
│
├── CHGNet/
│   ├── chgnet_clean_Au.py
│   ├── chgnet_remaining.py
│   ├── relax_chgnet.py
│   ├── inspect_chgnet_geometry.py
│   └── plot_four_sites.py
│
├── D4/
│   ├── d4_all_structures.py
│   ├── D4_contributions.py
│   └── test_d4.py
│
├── analysis/
│   ├── geometry_comparison.py
│   ├── results_comparison.py
│   ├── adsorption_energy_comparison.py
│   ├── adsorption_height_comparison.py
│   └── verify_adsorption_sites.py
│
├── structures/
│   └── Input and relaxed atomic structures
│
├── results/
│   ├── EMT/
│   ├── MACE/
│   ├── CHGNet/
│   ├── D4/
│   └── figures/
│
├── requirements.txt
├── .gitignore
└── README.md
