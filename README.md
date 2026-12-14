<p align="center">
  <img src="assets/logo.png" alt="MentatQC Logo" width="350">
</p>

<h1 align="center">MentatQC</h1>

<p align="center">
  <strong>Automated Computational Chemistry Framework</strong>
</p>
# MentatQC

<div align="center">

## Automated Computational Chemistry Framework

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Conda](https://img.shields.io/badge/Conda-44A833?style=for-the-badge&logo=anaconda&logoColor=white)
![Open Babel](https://img.shields.io/badge/Open%20Babel-555555?style=for-the-badge)
![xTB](https://img.shields.io/badge/xTB-7952B3?style=for-the-badge)
![Psi4](https://img.shields.io/badge/Psi4-007F86?style=for-the-badge)
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](LICENSE)
*Molecular Modeling | Quantum Chemistry | Workflow Automation*

</div>

---

## Overview

MentatQC is a modular computational chemistry framework designed
to automate molecular structure preparation, geometry optimization,
and electronic structure calculations.

By integrating established computational chemistry tools into a
unified workflow, MentatQC aims to improve efficiency,
reproducibility, and standardization in molecular modeling studies.

The framework was developed to facilitate computational studies
involving molecular systems, reducing manual intervention and
providing a systematic approach to computational chemistry workflows.

## Key Features

- Automated molecular structure preparation.
- Molecular geometry optimization.
- Integration with Open Babel, xTB, and Psi4.
- Semiempirical and quantum chemical calculations.
- Automated extraction of molecular properties.
- Modular computational architecture.
- Standardized input and output files.
- Reproducible computational workflows.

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
