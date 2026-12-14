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

MentatQC provides three independent computational modules that
can be executed directly from the command line.

Before running any module, activate the computational environment
and navigate to the MentatQC repository:

```bash
mamba activate Mentat
cd MentatQC
```

### Module I — Molecular Preparation and xTB Optimization

**Script:** `source/runxtb.py`

This module processes molecular datasets containing SMILES
representations, adds hydrogen atoms, performs molecular mechanics
optimization using MMFF94, and subsequently optimizes molecular
geometries using xTB.

#### Input Dataset

The input dataset must be provided in CSV or XLSX format and
contain columns corresponding to molecular identifiers and SMILES.

Example:

| ID | SMILES |
|---|---|
| MOL001 | CCO |
| MOL002 | CC(=O)O |
| MOL003 | c1ccccc1 |
| MOL004 | CC(=O)NC1=CC=C(O)C=C1 |

#### Command-Line Arguments

| Argument | Description |
|---|---|
| `-e`, `--read_excel` | Path to the CSV or XLSX input dataset. |
| `-s`, `--read_smiles` | Column containing SMILES representations. |
| `-c`, `--colune_name` | Column containing molecular identifiers. |
| `-o`, `--output` | Output directory. |
| `-p`, `--processors` | Number of processors assigned to xTB. |

#### Execution Example

```bash
python source/runxtb.py \
    -e examples/molecules.csv \
    -s SMILES \
    -c ID \
    -o results/xtb \
    -p 4
```

#### Output Files

| File | Description |
|---|---|
| `MOL001.xyz` | Optimized molecular geometry. |
| `MOL001.log` | xTB computational log. |

The output directory is automatically created if it does not exist.
Additional files generated by xTB may also be present.

### Module II — Quantum Chemical Calculations

**Script:** `source/programa_runpsi4.py`

This module performs quantum chemical calculations using Psi4,
allowing users to select computational methods, basis sets,
and computational resources.

The module supports geometry optimization and single-point
calculations, followed by electronic property calculations
and RESP atomic charge estimation.

#### Command-Line Arguments

| Argument | Description |
|---|---|
| `-i`, `--input_file` | Input geometry in XYZ or MOPAC output format. |
| `-b`, `--basis` | Basis set used in the calculation. |
| `-m`, `--metodo` | Quantum chemical method. |
| `-t`, `--threads` | Number of computational threads. |
| `-o`, `--output_dir` | Output directory. |
| `-n`, `--nome` | Base name of the output files. |
| `-opt`, `--optimize` | Enables geometry optimization. |

#### Geometry Optimization

Example using B3LYP/6-31G**:

```bash
mkdir -p results/psi4/MOL001

python source/programa_runpsi4.py \
    -i results/xtb/MOL001.xyz \
    -b "6-31G**" \
    -m b3lyp \
    -t 4 \
    -o results/psi4/MOL001 \
    -n MOL001 \
    -opt
```

#### Single-Point Calculation

Example using B3LYP/cc-pVTZ:

```bash
mkdir -p results/psi4/MOL001_SP

python source/programa_runpsi4.py \
    -i results/xtb/MOL001.xyz \
    -b cc-pVTZ \
    -m b3lyp \
    -t 4 \
    -o results/psi4/MOL001_SP \
    -n MOL001
```

Single-point calculations are performed when the optimization
argument (`-opt`) is omitted.

#### Output Files

| File | Description |
|---|---|
| `MOL001.xyz` | Molecular geometry. |
| `MOL001.json` | Calculated electronic properties. |
| `MOL001.charges` | RESP atomic charges. |
| `MOL001_grid.dat` | Electrostatic potential grid coordinates. |
| `MOL001_grid_esp.dat` | Electrostatic potential values. |

> [!NOTE]
> The output directory must exist before executing this module.
> A separate output directory for each molecule is recommended
> to prevent intermediate file conflicts.

> [!IMPORTANT]
> The current implementation allocates approximately 3 GB of
> memory per computational thread. Ensure that sufficient
> RAM is available before starting a calculation.

