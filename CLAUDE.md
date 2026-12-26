# CapilarTalk — instrucciones para Claude

Web estática de divulgación sobre salud capilar (cuidados, problemas del cuero cabelludo, remedios caseros con su nivel de evidencia), en español de España, monetizada con Google AdSense. Se publica con GitHub Pages desde la carpeta `docs/` de la rama `main`. Titular: Jose Arenas Mesa.

## Estructura
- `build/articles.py`: lista `ARTICLES`, un diccionario por artículo. **Es la única fuente de los artículos.**
- `build/build.py`: genera todo `docs/` (portada, artículos, listado, páginas legales, sitemap, robots.txt, ads.txt). Contiene la configuración: `DOMAIN`, `ADSENSE_CLIENT`, datos del titular.
- `build/home_body.html`, `build/home_data.json` y `build/home.js`: contenido, fichas (problemas, remedios, nutrientes, mitos) y script de la portada. Las fichas se escriben en el HTML al generar.
- `docs/assets/style.css` y `docs/assets/main.js`: se editan a mano; el generador no los toca.
- Nunca edites a mano los `.html` de `docs/`: se sobrescriben al generar.

## Cómo añadir un artículo nuevo
1. Lee los títulos y slugs de `build/articles.py` y elige un tema que no repita ninguno.
2. Añade un diccionario **al principio** de `ARTICLES` (los primeros salen en la portada) con estas claves:
   - `slug`: minúsculas, sin tildes, palabras separadas por guiones, único.
   - `title`: titular claro y honesto, sin promesas milagrosas ni clickbait.
   - `short`: nombre corto para las migas de pan (2–4 palabras).
   - `desc`: una o dos frases (máx. ~160 caracteres), sirve de meta descripción.
   - `cat`: una de: Problemas, Cuidados, Remedios, Alimentación.
   - `date`: fecha de publicación `AAAA-MM-DD` (hoy, hora de Madrid).
   - `updated` (opcional): fecha de revisión `AAAA-MM-DD`. Ponla solo si el contenido ha cambiado de verdad, nunca para que parezca reciente.
   - `sources` (obligatorio): lista de `("descripción en español", "https://…")` con las fuentes que has abierto y comprobado. Entre 2 y 6. Sin ella, `build.py` se detiene.
   - `body`: HTML con `<p>`, `<h2>`, `<h3>`, `<ul>/<ol><li>`, `<strong>`, `<em>` y enlaces internos `<a href="slug.html">` a otros artículos existentes. Los `<h2>` generan el índice y los huecos de anuncio automáticamente; usa entre 4 y 7.
3. Ejecuta `python3 build/build.py` y comprueba que no hay errores.
4. Comprueba que todos los enlaces internos apuntan a archivos que existen en `docs/`.
5. Revisión final antes de publicar: relee el artículo entero, vuelve a abrir cada fuente y confirma que respalda cada cifra y cada afirmación de salud. Quita lo que no puedas confirmar y todo párrafo que valdría para cualquier otra web. Si después de eso el artículo no aporta nada propio, no lo publiques.
6. Haz commit (`Nuevo artículo: <título>`) y push a `main`. `build.py` se detiene si un artículo nuevo tiene menos de 800 palabras, menos de 2 fuentes o un enlace interno roto: corrige la causa, no el control.

## Normas editoriales (obligatorias)
- Entre 800 y 1.200 palabras, original, útil y con estructura clara: introducción que enganche, 4–7 secciones con `<h2>`, y una sección final "Cuándo consultar" o equivalente cuando el tema sea de salud.
- Es contenido de salud: busca en la web y comprueba cada dato en fuentes fiables (sociedades de dermatología, revisiones científicas, organismos sanitarios). Si no puedes comprobar un dato, no lo pongas.
- Cuando cites un estudio, di su tamaño y limitaciones con honestidad. Clasifica los remedios por evidencia: buena, moderada o limitada.
- Antes de escribir, di en una frase qué aporta este artículo que no den ya los demás resultados (una tabla para decidir, un dato español o europeo, un error habitual corregido, una herramienta). Si no aporta nada, elige otro tema o mejora un artículo existente. No alargues para llegar al mínimo de palabras.
- Escala de evidencia (la misma que en `metodologia.html`): buena = varios ensayos en personas o uso médico establecido; moderada = al menos un ensayo controlado; limitada = estudios muy pequeños, sin placebo o solo de laboratorio.
- Comprueba la normativa europea de los ingredientes: muchas guías son de EE. UU. Ejemplo: la piritiona de zinc está prohibida en cosméticos en la UE desde el 1/3/2022.
- No atribuyas los textos a un equipo, médico o experto que no exista. Si corriges un error importante, anótalo en `metodologia.html` (en `build.py`).
- Nunca prometas curas, no recomiendes medicamentos con receta ni dosis, y recuerda acudir al dermatólogo cuando proceda. No inventes citas, testimonios, estudios ni cifras.
- Nada de contenido que AdSense prohíbe o restringe (afirmaciones sanitarias engañosas, contenido para adultos, etc.).
- Tono cercano y claro, tuteando al lector, sin jerga sin explicar.
- No reproduzcas textos de otras webs: escribe siempre con tus propias palabras.
- Temas evergreen preferentemente (problemas, cuidados por tipo de pelo, ingredientes, mitos, remedios, alimentación, hábitos), con alguno de temporada (sol y cloro en verano, frío en invierno, caída otoñal).
