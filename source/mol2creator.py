import argparse
import os
import subprocess
from openbabel import openbabel as ob

def read_charges(charges_file):
    if charges_file.endswith(('.charges', '.txt')):
        with open(charges_file, 'r') as f:
            charges = [float(line.strip()) for line in f if line.strip()]
        return charges
    else:
        raise ValueError("O arquivo de cargas deve ter a extensão .charges ou .txt")

def check_xyz_file(xyz_file):

    with open(xyz_file, 'r') as f:
        lines = f.readlines()
    
    new_lines = lines[:2]
    
    for line in lines[2:]:
        splited_line = line.split()
        splited_line[0] = splited_line[0].capitalize() 
    
        new_line = "{:<2} {:>12.5f} {:>12.5f} {:>12.5f}\n".format(
            splited_line[0],
            float(splited_line[1]),
            float(splited_line[2]),
            float(splited_line[3])
        )
        new_lines.append(new_line)
    with open(xyz_file, 'w') as f:
        f.writelines(new_lines)

    return xyz_file

def mol2creator(xyz_file):
    
    obConversion = ob.OBConversion()
    obConversion.SetInAndOutFormats("xyz", "mol2")

    mol = ob.OBMol()
    obConversion.ReadFile(mol, xyz_file)
    
    
   
    mol.AddHydrogens()
    mol.PerceiveBondOrders()
    mol.ConnectTheDots()


    charge_model = ob.OBChargeModel.FindType("gasteiger")
    if charge_model and charge_model.ComputeCharges(mol):
        print("Cargas parciais atribuídas com sucesso.")
    else:
        print("Falha ao atribuir cargas parciais.")
    


    mol2_file = xyz_file.replace('.xyz', '.mol2')
    obConversion.WriteFile(mol, mol2_file)
    

    return mol2_file

def replace_charges_in_mol2(mol2_file, charges):
    with open(mol2_file, 'r') as f:
        lines = f.readlines()

    new_lines = []
    atom_section = False
    atom_count = 0

    for line in lines:
        if "@<TRIPOS>ATOM" in line:
            atom_section = True
            new_lines.append(line)
            continue
        elif "@<TRIPOS>BOND" in line:
            atom_section = False
            new_lines.append(line)
            continue

        if atom_section:
            parts = line.split()
            if len(parts) >= 8 and atom_count < len(charges):
                # Garante que a carga está presente como o 9º campo
                while len(parts) < 9:
                    parts.append("")  # adiciona campo vazio se necessário
                parts[8] = f"{charges[atom_count]:.6f}"
                atom_count += 1
                # Reformatar a linha MOL2
                line = "{:>7} {:<8} {:>10.4f} {:>10.4f} {:>10.4f} {:<8} {:>3} {:<8} {:>10.4f}\n".format(
                    int(parts[0]), parts[1], float(parts[2]), float(parts[3]), float(parts[4]),
                    parts[5], int(parts[6]), parts[7], float(parts[8])
                )
        new_lines.append(line)

    with open(mol2_file, 'w') as f:
        f.writelines(new_lines)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Converter .xyz para .mol2 com cargas usando Open Babel")
    parser.add_argument("-x", "--xyz_file", help="Arquivo .xyz")
    parser.add_argument("-c", "--charges_file", help="Arquivo de cargas")
    args = parser.parse_args()
    
    check_xyz_file(args.xyz_file) 
    mol2_file = mol2creator(args.xyz_file)
    charges = read_charges(args.charges_file)
    replace_charges_in_mol2(mol2_file, charges)
    
    print(f"Cargas substituídas no arquivo MOL2: {mol2_file}")

