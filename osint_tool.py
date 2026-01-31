import os
import sys
import json
import webbrowser
from datetime import datetime
from urllib.parse import quote

# Configuración de Colores
try:
    from colorama import Fore, Style, init
    init(autoreset=True)
    COLORS = True
except ImportError:
    COLORS = False
    class DummyColor:
        def __getattr__(self, name): return ""
    Fore = Style = DummyColor()

try:
    import phonenumbers
    from phonenumbers import geocoder, carrier, timezone
    PHONENUMBERS = True
except ImportError:
    PHONENUMBERS = False

class OSINTToolPro:
    def __init__(self):
        self.results = {
            'timestamp': datetime.now().isoformat(),
            'target_info': {},
            'social_media': {},
            'search_urls': []
        }
        self.reports_dir = "reports"
        if not os.path.exists(self.reports_dir):
            os.makedirs(self.reports_dir)

    def print_banner(self):
        banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║ {Fore.YELLOW}        OSINT INTELLIGENCE TOOL PRO v3.0 {Fore.CYAN}                  ║
║ {Fore.WHITE}      Enhanced Search & Image Reverse Tracking{Fore.CYAN}              ║
╚══════════════════════════════════════════════════════════════╝"""
        print(banner)

    def analyze_phone(self, phone_number):
        print(f"\n{Fore.BLUE}[*] Analizando: {phone_number}")
        if not PHONENUMBERS:
            print(f"{Fore.RED}[!] Librería 'phonenumbers' no instalada.")
            return
        try:
            parsed = phonenumbers.parse(phone_number)
            info = {
                'valid': phonenumbers.is_valid_number(parsed),
                'country': geocoder.description_for_number(parsed, "es"),
                'carrier': carrier.name_for_number(parsed, "es"),
                'type': "Móvil" if phonenumbers.number_type(parsed) == 1 else "Fijo",
                'international': phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL)
            }
            self.results['target_info']['phone'] = info
            for k, v in info.items():
                print(f"  {Fore.GREEN}→ {k.capitalize()}: {v}")
        except: print(f"{Fore.RED}[!] Error al parsear número.")

    def check_username(self, username):
        print(f"\n{Fore.BLUE}[*] Buscando Perfiles para: {username}")
        # Prioridad alta con colores
        platforms = {
            'Instagram': f'https://www.instagram.com/{username}',
            'TikTok': f'https://www.tiktok.com/@{username}',
            f'{Fore.RED}LIVEJASMIN{Fore.WHITE}': f'https://www.livejasmin.com/en/free/chat/{username}',
            f'{Fore.RED}RABBITSCAMS{Fore.WHITE}': f'https://www.rabbitscams.sex/live-sex/girls/cam/{username}',
            'Twitter/X': f'https://twitter.com/{username}',
            'OnlyFans': f'https://onlyfans.com/{username}',
            'Reddit': f'https://www.reddit.com/user/{username}',
            'Telegram': f'https://t.me/{username}'
        }
        
        for name, url in platforms.items():
            print(f"  {Fore.WHITE}[+] {name}: {url}")
            self.results['social_media'][name] = url

    def reverse_image_search(self):
        """Lógica para búsqueda inversa"""
        print(f"\n{Fore.YELLOW}[!] Preparando Búsqueda Inversa de Imágenes")
        print(f"{Fore.WHITE}1. Google Images (Arrastra la imagen allí)")
        print(f"2. Yandex Images (Mejor para rostros)")
        print(f"3. FaceCheck.ID (Específico para perfiles sociales)")
        
        urls = [
            "https://images.google.com",
            "https://yandex.com/images",
            "https://facecheck.id"
        ]
        
        ans = input(f"\n{Fore.CYAN}¿Abrir navegadores para búsqueda de imagen? (s/n): ")
        if ans.lower() == 's':
            for url in urls: webbrowser.open(url)

    def google_dorks(self, target):
        print(f"\n{Fore.BLUE}[*] Generando Google Dorks Críticos")
        clean_target = target.replace('+', '').replace(' ', '')
        dorks = [
            f'site:livejasmin.com "{target}"',
            f'site:instagram.com "{target}"',
            f'"{target}" email OR contact OR "gmail.com"',
            f'"{clean_target}" scam OR spam OR estafa'
        ]
        for d in dorks:
            url = f"https://www.google.com/search?q={quote(d)}"
            print(f"  {Fore.YELLOW}Dork: {d}\n  {Fore.WHITE}URL: {url}\n")

    def save_report(self):
        filename = f"report_{datetime.now().strftime('%H%M%S')}.json"
        path = os.path.join(self.reports_dir, filename)
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, indent=4, ensure_ascii=False)
        print(f"\n{Fore.GREEN}[✓] REPORTE FINALIZADO: {path}")

    def menu(self):
        self.print_banner()
        print(f"{Fore.WHITE}1. Búsqueda por Teléfono")
        print(f"2. Búsqueda por Username")
        print(f"3. Búsqueda por Imagen (Facial/Inversa)")
        print(f"4. Búsqueda Full (Teléfono + User)")
        print(f"5. Salir")
        
        op = input(f"\n{Fore.CYAN}Seleccione opción: ")
        
        if op == '1':
            num = input("Número (+34...): ")
            self.analyze_phone(num)
            self.google_dorks(num)
        elif op == '2':
            user = input("Username: ")
            self.check_username(user)
            self.google_dorks(user)
        elif op == '3':
            self.reverse_image_search()
        elif op == '4':
            num = input("Número: ")
            user = input("Username: ")
            self.analyze_phone(num)
            self.check_username(user)
            self.google_dorks(user)
        
        if op in ['1', '2', '4']:
            self.save_report()

if __name__ == "__main__":
    tool = OSINTToolPro()
    tool.menu()