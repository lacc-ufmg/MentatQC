#!/usr/bin/env python
import psi4
import numpy as np
from openbabel import openbabel as pb
import os
import csv
import argparse
import json
import resp
try:
    from psi4.driver import constants
except ModuleNotFoundError:
    import qcelemental as qcel
    constants = qcel.PhysicalConstantsContext("CODATA2014")
bohr_to_angstrom = constants.bohr2angstroms

def convert_to_xyz(input_file):

    if input_file.endswith('.out'):
        base_name = os.path.splitext(os.path.basename(input_file))[0]
        first_xyz_file = "out_" + base_name + ".xyz"
        obConversion = pb.OBConversion()
        obConversion.SetInAndOutFormats("mopout", "xyz")

        mol = pb.OBMol()
        obConversion.ReadFile(mol, input_file)

        obConversion.WriteFile(mol, first_xyz_file)
    elif input_file.endswith('.xyz'):
        first_xyz_file = input_file
    else:
        raise ValueError("Invalid file format. Only .out and .xyz files are supported.")

    return first_xyz_file

def runpsi4(geometry_file, basis, metodo, threads, nome, output_dir, optimize):
    
    first_output_file = convert_to_xyz(geometry_file)

    base_name = os.path.basename(geometry_file)
    base_name = os.path.splitext(base_name)[0]

    molecule_geometry = psi4.geometry(open(first_output_file).read())

    os.chdir(output_dir)

    psi4.set_options({
        'basis': basis,
    })

  
    psi4.core.set_num_threads(int(threads))

    psi4.set_memory(int(threads)*3000000000)

    symbols = []
    for i in range(molecule_geometry.natom()):
        symbols.append(molecule_geometry.symbol(i))
    
    if optimize:
        molecule_optimized = psi4.optimize(metodo, molecule=molecule_geometry, properties=["DIPOLE_POLARIZABILITIES", "DIPOLE", "QUADRUPOLE","GRID_ESP"], return_wfn=True, maxiter=2000, geom_maxiter=2000)
    else:
        molecule_optimized = psi4.energy(metodo, molecule=molecule_geometry, properties=["DIPOLE_POLARIZABILITIES", "DIPOLE", "QUADRUPOLE","GRID_ESP"], return_wfn=True, maxiter=2000)

    wfn = molecule_optimized[1]
    molecule = wfn.molecule()

    coordinates = molecule.geometry()
    coordinates = coordinates.np.astype('float')*bohr_to_angstrom
    points = []
    for scale_factor in [1.4, 1.6, 1.8, 2.0]:
        shell, radii = resp.vdw_surface(coordinates, symbols, scale_factor,
                1.0, {'BR':1.85})
        points.append(shell)
    points = np.concatenate(points)
    if 'Bohr' in str(molecule_geometry.units()):
        points /= bohr_to_angstrom
        np.savetxt('grid.dat', points, fmt='%15.10f')
        points *= bohr_to_angstrom
    else:
        np.savetxt('grid.dat', points, fmt='%15.10f')

    psi4.properties(metodo, properties=["DIPOLE_POLARIZABILITIES", "GRID_ESP"])
    # molecule_variables = psi4.core.variables()

    oeprops = psi4.core.OEProp(wfn)
    oeprops.add("GRID_ESP")
    oeprops.add("DIPOLE")
    oeprops.add("QUADRUPOLE")
    # oeprops.add("DIPOLE_POLARIZABILITIES")
    oeprops.compute()
    psi4.core.print_variables()
    # np.asarray(wfn.molecule().geometry())
    
    # Cálculo de cargas RESP
    options = {"GRID":["grid.dat"],"ESP":["grid_esp.dat"]}
    charges1 = resp.resp([molecule], options)
    options['RESP_A'] = 0.001
    options['grid'] = ['1_%s_grid.dat' %molecule.name()]
    options['esp'] = ['1_%s_grid_esp.dat' %molecule.name()]
    options['VDW_RADII'] = {'Br':1.85}
    charges2 = resp.resp([molecule], options)
    with open(f"{nome}.charges", 'w') as f:
        for i in range(molecule.natom()):
            f.write(f"{charges2[1][i]}\n")
    
    os.rename("1_%s_grid.dat" %molecule.name(), f"{nome}_grid.dat")
    os.rename("1_%s_grid_esp.dat" %molecule.name(), f"{nome}_grid_esp.dat")

    # propeties_file = nome + ".csv"

    propeties_file = nome + ".json"
    
    output_xyz_file = nome + ".xyz"

    # with open(propeties_file, 'w', newline='') as csvfile:
    #     fieldnames = molecule_variables.keys()
    #     writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

    #     writer.writeheader()
    #     writer.writerow(molecule_variables)
    variables = {}
    HOMO = wfn.epsilon_a_subset("AO", "ALL").np[wfn.nalpha()-1]
    LUMO = wfn.epsilon_a_subset("AO", "ALL").np[wfn.nalpha()]
    variables["HOMO"] = HOMO
    variables["LUMO"] = LUMO
    variables["GAP"] = LUMO - HOMO
    variables["SCF TOTAL ENERGY"] = wfn.variables("SCF TOTAL ENERGY")["SCF TOTAL ENERGY"]

    compvars = [ "XX", "XY", "XZ", "YY", "YZ", "ZZ" ]
    for comp in compvars:
        pvar    = "DIPOLE POLARIZABILITY " + comp
        variables[pvar] = psi4.variable(pvar)
    wfnvars = wfn.variables("DIPOLE")
    qvars = [ "X", "Y", "Z" ]
    dip = wfnvars["DIPOLE"]
    for i in range(3):
        variables[f"DIPOLE {qvars[i]}"] = dip[i]
    quad = wfnvars["QUADRUPOLE"]
    qindex = 0
    for i in range(3):
        for j in range(i,3):
            variables[f"QUADRUPOLE {compvars[qindex]}"] = quad[i][j]
            qindex += 1
    qindex = 0
    
    with open(propeties_file,'w') as f:
        json.dump(variables,f)

    return molecule

def convertxyz(m, nome):
    N = 0
    for i in range(m.natom()):
        N += 1
    text = '%d\n' % (N)
    text += '%s\n' % (nome)
    
    for i in range(m.natom()):
        x = m.x(i) * constants.bohr2angstroms
        y = m.y(i) * constants.bohr2angstroms
        z = m.z(i) * constants.bohr2angstroms
        if m.Z(i):
            text += ' %-2s %10.5f %10.5f %10.5f\n' % (m.symbol(i), x, y, z)
    
    with open(nome, 'w') as f:
        f.write(text)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('-i',"--input_file", help="Path to the geometry file .out or .xyz")
    parser.add_argument('-b,',"--basis", help="Basis set")
    parser.add_argument('-m',"--metodo", help="Method to optimize the geometry")
    parser.add_argument('-t',"--threads", help="Number of threads")
    parser.add_argument('-o',"--output_dir", help="Output directory")
    parser.add_argument('-n',"--nome", help="Output file name")
    parser.add_argument('-opt',"--optimize", action="store_true", help="Optimize the geometry")
    args = parser.parse_args()
    # try: 
    m = runpsi4(args.input_file, args.basis, args.metodo, args.threads, args.nome, args.output_dir, args.optimize)
    convertxyz(m, args.nome + ".xyz")
    # except:
    #     print(f"Erro na molecula {args.nome}")
