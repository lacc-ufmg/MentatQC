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

The MentatQC computational workflow is organized into three
complementary modules, integrating molecular mechanics,
semiempirical methods, and quantum chemical calculations.

Each module can be executed independently, allowing users
to customize the computational workflow according to their
research objectives.

```mermaid
flowchart TD

    A["Molecular Dataset<br/>CSV / XLSX — SMILES"]

    subgraph M1["Module I — Molecular Preparation"]
        B["Open Babel<br/>Structure Preparation"]
        C["MMFF94<br/>Molecular Mechanics"]
        D["xTB<br/>Semiempirical Geometry Optimization"]

        B --> C --> D
    end

    E["Optimized XYZ Files"]

    subgraph M2["Module II — Quantum Chemistry"]
        F["Psi4"]
        G["Geometry Optimization"]
        H["Single-Point Calculation"]
        I["Electronic Properties<br/>and RESP Charges"]

        F --> G
        F --> H
        G --> I
        H --> I
    end

    subgraph M3["Module III — File Conversion"]
        J["Open Babel<br/>MOL2 Generation"]
        K["Atomic Charge Assignment"]

        J --> K
    end

    L["Computational Output<br/>XYZ · MOL2 · JSON · CHARGES · LOG"]

    A --> B
    D --> E
    E --> F
    I --> J
    K --> L

    classDef preparation fill:#3776AB,color:#fff,stroke:#245580
    classDef quantum fill:#16856B,color:#fff,stroke:#10634F
    classDef conversion fill:#7952B3,color:#fff,stroke:#563D7C
    classDef files fill:#64748B,color:#fff,stroke:#475569

    class B,C,D preparation
    class F,G,H,I quantum
    class J,K conversion
    class A,E,L files
```

### Module I — Molecular Preparation

Molecular structures are prepared from SMILES representations
using Open Babel. Hydrogen atoms are added, and molecular
mechanics optimization is performed using the MMFF94 force field,
followed by semiempirical geometry optimization with xTB.

### Module II — Quantum Chemistry

Molecular geometries are processed using Psi4, allowing geometry
optimization or single-point energy calculations with user-defined
computational methods and basis sets.

Electronic properties and RESP atomic charges are calculated
and exported into structured output files.

### Module III — File Conversion

Molecular geometries in XYZ format are converted into MOL2 files
using Open Babel. Externally calculated atomic charges are assigned
to the corresponding atoms in the resulting molecular structures.

## Repository Structure

```text
MentatQC/
├── assets/                  # Logos and visual resources
├── docs/                    # Technical documentation
├── examples/                # Input files and practical examples
├── source/                  # Python source code
├── environment.yml          # Computational environment
├── .gitattributes           # Git attributes
├── .gitignore               # Git exclusion rules
├── LICENSE                  # GNU General Public License v3.0
└── README.md                # Project documentation
```

| Directory | Description |
|---|---|
| `assets/` | Logos, diagrams, and visual resources. |
| `docs/` | Technical documentation and user guides. |
| `examples/` | Molecular datasets and practical examples. |
| `source/` | Source code and computational modules. |

## Computational Tools

| Software | Application |
|---|---|
| Open Babel | Molecular structure preparation and file conversion |
| xTB | Semiempirical geometry optimization |
| Psi4 | Quantum chemical calculations |
| Python | Workflow automation and data processing |

## Installation

## Installation

### System Requirements

- Linux or Windows Subsystem for Linux (WSL).
- Git.
- Miniforge with Mamba (recommended) or Conda.

### Step 1 — Install Miniforge

Download and install Miniforge from the official repository:

[Miniforge — Official Repository](https://github.com/conda-forge/miniforge)

### Step 2 — Clone the Repository

```bash
git clone https://github.com/lacc-ufmg/MentatQC.git
cd MentatQC
```

### Step 3 — Create the Computational Environment

Using Mamba (recommended):

```bash
mamba env create -f environment.yml
```

Alternatively, using Conda:

```bash
conda env create -f environment.yml
```

### Step 4 — Activate the Environment

```bash
mamba activate Mentat
```

Alternatively:

```bash
conda activate Mentat
```

### Step 5 — Verify the Installation

Verify that the main computational tools are available:

```bash
python --version
obabel -V
xtb --version
psi4 --version
```

### Computational Dependencies

| Software | Version | Application |
|---|---|---|
| Python | 3.12.3 | Workflow automation |
| Open Babel | 3.1.1 | Molecular preparation and file conversion |
| xTB | 6.7.1 | Semiempirical calculations |
| Psi4 | 1.9.1 | Quantum chemical calculations |
| RDKit | 2025.03.2 | Cheminformatics |
| RESP | 1.0 | Atomic charge calculation |
| NumPy | 1.26.4 | Numerical calculations |
| Pandas | 2.2.3 | Data processing |
| SciPy | 1.12.0 | Scientific computing |

All computational dependencies are specified in the
`environment.yml` file to support reproducibility.

> [!NOTE]
> The current computational environment is intended for Linux
> and Windows Subsystem for Linux (WSL). Native Windows and
> macOS compatibility have not yet been validated.

> [!IMPORTANT]
> Activate the Mentat environment before executing any
> computational module.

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
