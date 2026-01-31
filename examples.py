#!/usr/bin/env python3
"""
Ejemplos de uso avanzado del OSINT Tool
Casos de uso reales y scripts automatizados
"""

from osint_tool import OSINTTool
from web_searcher import WebSearcher
import json

def ejemplo_basico():
    """Ejemplo básico: análisis de número"""
    print("\n=== EJEMPLO 1: Análisis Básico de Número ===\n")
    
    tool = OSINTTool()
    phone = "+34641404962"
    
    # Analizar número
    tool.analyze_phone(phone)
    
    # Generar búsquedas
    tool.generate_search_urls(phone)
    
    # Guardar reporte
    tool.save_report("ejemplo1_reporte.json")

def ejemplo_username():
    """Ejemplo: búsqueda de username en múltiples plataformas"""
    print("\n=== EJEMPLO 2: Búsqueda de Username ===\n")
    
    tool = OSINTTool()
    username = "michi_el_"
    
    # Buscar en plataformas
    resultados = tool.search_username_platforms(username)
    
    # Generar dorks
    tool.generate_google_dorks(username)
    
    # Guardar reporte
    tool.save_report("ejemplo2_username.json")
    
    # Mostrar resumen
    print("\n=== RESUMEN ===")
    encontrados = [p for p, data in resultados.items() if data['status'] == 'found']
    print(f"Plataformas encontradas: {len(encontrados)}")
    for plataforma in encontrados:
        print(f"  ✓ {plataforma}")

def ejemplo_investigacion_completa():
    """Ejemplo: investigación completa con número y usernames"""
    print("\n=== EJEMPLO 3: Investigación Completa ===\n")
    
    tool = OSINTTool()
    
    # Datos del objetivo
    phone = "+34641404962"
    usernames = ["michi_el_", "michii_ell"]
    
    # 1. Analizar número
    print("PASO 1: Analizando número...")
    tool.analyze_phone(phone)
    
    # 2. Generar búsquedas del número
    print("\nPASO 2: Generando búsquedas del número...")
    tool.generate_search_urls(phone, usernames)
    
    # 3. Buscar cada username
    print("\nPASO 3: Buscando usernames...")
    for username in usernames:
        print(f"\n  → Buscando: {username}")
        tool.search_username_platforms(username)
    
    # 4. URLs de búsqueda inversa de imágenes
    print("\nPASO 4: URLs para búsqueda de imágenes...")
    tool.reverse_image_search_urls()
    
    # 5. Guardar reporte
    filename = tool.save_report("ejemplo3_completo.json")
    
    print(f"\n✅ Investigación completa guardada en: {filename}")

def ejemplo_busqueda_web():
    """Ejemplo: uso del módulo web_searcher"""
    print("\n=== EJEMPLO 4: Búsqueda Web Automatizada ===\n")
    
    searcher = WebSearcher()
    
    # Búsqueda de número
    print("Generando búsquedas para número...")
    phone_urls = searcher.search_phone_number("+34641404962")
    
    print("\nURLs generadas:")
    for nombre, url in phone_urls.items():
        print(f"  {nombre}: {url[:80]}...")
    
    # Búsqueda de username
    print("\n\nGenerando búsquedas para username...")
    username_urls = searcher.search_username("michi_el_")
    
    print("\nURLs generadas:")
    for nombre, url in username_urls.items():
        print(f"  {nombre}: {url[:80]}...")
    
    # Google Dorks avanzados
    print("\n\nGoogle Dorks avanzados...")
    dorks = searcher.advanced_dorks("michi_el_")
    
    print("\nDorks generados:")
    for nombre, url in dorks.items():
        print(f"  {nombre}: {url[:80]}...")

def ejemplo_reporte_personalizado():
    """Ejemplo: creación de reporte personalizado"""
    print("\n=== EJEMPLO 5: Reporte Personalizado ===\n")
    
    tool = OSINTTool()
    
    # Recopilar información
    phone = "+34641404962"
    usernames = ["michi_el_", "michii_ell"]
    
    tool.analyze_phone(phone)
    
    for username in usernames:
        tool.search_username_platforms(username)
    
    # Agregar notas personalizadas
    tool.results['notes'] = [
        "Cuenta activa en Telegram",
        "Username en TikTok: @michi_el_",
        "Username en Instagram: @michii_ell",
        "Requiere verificación manual de perfiles"
    ]
    
    # Agregar categorización
    tool.results['category'] = "webcam_model"
    tool.results['confidence'] = "high"
    
    # Guardar
    tool.save_report("ejemplo5_personalizado.json")