### Module III — MOL2 Generation and Charge Assignment

**Script:** `source/mol2creator.py`

This module converts molecular geometries from XYZ to MOL2
format using Open Babel and assigns externally calculated
atomic charges to the resulting molecular structure.

#### Command-Line Arguments

| Argument | Description |
|---|---|
| `-x`, `--xyz_file` | Path to the XYZ molecular geometry. |
| `-c`, `--charges_file` | Path to the atomic charge file (`.charges` or `.txt`). |

#### Execution Example

```bash
python source/mol2creator.py \
    -x results/psi4/MOL001/MOL001.xyz \
    -c results/psi4/MOL001/MOL001.charges
```

#### Output Files

| File | Description |
|---|---|
| `MOL001.mol2` | Molecular structure with assigned atomic charges. |

The MOL2 file is generated in the same directory as the
input XYZ file.

> [!WARNING]
> The number and order of atomic charges must correspond
> exactly to the atoms in the resulting molecular structure.
> The current implementation also reformats the original
> XYZ file in place.

### Command-Line Help

Additional information about the available arguments can
be obtained using the following commands:

```bash
python source/runxtb.py --help
python source/programa_runpsi4.py --help
python source/mol2creator.py --help
```
## Practical Examples

MentatQC provides two complementary examples to demonstrate
its computational capabilities, ranging from simple molecular
systems to a real-world scientific application.

### Example I — Basic Molecular Dataset

A small dataset containing five representative organic molecules
is provided for introductory purposes and installation testing.

The dataset includes:

- Ethanol
- Acetic acid
- Benzene
- Paracetamol
- Caffeine

This example allows users to explore the computational modules
without requiring extensive computational resources.

**Dataset:** [Basic Molecular Dataset](examples/basic/molecules.csv)

### Example II — Human Kynurenine 3-Monooxygenase (hKMO) Inhibitors

