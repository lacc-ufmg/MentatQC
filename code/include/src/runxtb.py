#! /usr/bin/env python3
import pandas as pd
from openbabel import pybel as pb
import os
import argparse
import subprocess
import glob

def runxtb(read_excel, read_smiles, colune_name, output, processors):
    if read_excel.endswith('.xlsx'):
        df = pd.read_excel(read_excel)
    elif read_excel.endswith('.csv'):
        df = pd.read_csv(read_excel)
    else:
        raise ValueError("Unsupported file format. Please provide an Excel or CSV file.")
    
    if not os.path.exists(output):
        os.makedirs(output)

    os.chdir(output)

    for i, row in df.iterrows():
        smiles = row[read_smiles]
        name = row[colune_name]
  
        mol = pb.readstring("smi", smiles)
        mol.addh()
        mol.localopt(forcefield='mmff94', steps=2000)

        nome_arquivo = f"{name}.xyz"
        k = mol.write("xyz", nome_arquivo, overwrite=True)

    
        # run_xtb = f'xtb {nome_arquivo} --opt --namespace {name}'
        # run_xtb += ' > ' + f"{name}.log"
        # os.system(run_xtb)
        command = [
            'xtb', nome_arquivo, '--opt', '--namespace', name, '-P', f'{processors}'
        ]
        
        try:
            with open(f"{name}.log", 'a') as log_file:
                print(f"Executando: {command}")

                # Executa o comando e captura a saída
                result = subprocess.run(command, stdout=log_file, stderr=subprocess.PIPE, text=True)

                # Se o comando falhar, escreve o erro no log
                if result.returncode != 0:
                    log_file.write(f"\nErro na execução {i}:\n{result.stderr}\n")
                    print(f"Erro na execução {i}: {result.stderr}")
                else:
                    print(f"Execução {i} concluída com sucesso.")
        
        except Exception as e:
            print(f"Ocorreu um erro ao executar para {i}: {e}")
            with open(f"{name}.log", 'a') as log_file:
                log_file.write(f"\nErro ao executar o subprocesso para {i}: {e}\n")
        
        os.remove(nome_arquivo)
        os.rename(f"{name}.xtbopt.xyz", nome_arquivo)

        files = os.listdir('.')

        print(f"Finished {name}")

    

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('-e',"--read_excel", help="Path to the Excel file")
    parser.add_argument('-s',"--read_smiles", help="Column name with the SMILES")
    parser.add_argument('-c',"--colune_name", help="Column name with the name of the compound")
    parser.add_argument('-o',"--output", help="Output directory")
    parser.add_argument('-p',"--processors", help="Number of processors")
    args = parser.parse_args()
    
    runxtb(args.read_excel, args.read_smiles, args.colune_name, args.output, int(args.processors)) 
