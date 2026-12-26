# Ficha del proyecto: CapilarTalk

**Qué es:** web de divulgación en español sobre salud capilar, para monetizar con Google AdSense.
**Creada:** 7 de diciembre de 2026. **Titular:** Jose Arenas Mesa (mismos datos legales que Sintaxis Capital).

## Dónde está cada cosa
| Qué | Dónde |
|---|---|
| Código y contenido | GitHub: `joseclaude1811-byte/capilartalk` |
| Alojamiento | GitHub Pages, rama `main`, carpeta `/docs` |
| Dominio | capilartalk.es, comprado en **Arsys** (archivo `docs/CNAME`, lo genera build.py) |
| Vista previa en Claude | Artifact "CapilarTalk" |
| Instrucciones para Claude | `CLAUDE.md` en este repositorio |

## Contenido automático
- Tarea programada **"CapilarTalk: nuevo artículo"**: lunes y jueves (hora de Madrid). Escribe un artículo siguiendo `CLAUDE.md` y lo deja en un pull request. Jose lo revisa y lo publica al fusionar (decidido el 26/12/2026).

## Pendiente
1. Dominio capilartalk.es: en Arsys poner "Gestión libre" y DNS: 4 registros A `@` a 185.199.108.153, .109.153, .110.153 y .111.153; CNAME `www` a joseclaude1811-byte.github.io. En GitHub Pages, dominio personalizado capilartalk.es y, cuando la comprobación salga en verde, marcar *Enforce HTTPS*.
2. 24 artículos publicados el 7/12/2026: listo para solicitar AdSense en cuanto capilartalk.es funcione con HTTPS.
3. ID de editor ca-pub-6836663577380326 puesto el 7/12/2026 (código en el head de todas las páginas y ads.txt). Para bloques manuales, crear un bloque en AdSense y poner su ID en `AD_SLOT`.
4. Activar en AdSense el mensaje de consentimiento de Google ("Privacidad y mensajes") para la UE, Reino Unido y Suiza.
5. Dar de alta la web en Google Search Console y enviar `sitemap.xml`.
6. AdSense rechazó la web por "Contenido de poco valor" (aviso recibido el 26/12/2026). Respuesta: 24 artículos ampliados, fuentes en todos, página `metodologia.html`, calculadora en el artículo de efluvio y correcciones de datos. Falta que Jose vuelva a pedir la revisión.
