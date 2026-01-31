#!/usr/bin/env python3
"""
OSINT Intelligence Gathering Tool - Versión Simplificada
Compatible con Python 3.7+
"""

import os
import sys
import json
import webbrowser
from datetime import datetime
from urllib.parse import quote

# Intentar importar librerías opcionales
try:
    from colorama import Fore, Style, init
    init(autoreset=True)
    COLORS = True
except ImportError:
    COLORS = False
    # Colores dummy si no está colorama
    class DummyColor:
        def __getattr__(self, name):
            return ""
    Fore = Style = DummyColor()

try:
    import phonenumbers
    from phonenumbers import geocoder, carrier, timezone
    PHONENUMBERS = True
except ImportError:
    PHONENUMBERS = False

class OSINTTool:
    def __init__(self):
        self.results = {
            'timestamp': datetime.now().isoformat(),
            'phone_info': {},
            'usernames': [],
            'social_media': {},
            'search_urls': []
        }
        
    def print_banner(self):
        """Imprime el banner de la herramienta"""
        if COLORS:
            banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║              {Fore.YELLOW}OSINT Intelligence Tool v2.1{Fore.CYAN}                  ║
║          {Fore.WHITE}Open Source Intelligence Gathering{Fore.CYAN}                 ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
            """
        else:
            banner = """
================================================================
              OSINT Intelligence Tool v2.1
          Open Source Intelligence Gathering
