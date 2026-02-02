import sys
import os
import shutil
from pathlib import Path

# Add project root para importar desde src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

def remove_empty_dirs(path: Path):
    """
    Borra archivos .DS_Store si son lo único dentro del folder.
    """
    if not os.path.isdir(path):
        return

    # Entrar a subcarpetas
    for f in os.listdir(path):
        fullpath = os.path.join(path, f)
        if os.path.isdir(fullpath):
            remove_empty_dirs(fullpath)

    # Revisar contenido
    files = os.listdir(path)
    
    # Si solo está .DS_Store, borrarlo
    if len(files) == 1 and files[0] == ".DS_Store":
        try:
            os.remove(os.path.join(path, ".DS_Store"))
            print(f"Removed .DS_Store from: {path}")
            files = [] # Ya quedó vacio
        except Exception as e:
            print(f"Error removing .DS_Store in {path}: {e}")

    # Borrar si está vacio
    if len(files) == 0:
        try:
            print(f"Removing empty directory: {path}")
            os.rmdir(path)
        except OSError as e:
            print(f"Error removing {path}: {e}")

def main():
    print("Starting Cleanup of Empty Directories...")
    base_dir = Path(__file__).resolve().parent.parent.parent
    data_dir = base_dir / "data"
    
    if data_dir.exists():
        remove_empty_dirs(data_dir)
        print("Cleanup Completed.")
    else:
        print(f"Directory {data_dir} does not exist.")

if __name__ == "__main__":
    main()
