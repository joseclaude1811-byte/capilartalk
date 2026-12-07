# Ficha del proyecto: CapilarTalk

**Qué es:** web de divulgación en español sobre salud capilar, para monetizar con Google AdSense.
**Creada:** 7 de diciembre de 2026. **Titular:** Jose Arenas Mesa (mismos datos legales que Sintaxis Capital).

## Dónde está cada cosa
| Qué | Dónde |
|---|---|
| Código y contenido | GitHub: `joseclaude1811-byte/capilartalk` |
| Alojamiento | GitHub Pages, rama `main`, carpeta `/docs` |
| Dirección provisional | https://joseclaude1811-byte.github.io/capilartalk/ |
| Vista previa en Claude | Artifact "CapilarTalk" |
| Instrucciones para Claude | `CLAUDE.md` en este repositorio |

## Contenido automático
- Tarea programada **"CapilarTalk: nuevo artículo"**: lunes y jueves (hora de Madrid). Escribe un artículo siguiendo `CLAUDE.md`, lo publica y avisa con el enlace.

## Pendiente
1. Dominio (p. ej. capilartalk.com): comprarlo, apuntar DNS a GitHub Pages, crear `docs/CNAME` y cambiar `DOMAIN` en `build/build.py`.
2. Llegar a unos 20–30 artículos y solicitar Google AdSense.
3. Con el ID de editor (ca-pub-…): ponerlo en `ADSENSE_CLIENT` de `build/build.py`, regenerar y publicar (actualiza anuncios y ads.txt).
4. Activar en AdSense el mensaje de consentimiento de Google ("Privacidad y mensajes") para la UE, Reino Unido y Suiza.
5. Dar de alta la web en Google Search Console y enviar `sitemap.xml`.
