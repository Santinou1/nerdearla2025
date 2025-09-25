#!/usr/bin/env python3
import os
import sys

def rename_directories_with_spaces(path="."):
    """Renombra todos los directorios que contengan espacios, reemplazándolos por guiones bajos."""
    
    if not os.path.exists(path):
        print(f"Error: La ruta '{path}' no existe.")
        return
    
    renamed_count = 0
    
    for root, dirs, files in os.walk(path, topdown=False):
        for dir_name in dirs:
            if ' ' in dir_name:
                old_path = os.path.join(root, dir_name)
                new_name = dir_name.replace(' ', '_')
                new_path = os.path.join(root, new_name)
                
                try:
                    os.rename(old_path, new_path)
                    print(f"Renombrado: '{dir_name}' -> '{new_name}'")
                    renamed_count += 1
                except OSError as e:
                    print(f"Error al renombrar '{dir_name}': {e}")
    
    print(f"\nProceso completado. {renamed_count} directorios renombrados.")

if __name__ == "__main__":
    target_path = sys.argv[1] if len(sys.argv) > 1 else "."
    rename_directories_with_spaces(target_path)