================================================================
            """
        print(banner)
    
    def print_section(self, title):
        """Imprime un separador de sección"""
        print(f"\n{'='*60}")
        print(f"[*] {title}")
        print(f"{'='*60}\n")
    
    def analyze_phone(self, phone_number):
        """Analiza información del número telefónico"""
        self.print_section("ANÁLISIS DE NÚMERO TELEFÓNICO")
        
        if not PHONENUMBERS:
            print("[INFO] Módulo phonenumbers no disponible")
            print("       Instalalo con: pip install phonenumbers")
            print("\nInformación básica:")
            print(f"Número: {phone_number}")
            
            # Información básica sin librería
            clean = phone_number.replace('+', '').replace(' ', '').replace('-', '')
            if clean.startswith('34'):
                print(f"País: España (ES)")
                print(f"Prefijo: +34")
            
            self.results['phone_info'] = {
                'number': phone_number,
                'basic_only': True
            }
            return True
        
        try:
            parsed = phonenumbers.parse(phone_number)
            
            # Información básica
            info = {
                'number': phone_number,
                'valid': phonenumbers.is_valid_number(parsed),
                'country': geocoder.description_for_number(parsed, "es"),
                'carrier': carrier.name_for_number(parsed, "es"),
                'timezones': timezone.time_zones_for_number(parsed),
                'number_type': self._get_number_type(phonenumbers.number_type(parsed)),
                'international': phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL),
                'national': phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.NATIONAL),
                'e164': phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164)
            }
            
            self.results['phone_info'] = info
            
            # Mostrar información
            print(f"Número: {info['number']}")
            print(f"Válido: {'SÍ' if info['valid'] else 'NO'}")
            print(f"País: {info['country']}")
            print(f"Operador: {info['carrier']}")
            print(f"Tipo: {info['number_type']}")
            print(f"Zona Horaria: {', '.join(info['timezones'])}")
            print(f"Formato Internacional: {info['international']}")
            print(f"Formato Nacional: {info['national']}")
            
            return True
            
        except Exception as e:
            print(f"[ERROR] No se pudo analizar el número: {str(e)}")
            return False
    
    def _get_number_type(self, num_type):
        """Convierte el tipo de número a texto legible"""
        types = {
            0: "Fijo",
            1: "Móvil",
            2: "Fijo o Móvil",
            3: "Número gratuito",
            4: "Número premium",
            5: "Coste compartido",
            6: "VoIP",
            7: "Número personal",
            -1: "Desconocido"
        }
        return types.get(num_type, "Desconocido")
    
    def generate_search_urls(self, phone_number, usernames=[]):
        """Genera URLs de búsqueda automatizadas"""
        self.print_section("GENERANDO URLs DE BÚSQUEDA")
        
        # Limpiar número para búsquedas
        clean_number = phone_number.replace('+', '').replace(' ', '').replace('-', '')
        
        searches = {
            'Redes Sociales': [
                f"https://www.google.com/search?q=site:facebook.com+{clean_number}",
                f"https://www.google.com/search?q=site:instagram.com+{clean_number}",
                f"https://www.google.com/search?q=site:twitter.com+{clean_number}",
                f"https://www.google.com/search?q=site:linkedin.com+{clean_number}",
                f"https://www.google.com/search?q=site:tiktok.com+{clean_number}",
                f"https://www.google.com/search?q=site:telegram.org+{clean_number}",
                f"https://www.google.com/search?q=site:livejasmin.com+{clean_number}",# JDGO
            ],
            'Búsqueda General': [
                f'https://www.google.com/search?q="{phone_number}"',
                f'https://www.google.com/search?q="{clean_number}"',
                f'https://www.bing.com/search?q="{clean_number}"',
                f'https://duckduckgo.com/?q="{clean_number}"',
            ],
            'Reputación': [
                f"https://www.google.com/search?q={clean_number}+spam",
                f"https://www.google.com/search?q={clean_number}+scam",
                f"https://www.google.com/search?q={clean_number}+estafa",
            ],
            'Plataformas de Verificación': [
                f"https://www.truecaller.com/search/es/{clean_number}",
                f"https://sync.me/search/?number={clean_number}",
            ]
        }
        
        # Agregar búsquedas de usernames
        if usernames:
            searches['Usernames'] = []
            for username in usernames:
                searches['Usernames'].extend([
                    f'https://www.google.com/search?q="{username}"',
                    f"https://www.instagram.com/{username}",
                    f"https://www.tiktok.com/@{username}",
                    f"https://twitter.com/{username}",
                    f"https://github.com/{username}",
                ])
        
        # Mostrar y guardar URLs
        for category, urls in searches.items():
            print(f"\n[{category}]")
            for url in urls:
                print(f"  → {url}")
                self.results['search_urls'].append({'category': category, 'url': url})
        
        return searches
    
    def check_username_direct(self, username):
        """Genera URLs directas para verificar usernames"""
        self.print_section(f"URLs DIRECTAS PARA USERNAME: {username}")
        
        platforms = {
            'Instagram': f'https://www.instagram.com/{username}',
            'TikTok': f'https://www.tiktok.com/@{username}',
            'Twitter/X': f'https://twitter.com/{username}',
            'GitHub': f'https://github.com/{username}',
            'Reddit': f'https://www.reddit.com/user/{username}',
            'Telegram': f'https://t.me/{username}',
            'YouTube': f'https://www.youtube.com/@{username}',
            'Twitch': f'https://www.twitch.tv/{username}',
            'Pinterest': f'https://www.pinterest.com/{username}',
            'Medium': f'https://medium.com/@{username}',
            'Tumblr': f'https://{username}.tumblr.com',
            'LinkedIn': f'https://www.linkedin.com/in/{username}',
            f'{Fore.RED}!!! LIVEJASMIN{Style.RESET_ALL}': f'https://www.livejasmin.com/en/free/chat/{username}?languageChange=1',
            f'{Fore.GREEN}!!! Rabbitscams{Style.RESET_ALL}': f'https://www.rabbitscams.sex/live-sex/girls/cam/{username}',
            
        }
        
        print("\nAbre estos enlaces en tu navegador para verificar:")
        for platform, url in platforms.items():
            print(f"  {platform}: {url}")
            self.results['social_media'][username] = self.results['social_media'].get(username, {})
            self.results['social_media'][username][platform] = url
        
        return platforms
    
    def reverse_image_search_urls(self):
        """Genera URLs para búsqueda inversa de imágenes"""
        self.print_section("URLs PARA BÚSQUEDA INVERSA DE IMÁGENES")
        
        print("Sube la foto de perfil a estos sitios:")
        print("  Google Images: https://images.google.com")
        print("  TinEye: https://tineye.com")
        print("  Yandex Images: https://yandex.com/images")
        print("  Bing Images: https://www.bing.com/images")
    
    def generate_google_dorks(self, target, phone_number=None, real_name=None):
        """Genera Google Dorks eliminando comas y usando OR correctamente"""
        self.print_section("GOOGLE DORKS AVANZADOS")
        
        # 1. Creamos una lista limpia. 
        # Forzamos str() y strip() para que no quede rastro de comas del input
        raw_terms = []
        for item in [phone_number, real_name, target]:
            if item and str(item).lower() != "none":
                # Si por alguna razón el dato trae una coma (error de arrastre), la quitamos
                clean_item = str(item).replace(',', ' OR ').strip()
                if clean_item:
                    raw_terms.append(clean_item)

        if not raw_terms:
            print(f"{Fore.RED}[!] No hay datos suficientes para generar el Dork.")
            return

        # 2. Envolvemos cada término en sus PROPIAS comillas
        # Esto transforma [Paula, Sara] en ["Paula", "Sara"]
        quoted_terms = [f'"{term}"' for term in raw_terms]
        
        # 3. UNIMOS CON ' OR ' (Esto es lo que reemplaza las comas)
        # El método .join() solo pone el OR EN MEDIO de los elementos
        query_string = " OR ".join(quoted_terms)
        
        # 4. Construcción final del Dork para LiveJasmin
        complex_dork = f"({query_string}) site:livejasmin.com"
        
        # 5. Codificación para URL de Google
        encoded_query = quote(complex_dork)
        url = f"https://www.google.com/search?q={encoded_query}"
        
        print(f"Dork procesado correctamente:")
        print(f"  → {Fore.WHITE}{complex_dork}")
        print(f"    {Fore.CYAN}{url}\n")

    def open_searches_browser(self, searches):
        """Abre las búsquedas en el navegador"""
        print("\n¿Deseas abrir las búsquedas en el navegador? (s/n): ", end='')
        response = input().lower()
        
        if response == 's':
            print("\nAbriendo búsquedas...")
            count = 0
            max_opens = 10  # Límite para no abrir demasiadas pestañas
            
            for category, urls in searches.items():
                if count >= max_opens:
                    print(f"\n[INFO] Se han abierto {max_opens} pestañas.")
                    print("       Las demás URLs están en el reporte.")
                    break
                    
                for url in urls[:2]:  # Solo primeras 2 de cada categoría
                    webbrowser.open(url)
                    count += 1
                    if count >= max_opens:
                        break
    
    def save_report(self, filename=None):
        """Guarda el reporte en JSON dentro de una carpeta dedicada"""
        # 1. Definir el nombre de la carpeta
        folder_name = "reports"
        
        # 2. Crear la carpeta si no existe
        if not os.path.exists(folder_name):
            os.makedirs(folder_name)
            print(f"[INFO] Carpeta '{folder_name}' creada.")

        # 3. Generar el nombre del archivo si es None
        if filename is None:
            filename = f"osint_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        # 4. Unir la carpeta con el nombre del archivo para crear la ruta completa
        filepath = os.path.join(folder_name, filename)
        
        # 5. Guardar el archivo en la ruta especificada
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, indent=4, ensure_ascii=False)
        
        print(f"\n[✓] Reporte guardado en: {filepath}")
        return filepath
    
    def interactive_menu(self):
        """Menú interactivo principal"""
        self.print_banner()
        
        print("Selecciona el tipo de búsqueda:")
        print("1. Análisis de Número Telefónico")
        print("2. Búsqueda de Username")
        print("3. Búsqueda Completa (Número + Usernames)")
        print("4. Generar Google Dorks")
        print("5. Salir")
        
        choice = input("\nOpción: ")
        
        if choice == '1':
            phone = input("Ingresa el número (formato: +34641404962): ")
            self.analyze_phone(phone)
            searches = self.generate_search_urls(phone)
            self.open_searches_browser(searches)
            self.save_report()
            
        elif choice == '2':
            username = input("Ingresa el username: ")
            self.check_username_direct(username)
            self.generate_google_dorks(username)
            self.save_report()
            
        elif choice == '3':
            phone = input("Ingresa el número: ")
            usernames_input = input("Ingresa usernames separados por coma: ")
            usernames = [u.strip() for u in usernames_input.split(',')]
            
            self.analyze_phone(phone)
            searches = self.generate_search_urls(phone, usernames)
            
            for username in usernames:
                self.check_username_direct(username)
            
            self.reverse_image_search_urls()
            self.open_searches_browser(searches)
            self.save_report()
            
        elif choice == '4':
            print(f"\n{Fore.GREEN}Ingresa los datos separados por comas (Ej: +57320, Sara, Paula):")
            data = input("Datos: ")
            
            # ESTA ES LA CLAVE: Cortar el texto donde haya comas
            parts = [p.strip() for p in data.split(',')]
            
            # Extraer variables (si el usuario no pone 3, el resto será None)
            p_input = parts[0] if len(parts) > 0 else None
            n_input = parts[1] if len(parts) > 1 else None
            u_input = parts[2] if len(parts) > 2 else None
            
            # Ahora enviamos 3 cosas separadas, no una sola cadena con comas
            self.generate_google_dorks(target=u_input, phone_number=p_input, real_name=n_input)
 
            
        elif choice == '5':
            print("Saliendo...")
            sys.exit(0)
        
        else:
            print("[ERROR] Opción inválida")

    
    def interactive_menu(self):
        """Menú interactivo principal"""
        self.print_banner()
        
        print("Selecciona el tipo de búsqueda:")
        print("1. Análisis de Número Telefónico")
        print("2. Búsqueda de Username")
        print("3. Búsqueda Completa (Número + Usernames)")
        print("4. Generar Google Dorks")
        print("5. Salir")
        
        choice = input("\nOpción: ")
        
        if choice == '1':
            phone = input("Ingresa el número (formato: +34641404962): ")
            self.analyze_phone(phone)
            searches = self.generate_search_urls(phone)
            self.open_searches_browser(searches)
            self.save_report()
            
        elif choice == '2':
            username = input("Ingresa el username: ")
            self.check_username_direct(username)
            self.generate_google_dorks(username)
            self.save_report()
            
        elif choice == '3':
            phone = input("Ingresa el número: ")
            usernames_input = input("Ingresa usernames separados por coma: ")
            usernames = [u.strip() for u in usernames_input.split(',')]
            
            self.analyze_phone(phone)
            searches = self.generate_search_urls(phone, usernames)
            
            for username in usernames:
                self.check_username_direct(username)
            
            self.reverse_image_search_urls()
            self.open_searches_browser(searches)
            self.save_report()
            
        elif choice == '4':
            target = input("Ingresa el objetivo (número, nombre, username): ")
            self.generate_google_dorks(target)
            
        elif choice == '5':
            print("Saliendo...")
            sys.exit(0)
        
        else:
            print("[ERROR] Opción inválida")

def main():
    tool = OSINTTool()
    
    # Si hay argumentos de línea de comandos
    if len(sys.argv) > 1:
        if sys.argv[1] == '-p' and len(sys.argv) > 2:
            # Modo número de teléfono
            phone = sys.argv[2]
            tool.print_banner()
            tool.analyze_phone(phone)
            tool.generate_search_urls(phone)
            tool.save_report()
            
        elif sys.argv[1] == '-u' and len(sys.argv) > 2:
            # Modo username
            username = sys.argv[2]
            tool.print_banner()
            tool.check_username_direct(username)
            tool.generate_google_dorks(username)
            tool.save_report()
            
        elif sys.argv[1] == '-f' and len(sys.argv) > 2:
            # Modo completo
            phone = sys.argv[2]
            usernames = sys.argv[3].split(',') if len(sys.argv) > 3 else []
            tool.print_banner()
            tool.analyze_phone(phone)
            tool.generate_search_urls(phone, usernames)
            for username in usernames:
                tool.check_username_direct(username)
            tool.reverse_image_search_urls()
            tool.save_report()
        else:
            print("Uso:")
            print("  python osint_tool.py -p +34641404962")
            print("  python osint_tool.py -u username")
            print("  python osint_tool.py -f +34641404962 username1,username2")
            print("  python osint_tool.py  (modo interactivo)")
    else:
        # Modo interactivo
        tool.interactive_menu()

if __name__ == "__main__":
    main()
