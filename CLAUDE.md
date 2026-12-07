# CapilarTalk — instrucciones para Claude

Web estática de divulgación sobre salud capilar (cuidados, problemas del cuero cabelludo, remedios caseros con su nivel de evidencia), en español de España, monetizada con Google AdSense. Se publica con GitHub Pages desde la carpeta `docs/` de la rama `main`. Titular: Jose Arenas Mesa.

## Estructura
- `build/articles.py`: lista `ARTICLES`, un diccionario por artículo. **Es la única fuente de los artículos.**
- `build/build.py`: genera todo `docs/` (portada, artículos, listado, páginas legales, sitemap, robots.txt, ads.txt). Contiene la configuración: `DOMAIN`, `ADSENSE_CLIENT`, datos del titular.
- `build/home_body.html` y `build/home.js`: contenido y script de la portada.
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
   - `body`: HTML con `<p>`, `<h2>`, `<h3>`, `<ul>/<ol><li>`, `<strong>`, `<em>` y enlaces internos `<a href="slug.html">` a otros artículos existentes. Los `<h2>` generan el índice y los huecos de anuncio automáticamente; usa entre 4 y 7.
3. Ejecuta `python3 build/build.py` y comprueba que no hay errores.
4. Comprueba que todos los enlaces internos apuntan a archivos que existen en `docs/`.
5. Haz commit (`Nuevo artículo: <título>`) y push a `main`.

## Normas editoriales (obligatorias)
- Entre 800 y 1.200 palabras, original, útil y con estructura clara: introducción que enganche, 4–7 secciones con `<h2>`, y una sección final "Cuándo consultar" o equivalente cuando el tema sea de salud.
- Es contenido de salud: busca en la web y comprueba cada dato en fuentes fiables (sociedades de dermatología, revisiones científicas, organismos sanitarios). Si no puedes comprobar un dato, no lo pongas.
- Cuando cites un estudio, di su tamaño y limitaciones con honestidad. Clasifica los remedios por evidencia: buena, moderada o limitada.
- Nunca prometas curas, no recomiendes medicamentos con receta ni dosis, y recuerda acudir al dermatólogo cuando proceda. No inventes citas, testimonios, estudios ni cifras.
- Nada de contenido que AdSense prohíbe o restringe (afirmaciones sanitarias engañosas, contenido para adultos, etc.).
- Tono cercano y claro, tuteando al lector, sin jerga sin explicar.
- No reproduzcas textos de otras webs: escribe siempre con tus propias palabras.
- Temas evergreen preferentemente (problemas, cuidados por tipo de pelo, ingredientes, mitos, remedios, alimentación, hábitos), con alguno de temporada (sol y cloro en verano, frío en invierno, caída otoñal).
