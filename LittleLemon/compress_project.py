#!/usr/bin/env python
"""
Script para comprimir el proyecto Little Lemon para envío.
"""
import os
import zipfile
import shutil
from pathlib import Path

def compress_project():
    """Comprimir el proyecto en un archivo ZIP"""
    project_dir = Path(".")
    zip_filename = "LittleLemon_Project.zip"
    
    # Archivos y carpetas a incluir
    include_items = [
        "LittleLemon/",
        "LittleLemonAPI/",
        "manage.py",
        "requirements.txt",
        "Pipfile",
        "setup_data.py",
        "test_api.py",
        "notes.txt",
        "README.md",
        "db.sqlite3"
    ]
    
    # Crear archivo ZIP
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for item in include_items:
            if os.path.exists(item):
                if os.path.isdir(item):
                    # Añadir directorio completo
                    for root, dirs, files in os.walk(item):
                        for file in files:
                            file_path = os.path.join(root, file)
                            arc_path = os.path.relpath(file_path, ".")
                            zipf.write(file_path, arc_path)
                else:
                    # Añadir archivo individual
                    zipf.write(item, item)
                print(f"✅ Añadido: {item}")
            else:
                print(f"⚠️  No encontrado: {item}")
    
    print(f"\n🎉 Proyecto comprimido exitosamente: {zip_filename}")
    print(f"📁 Tamaño del archivo: {os.path.getsize(zip_filename) / 1024 / 1024:.2f} MB")

if __name__ == "__main__":
    compress_project()
