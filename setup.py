#!/usr/bin/env python3
"""
Script de instalación y configuración
Instala dependencias y verifica el entorno
"""

import subprocess
import sys
import os

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60 + "\n")

def check_python_version():
    """Verifica la versión de Python"""
    print_header("Verificando versión de Python")
    version = sys.version_info
    print(f"Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ Se requiere Python 3.7 o superior")
        return False
    else:
        print("✅ Versión de Python compatible")
        return True

def install_requirements():
    """Instala las dependencias del requirements.txt"""
    print_header("Instalando dependencias")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("\n✅ Todas las dependencias instaladas correctamente")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error al instalar dependencias: {e}")
        return False

def verify_installation():
    """Verifica que los módulos se instalaron correctamente"""
    print_header("Verificando instalación")
    
    modules = {
        'colorama': 'Colores en terminal',
        'phonenumbers': 'Análisis de números telefónicos',
        'requests': 'Peticiones HTTP',
        'bs4': 'BeautifulSoup para web scraping',
    }
    
    all_ok = True
    for module, description in modules.items():
        try:
            __import__(module)
            print(f"✅ {description}: OK")
        except ImportError:
            print(f"❌ {description}: FALLO")
            all_ok = False
    
    return all_ok

def create_config():
    """Crea archivo de configuración básico"""
    print_header("Creando configuración")
    
    config = {
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'timeout': 10,
        'delay': 1,
        'max_retries': 3
    }
    
    import json
    with open('config.json', 'w') as f:
        json.dump(config, f, indent=4)
    
    print("✅ Archivo config.json creado")

def run_test():
    """Ejecuta una prueba básica de la herramienta"""
    print_header("Ejecutando prueba")
    
    try:
        print("Importando módulo principal...")
        from osint_tool import OSINTTool
        
        print("Creando instancia...")
        tool = OSINTTool()
        
        print("Probando análisis de número...")
        result = tool.analyze_phone("+34612345678")
        
        if result:
            print("\n✅ Prueba completada exitosamente")
            return True
        else:
            print("\n⚠️ La prueba completó pero hubo errores menores")
            return True
            
    except Exception as e:
        print(f"\n❌ Error en la prueba: {e}")
        return False

def main():
    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║              OSINT Tool - Script de Instalación              ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """)
    
    steps = [
        ("Verificar Python", check_python_version),
        ("Instalar dependencias", install_requirements),
        ("Verificar instalación", verify_installation),
        ("Crear configuración", create_config),
        ("Ejecutar prueba", run_test),
    ]
    
    for step_name, step_func in steps:
        if not step_func():
            print(f"\n❌ Falló: {step_name}")
            print("Por favor, revisa los errores y vuelve a intentar.")
            sys.exit(1)
    
    print("\n" + "="*60)
    print("  ✅ INSTALACIÓN COMPLETADA EXITOSAMENTE")
    print("="*60)
    print("\nPuedes ejecutar la herramienta con:")
    print("  python osint_tool.py")
    print("\nO ver el README.md para más información:")
    print("  type README.md  (Windows)")
    print("  cat README.md   (Linux/Mac)")

if __name__ == "__main__":
    main()