def ejemplo_busqueda_masiva():
    """Ejemplo: búsqueda masiva de múltiples objetivos"""
    print("\n=== EJEMPLO 6: Búsqueda Masiva ===\n")
    
    objetivos = [
        {"phone": "+34641404962", "usernames": ["michi_el_", "michii_ell"]},
        # Agregar más objetivos aquí
    ]
    
    resultados_totales = []
    
    for i, objetivo in enumerate(objetivos, 1):
        print(f"\n--- Procesando objetivo {i}/{len(objetivos)} ---")
        
        tool = OSINTTool()
        
        # Procesar
        if 'phone' in objetivo:
            tool.analyze_phone(objetivo['phone'])
        
        if 'usernames' in objetivo:
            for username in objetivo['usernames']:
                tool.search_username_platforms(username)
        
        # Guardar
        filename = f"objetivo_{i}_reporte.json"
        tool.save_report(filename)
        
        resultados_totales.append({
            'objetivo': i,
            'data': objetivo,
            'file': filename
        })
    
    # Guardar índice
    with open('index_busqueda_masiva.json', 'w') as f:
        json.dump(resultados_totales, f, indent=4)
    
    print(f"\n✅ Procesados {len(objetivos)} objetivos")
    print("Índice guardado en: index_busqueda_masiva.json")

def ejemplo_integracion_apis():
    """Ejemplo: integración con APIs externas (plantilla)"""
    print("\n=== EJEMPLO 7: Integración con APIs ===\n")
    
    # Este es un ejemplo de cómo integrar APIs externas
    # Necesitarás obtener tus propias API keys
    
    print("Ejemplo de integración con APIs:")
    print("  - Truecaller API (requiere API key)")
    print("  - Hunter.io (búsqueda de emails)")
    print("  - Have I Been Pwned (filtraciones)")
    print("  - Shodan (dispositivos IoT)")
    
    print("\nPara usar APIs:")
    print("1. Obtén tu API key del servicio")
    print("2. Agrégala a config.json")
    print("3. Implementa la función de integración")
    
    # Ejemplo de estructura
    api_config = {
        'truecaller': {'enabled': False, 'api_key': ''},
        'hunter': {'enabled': False, 'api_key': ''},
        'hibp': {'enabled': False, 'api_key': ''},
        'shodan': {'enabled': False, 'api_key': ''},
    }
    
    with open('api_config_template.json', 'w') as f:
        json.dump(api_config, f, indent=4)
    
    print("\nPlantilla guardada en: api_config_template.json")

def menu_ejemplos():
    """Menú para seleccionar ejemplos"""
    print("""
╔══════════════════════════════════════════════════════════════╗
║                 EJEMPLOS DE USO AVANZADO                     ║
╚══════════════════════════════════════════════════════════════╝

Selecciona un ejemplo:

1. Análisis Básico de Número
2. Búsqueda de Username
3. Investigación Completa (Número + Usernames)
4. Búsqueda Web Automatizada
5. Reporte Personalizado
6. Búsqueda Masiva (Múltiples objetivos)
7. Integración con APIs
8. Ejecutar todos los ejemplos
0. Salir
    """)
    
    ejemplos = {
        '1': ejemplo_basico,
        '2': ejemplo_username,
        '3': ejemplo_investigacion_completa,
        '4': ejemplo_busqueda_web,
        '5': ejemplo_reporte_personalizado,
        '6': ejemplo_busqueda_masiva,
        '7': ejemplo_integracion_apis,
    }
    
    opcion = input("\nOpción: ")
    
    if opcion == '0':
        print("Saliendo...")
        return
    elif opcion == '8':
        print("\n=== EJECUTANDO TODOS LOS EJEMPLOS ===\n")
        for func in ejemplos.values():
            func()
            input("\nPresiona Enter para continuar...")
    elif opcion in ejemplos:
        ejemplos[opcion]()
    else:
        print("Opción inválida")

if __name__ == "__main__":
    menu_ejemplos()