[![DOI](https://img.shields.io/badge/DOI-10.1021%2Facsomega.5c03404-blue)](https://doi.org/10.1021/acsomega.5c03404)

This scientific case study provides a molecular dataset of human
kynurenine 3-monooxygenase (hKMO) inhibitors associated with
research published in ACS Omega in 2025.

The dataset illustrates the application of MentatQC to
computational medicinal chemistry and molecular modeling,
including:

- Automated molecular structure preparation.
- Semiempirical geometry optimization.
- Quantum chemical calculations.
- Electronic property extraction.
- RESP atomic charge calculations.
- MOL2 file generation.

**Dataset:** [hKMO Inhibitors](examples/hKMO/dataset.csv)

#### Associated Publication

*First 4D-QSAR Study of Human Kynurenine 3 Monooxygenase (hKMO)
Inhibitors: Integrating Chemical Space Networks and an Explainable
Artificial Intelligence Platform for Neurodegenerative Disease
Drug Discovery.*

**ACS Omega**, 2025, **10**, 39751–39762.

**DOI:** [10.1021/acsomega.5c03404](https://doi.org/10.1021/acsomega.5c03404)

Users employing this dataset in their research are encouraged
to cite the associated publication.

## Input and Output Files

MentatQC supports standard molecular file formats and structured
data files commonly used in computational chemistry.

### Supported Input Formats

| Format | Extension | Description |
|---|---|---|
| CSV | `.csv` | Molecular datasets containing identifiers and SMILES. |
| Excel | `.xlsx` | Molecular datasets in spreadsheet format. |
| XYZ | `.xyz` | Cartesian molecular coordinates. |
| MOPAC Output | `.out` | Molecular geometries from MOPAC calculations. |
| Atomic Charges | `.charges`, `.txt` | Atomic partial charges. |

### Generated Output Formats

| Format | Extension | Description |
|---|---|---|
| XYZ | `.xyz` | Molecular geometries. |
| MOL2 | `.mol2` | Molecular structures with atomic partial charges. |
| JSON | `.json` | Calculated electronic properties. |
| Atomic Charges | `.charges` | RESP atomic charges. |
| ESP Grid | `_grid.dat` | Electrostatic potential grid coordinates. |
| ESP Values | `_grid_esp.dat` | Electrostatic potential values. |
| Log | `.log` | xTB computational records. |

These formats facilitate interoperability with external
computational chemistry software, molecular visualization
tools, and subsequent data analysis workflows.

## Scientific Applications

MentatQC is designed to support computational chemistry research
across different scientific domains.

Potential applications include:

- Molecular modeling.
- Computational medicinal chemistry.
- Computer-aided drug design (CADD).
- Quantitative structure–activity relationship (QSAR) studies.
- Molecular electronic property analysis.
- Structure–property relationship investigations.
- Molecular dataset preparation for machine learning.
- High-throughput molecular calculations.
- Molecular descriptor generation workflows.
- Atomic partial charge calculations.
- Computational chemistry education.

The modular architecture allows MentatQC to be integrated into
different computational workflows according to specific
research requirements.
## Development Roadmap

MentatQC is under active development, with ongoing efforts
to improve its computational capabilities, usability,
reproducibility, and accessibility.

### Implemented Features

- [x] Molecular dataset processing from CSV and XLSX files.
- [x] Molecular preparation using Open Babel.
- [x] Molecular mechanics optimization using MMFF94.
- [x] Semiempirical geometry optimization using xTB.
- [x] Quantum chemical calculations using Psi4.
- [x] Electronic property extraction.
- [x] RESP atomic charge calculations.
- [x] MOL2 file generation.
- [x] Computational environment configuration.
- [x] Scientific case study and example datasets.

### Ongoing Development

- [ ] Executable application.
- [ ] Standardization of command-line arguments.
- [ ] Improved computational error handling.
- [ ] Automated validation of input and output files.
- [ ] Comprehensive technical documentation.

### Future Perspectives

- [ ] Unified command-line interface (CLI).
- [ ] Fully integrated computational workflow.
- [ ] Automated computational testing.
- [ ] High-performance computing (HPC) integration.
- [ ] Containerized distribution using Apptainer.
- [ ] Expanded computational methods and properties.
- [ ] Cross-platform compatibility.
- [ ] Versioned software releases.

Contributions, suggestions, and bug reports are welcome
through the GitHub Issues section.

## Citation

A scientific publication describing the development,
methodology, and computational capabilities of MentatQC
is currently planned.

Until the associated publication becomes available,
please cite the software using the information provided
in the [CITATION.cff](CITATION.cff) file..

## Authors and Contributors

### Lead Developer

**João Pedro Gallo Almeida do Val**

Department of Chemistry  
Federal University of Minas Gerais (UFMG), Brazil

### Scientific Supervisor

**João Paulo Ataíde Martins**

Department of Chemistry  
Federal University of Minas Gerais (UFMG), Brazil

### Contributors

- **[Contributor Name]** — Executable application development.

### Research Group

MentatQC is developed within the LACC research group
at the Department of Chemistry, Federal University of
Minas Gerais (UFMG), Brazil.

## Acknowledgments

The developers gratefully acknowledge the institutional and
scientific support provided by the Department of Chemistry (DQ)
and the Graduate Program in Chemistry (PPGQ) of the Federal
University of Minas Gerais (UFMG), Brazil.

The developers also acknowledge the financial support provided
by the following Brazilian research funding agencies:

- Coordination for the Improvement of Higher Education
  Personnel (CAPES).
- National Council for Scientific and Technological
  Development (CNPq).
- Minas Gerais Research Foundation (FAPEMIG).

Special thanks are extended to the scientific community
responsible for the development and maintenance of the
open-source computational tools integrated into MentatQC,
particularly Open Babel, xTB, Psi4, and RESP.

## License

MentatQC is distributed under the GNU General Public License
v3.0 (GPL-3.0).

See the [LICENSE](LICENSE) file for further details.

---

<p align="center">
    Developed at LACC — UFMG, Brazil
</p>
