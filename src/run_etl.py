import sys
import subprocess

def run_script(script_name):
    print(f"Lancement de {script_name}")
    result = subprocess.run([sys.executable, script_name])
    if result.returncode != 0:
        raise Exception(f"Le script {script_name} a échoué")
    print(f"{script_name} terminé\n")

if __name__ == "__main__":
    run_script("src/extract.py")
    run_script("src/transform.py")
    run_script("src/load.py")
    print("Pipeline ETL complet terminé avec succès")
