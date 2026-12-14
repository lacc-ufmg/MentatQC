<p align="center">
  <img src="assets/logo.png" alt="MentatQC Logo" width="350">
</p>

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Conda](https://img.shields.io/badge/Conda-44A833?style=for-the-badge&logo=anaconda&logoColor=white)
![Open Babel](https://img.shields.io/badge/Open%20Babel-555555?style=for-the-badge)
![xTB](https://img.shields.io/badge/xTB-7952B3?style=for-the-badge)
![Psi4](https://img.shields.io/badge/Psi4-007F86?style=for-the-badge)
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue?style=for-the-badge)](LICENSE)

*Molecular Modeling | Quantum Chemistry | Workflow Automation*

</div>


---

## Overview

MentatQC is a modular computational chemistry framework developed
to automate molecular structure preparation, geometry optimization,
and electronic structure calculations.

The framework integrates molecular mechanics, semiempirical methods,
and quantum chemical calculations through established computational
tools, including Open Babel, xTB, and Psi4. Its modular architecture
enables users to perform individual computational tasks or combine
them into a comprehensive molecular modeling workflow.

MentatQC aims to reduce manual intervention, standardize computational
procedures, and improve the reproducibility of molecular modeling
studies, facilitating the processing of molecular datasets and the
extraction of electronic and structural properties.

## Key Features

### Molecular Preparation

- Molecular structure generation from SMILES.
- Molecular dataset input through CSV and XLSX files.
- Automatic hydrogen addition.
- Molecular mechanics optimization using the MMFF94 force field.

### Geometry Optimization

- Semiempirical geometry optimization using xTB.
- Automated processing of molecular datasets.
- Individual computational log files.

### Quantum Chemistry

- Integration with the Psi4 quantum chemistry package.
- Geometry optimization and single-point energy calculations.
- User-defined computational methods and basis sets.
- Configurable computational resources.

### Electronic Properties

- HOMO and LUMO orbital energies.
- HOMO–LUMO energy gap.
- SCF total energy.
- Electric dipole moment.
- Electric quadrupole moment.
- Dipole polarizability tensor.
- Electrostatic potential (ESP).
- Restrained electrostatic potential (RESP) atomic charges.

### File Management

- Molecular structure conversion between XYZ and MOL2 formats.
- Assignment of externally calculated atomic charges to MOL2 files.
- Structured electronic property output in JSON format.
- Standardized molecular geometry and atomic charge files.

### Application Development

A standalone executable application is currently under development
to improve accessibility and facilitate the use of MentatQC.


## Computational Workflow

```mermaid
flowchart TD
    A[Molecular Input] --> B[Structure Preparation]
    B --> C[Molecular Mechanics]
    C --> D[xTB Geometry Optimization]
    D --> E[Quantum Chemical Calculations]
    E --> F[Electronic Properties]
    F --> G[Structured Output]
```

## Computational Tools

| Software | Application |
|---|---|
| Open Babel | Molecular structure preparation and file conversion |
| xTB | Semiempirical geometry optimization |
| Psi4 | Quantum chemical calculations |
| Python | Workflow automation and data processing |

## Installation

### Prerequisites

- Linux or Windows Subsystem for Linux (WSL)
- Git
- Miniforge with Mamba

### Clone the repository

```bash
git clone https://github.com/lacc-ufmg/MentatQC.git
cd MentatQC
```

### Create the computational environment

```bash
mamba env create -f environment.yml
```

### Activate the environment

```bash
mamba activate Mentat
```

### Verify the installation

```bash
python --version
xtb --version
psi4 --version
obabel -V
```

## Usage

Execution instructions and examples will be provided here.

## Scientific Applications

MentatQC is designed to support computational studies in areas
such as:

- Molecular modeling.
- Quantum chemistry.
- Computational drug discovery.
- Molecular property calculations.
- Structure–activity relationship studies.

## Citation

Citation information will be provided here.

## Author

**João Pedro Gallo Almeida do Val**

Department of Chemistry  
Federal University of Minas Gerais (UFMG)  
Brazil

## Acknowledgments

Federal University of Minas Gerais — UFMG.
## License

MentatQC is free and open-source software distributed under the
GNU General Public License v3.0 (GPL-3.0).

See the [LICENSE](LICENSE) file for further details.
