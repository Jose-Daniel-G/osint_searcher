# OSINT Intelligence Tool - Guía Completa

## 📋 Descripción
Herramienta profesional para recopilación de información de fuentes abiertas (OSINT).

## 🚀 Instalación

### 1. Instalar dependencias:
```bash
pip install -r requirements.txt
```

### 2. Verificar instalación:
```bash
python osint_tool.py
```

## 💻 Uso

### Modo Interactivo (Recomendado para principiantes):
```bash
python osint_tool.py
```

### Modo Línea de Comandos:

#### Analizar número de teléfono:
```bash
python osint_tool.py -p +34641404962
```

#### Buscar username:
```bash
python osint_tool.py -u michi_el_
```

#### Búsqueda completa (número + usernames):
```bash
python osint_tool.py -f +34641404962 michi_el_,michii_ell
```

## 📊 Funcionalidades

### 1. Análisis de Números Telefónicos
- ✅ Validación del número
- ✅ Identificación de país y operador
- ✅ Tipo de línea (móvil/fijo)
- ✅ Zona horaria
- ✅ Formatos internacionales

### 2. Búsqueda de Usernames
- ✅ Verifica presencia en 12+ plataformas
- ✅ Instagram, TikTok, Twitter, GitHub, Reddit, etc.
- ✅ Genera URLs de búsqueda automatizadas

### 3. Generación de URLs
- ✅ Google Dorks avanzados
- ✅ Búsquedas en redes sociales
- ✅ Búsquedas de reputación
- ✅ Sitios especializados

### 4. Reportes
- ✅ Exportación en formato JSON
- ✅ Timestamp y metadata
- ✅ Resultados organizados por categoría

## 📁 Estructura de archivos

```
osint_tool.py          - Script principal
web_searcher.py        - Módulo de búsqueda web
requirements.txt       - Dependencias Python
README.md              - Esta guía
osint_report_*.json    - Reportes generados
```

## 🔍 Ejemplos de Uso

### Ejemplo 1: Investigación de número telefónico
```bash
python osint_tool.py -p +34641404962
```
**Output:**
- Información del operador
- País y zona horaria
- URLs de búsqueda en redes sociales
- Reporte JSON guardado

### Ejemplo 2: Investigación de username
```bash
python osint_tool.py -u michi_el_
```
**Output:**
- Verificación en 12+ plataformas
- URLs encontradas
- Google Dorks generados
- Reporte JSON guardado

### Ejemplo 3: Investigación completa
```bash
python osint_tool.py -f +34641404962 michi_el_,michii_ell
```
**Output:**
- Todo lo anterior combinado
- Análisis completo
- Reporte consolidado

## 📖 Módulos Adicionales

### web_searcher.py
Módulo independiente para búsquedas web:

```python
from web_searcher import WebSearcher

searcher = WebSearcher()

# Buscar número
phone_urls = searcher.search_phone_number("+34641404962")

# Buscar username
username_urls = searcher.search_username("michi_el_")

# Google Dorks avanzados
dorks = searcher.advanced_dorks("target")
```

## 🎨 Características del Output

- **Colores:** Output colorizado para mejor legibilidad
- **Secciones:** Información organizada en secciones claras
- **Progreso:** Indicadores de progreso en tiempo real
- **Reportes:** Exportación automática en JSON

## ⚠️ Consideraciones Éticas y Legales

- ✅ Usar solo para propósitos legítimos
- ✅ Respetar la privacidad de las personas
- ✅ Cumplir con las leyes locales
- ✅ No usar para acoso o stalking
- ✅ Información de fuentes públicas únicamente

## 🛠️ Solución de Problemas

### Error: "No module named 'colorama'"
```bash
pip install colorama
```

### Error: "No module named 'phonenumbers'"
```bash
pip install phonenumbers
```

### Error: "Connection timeout"
- Verifica tu conexión a internet
- Algunos sitios pueden bloquear requests automatizados
- Usa un VPN si es necesario

## 📈 Mejoras Futuras

- [ ] Integración con APIs de redes sociales
- [ ] Búsqueda inversa de imágenes automatizada
- [ ] Análisis de metadata de imágenes
- [ ] Integración con Shodan
- [ ] Generación de reportes en PDF
- [ ] Interfaz gráfica (GUI)
- [ ] Base de datos para histórico
- [ ] Análisis de sentimiento

## 🤝 Contribuciones

Este es un proyecto de código abierto. Las contribuciones son bienvenidas.

## 📝 Licencia

Uso educativo y de investigación. Usar responsablemente.

## 📞 Soporte

Para preguntas o problemas, crear un issue en el repositorio.

---

**Última actualización:** 2026-01-31
**Versión:** 2.0
**Autor:** OSINT Research Team
