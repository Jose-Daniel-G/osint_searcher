#!/usr/bin/env python3
"""
Módulo de búsqueda web automatizada
Genera y ejecuta búsquedas en múltiples motores
"""

import webbrowser
import time
from urllib.parse import quote

class WebSearcher:
    def __init__(self):
        self.search_engines = {
            'google': 'https://www.google.com/search?q=',
            'bing': 'https://www.bing.com/search?q=',
            'duckduckgo': 'https://duckduckgo.com/?q=',
            'yandex': 'https://yandex.com/search/?text=',
        }
    
    def google_dork(self, query):
        """Ejecuta un Google Dork"""
        url = self.search_engines['google'] + quote(query)
        return url
    
    def search_social_media(self, identifier, platform='all'):
        """Busca en redes sociales específicas"""
        queries = {}
        
        if platform in ['all', 'facebook']:
            queries['Facebook'] = f'site:facebook.com "{identifier}"'
        
        if platform in ['all', 'instagram']:
            queries['Instagram'] = f'site:instagram.com "{identifier}"'
        
        if platform in ['all', 'twitter']:
            queries['Twitter'] = f'site:twitter.com "{identifier}"'
        
        if platform in ['all', 'linkedin']:
            queries['LinkedIn'] = f'site:linkedin.com "{identifier}"'
        
        if platform in ['all', 'tiktok']:
            queries['TikTok'] = f'site:tiktok.com "{identifier}"'
        
        urls = {}
        for name, query in queries.items():
            urls[name] = self.google_dork(query)
        
        return urls
    
    def search_phone_number(self, phone):
        """Búsquedas específicas para números de teléfono"""
        clean = phone.replace('+', '').replace(' ', '').replace('-', '')
        
        queries = {
            'General': f'"{phone}"',
            'Sin prefijo': f'"{clean}"',
            'Spam': f'{clean} spam OR scam',
            'WhatsApp': f'site:wa.me {clean}',
            'Telegram': f'site:t.me {clean}',
            'Pastebin': f'site:pastebin.com "{phone}"',
        }
        
        urls = {}
        for name, query in queries.items():
            urls[name] = self.google_dork(query)
        
        return urls
    
    def search_username(self, username):
        """Búsquedas específicas para usernames"""
        queries = {
            'General': f'"{username}"',
            'Perfiles': f'"{username}" profile OR about',
            'Contacto': f'"{username}" email OR contact',
            'GitHub': f'site:github.com "{username}"',
            'Reddit': f'site:reddit.com "{username}"',
            'Medium': f'site:medium.com "{username}"',
        }
        
        urls = {}
        for name, query in queries.items():
            urls[name] = self.google_dork(query)
        
        return urls
    
    def advanced_dorks(self, target):
        """Google Dorks avanzados"""
        dorks = {
            'Documentos PDF': f'"{target}" filetype:pdf',
            'Documentos Excel': f'"{target}" filetype:xlsx OR filetype:xls',
            'Documentos Word': f'"{target}" filetype:docx OR filetype:doc',
            'Presentaciones': f'"{target}" filetype:pptx OR filetype:ppt',
            'Bases de datos': f'"{target}" filetype:sql OR filetype:db',
            'Archivos de código': f'"{target}" filetype:py OR filetype:js OR filetype:php',
            'Imágenes': f'"{target}" filetype:jpg OR filetype:png',
            'Videos': f'"{target}" site:youtube.com OR site:vimeo.com',
        }
        
        urls = {}
        for name, dork in dorks.items():
            urls[name] = self.google_dork(dork)
        
        return urls
    
    def open_urls(self, urls, delay=2):
        """Abre URLs en el navegador con delay"""
        for name, url in urls.items():
            print(f"Abriendo: {name}")
            webbrowser.open(url)
            time.sleep(delay)
    
    def generate_report(self, target, phone=None, usernames=None):
        """Genera reporte completo de URLs de búsqueda"""
        report = {
            'target': target,
            'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
            'searches': {}
        }
        
        if phone:
            report['searches']['phone'] = self.search_phone_number(phone)
        
        if usernames:
            for username in usernames:
                report['searches'][f'username_{username}'] = self.search_username(username)
        
        report['searches']['advanced'] = self.advanced_dorks(target)
        
        return report

# Ejemplo de uso
if __name__ == "__main__":
    searcher = WebSearcher()
    
    # Ejemplo con número de teléfono
    phone_urls = searcher.search_phone_number("+34641404962")
    print("\n=== Búsquedas para número de teléfono ===")
    for name, url in phone_urls.items():
        print(f"{name}: {url}")
    
    # Ejemplo con username
    username_urls = searcher.search_username("michi_el_")
    print("\n=== Búsquedas para username ===")
    for name, url in username_urls.items():
        print(f"{name}: {url}")
