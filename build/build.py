#!/usr/bin/env python3
"""Genera la web estática de CapilarTalk en ../docs (GitHub Pages).
Uso: python3 build/build.py
Antes de publicar: rellena DOMAIN y ADSENSE_CLIENT (ca-pub-...) cuando los tengas."""
import json, re, html, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "docs")
sys.path.insert(0, HERE)
from articles import ARTICLES

SITE = "CapilarTalk"
DOMAIN = "https://capilartalk.es"
ADSENSE_CLIENT = "ca-pub-6836663577380326"
AD_SLOT = ""  # ID de un bloque de anuncio manual (AdSense > Anuncios > Por bloque). Vacío = solo anuncios automáticos
CONTACT_EMAIL = "joseclaude1811@gmail.com"
OWNER = "Jose Arenas Mesa"
NIF = "76740033G"
ADDRESS = "Calle Cristóbal Colón 14, 18101 Granada (España)"
UPDATED = "7 de diciembre de 2026"
MESES = ["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"]

def fecha(iso):
    y, m, d = map(int, iso.split("-"))
    return f"{d} de {MESES[m-1]} de {y}"

def esc(s): return html.escape(s, quote=True)

def slugify(t):
    t = t.lower()
    for a, b in zip("áéíóúüñ¿?¡!", "aeiouun    "): t = t.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")

LOGO = '<svg width="30" height="30" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="16" fill="#2f6f4f"/><path d="M8 40h48" stroke="#f4cdbd" stroke-width="3" stroke-linecap="round" opacity=".6"/><ellipse cx="30" cy="48" rx="7" ry="6" fill="#f4cdbd"/><path d="M30 46V24c0-6 3-11 9-14" stroke="#f4e7e0" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M39 22c5-6 12-5 13-4-1 6-7 9-13 4z" fill="#a8dcbc"/></svg>'

def head(title, desc, path, ld=None, og_type="website", noindex=False):
    url = f"{DOMAIN}/{path}" if path != "index.html" else f"{DOMAIN}/"
    full = title if title.startswith(SITE) else f"{title} | {SITE}"
    ads = ""
    if ADSENSE_CLIENT:
        ads = f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>\n<meta name="google-adsense-account" content="{ADSENSE_CLIENT}">'
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{esc(desc)}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="{SITE}">
<meta property="og:locale" content="es_ES">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2f6f4f">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<meta property="og:image" content="{DOMAIN}/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@500;700&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
{ads}
{lds}
</head>
<body>
<a class="skip" href="#main">Saltar al contenido</a>
<nav class="top" aria-label="Principal"><div class="wrap">
  <a class="logo" href="index.html">{LOGO}<b>Capilar<span>Talk</span></b></a>
  <div class="links">
    <a href="articulos.html">Artículos</a><a href="index.html#remedios">Remedios</a><a href="index.html#rutina">Tu rutina</a><a href="sobre-nosotros.html">Sobre nosotros</a><a href="contacto.html">Contacto</a>
  </div>
</div></nav>
<main id="main">
"""

FOOT = f"""</main>
<footer class="band"><div class="wrap">
  <div class="about"><a class="logo" href="index.html" style="color:var(--ink)"><b>Capilar<span>Talk</span></b></a><p class="muted" style="margin-top:10px">Divulgación sobre salud capilar: cuidados, problemas comunes y remedios explicados con honestidad sobre lo que funciona.</p></div>
  <div><h2 class="fh">Contenido</h2><ul><li><a href="articulos.html">Todos los artículos</a></li><li><a href="index.html#remedios">Remedios caseros</a></li><li><a href="index.html#rutina">Generador de rutina</a></li><li><a href="sobre-nosotros.html">Sobre nosotros</a></li><li><a href="metodologia.html">Cómo trabajamos</a></li><li><a href="contacto.html">Contacto</a></li></ul></div>
  <div><h2 class="fh">Legal</h2><ul><li><a href="aviso-legal.html">Aviso legal</a></li><li><a href="privacidad.html">Política de privacidad</a></li><li><a href="cookies.html">Política de cookies</a></li><li><button type="button" class="linkbtn" id="cookieprefs">Configurar cookies</button></li></ul></div>
</div>
<p class="legal">© 2026 CapilarTalk. Contenido con fines informativos y educativos. No constituye consejo médico, diagnóstico ni tratamiento; ante cualquier duda sobre tu salud capilar consulta con un médico o dermatólogo.</p>
</footer>
<script src="assets/main.js"></script>
"""

def ad(name):
    if ADSENSE_CLIENT and AD_SLOT:
        return f'<div class="ad"><span>Publicidad</span><ins class="adsbygoogle" style="display:block" data-ad-client="{ADSENSE_CLIENT}" data-ad-slot="{AD_SLOT}" data-ad-format="auto" data-full-width-responsive="true"></ins><script>(adsbygoogle=window.adsbygoogle||[]).push({{}});</script></div>'
    return ''  # sin ID de AdSense no se muestra ningún hueco (evita recuadros vacíos en la revisión)

ORG = {"@type": "Organization", "name": SITE, "url": DOMAIN + "/", "logo": DOMAIN + "/assets/icon-512.png"}
DISCLAIMER = '<div class="notice" role="note"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="currentColor" opacity=".15"/><path d="M12 6v8M12 17.5v.5" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"/></svg><p><strong>Aviso:</strong> este contenido es divulgativo y no sustituye la valoración de un médico o dermatólogo. Si tienes una caída brusca, calvas, dolor o picor intenso, consulta con un profesional.</p></div>'

def words(h): return len(re.sub(r"<[^>]+>", " ", h).split())

def fechas(a):
    """Fecha de publicación y, si el contenido ha cambiado de verdad, la de revisión (clave opcional `updated`)."""
    t = f'Publicado el <time datetime="{a["date"]}">{fecha(a["date"])}</time>'
    u = a.get("updated")
    return t + (f' · Ampliado y revisado el <time datetime="{u}">{fecha(u)}</time>' if u and u != a["date"] else "")

def fuentes(a):
    if not a.get("sources"): sys.exit(f'Falta "sources" en el artículo {a["slug"]}')
    lis = "".join(f'<li><a href="{esc(u)}" rel="noopener">{esc(t)}</a></li>' for t, u in a["sources"])
    return f'<section class="sources"><h2>Fuentes</h2><ul>{lis}</ul><p class="small muted">Cómo elegimos las fuentes y valoramos la evidencia: <a href="metodologia.html">nuestra metodología</a>. ¿Ves un error? <a href="contacto.html">Escríbenos</a>.</p></section>'

def card(a):
    return f'<a class="acard" href="{a["slug"]}.html"><span class="cat">{esc(a["cat"])}</span><h3>{esc(a["title"])}</h3><p>{esc(a["desc"])}</p><span class="rt">{max(3, round(words(a["body"])/200))} min de lectura</span></a>'

def write(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f: f.write(content)

# ---------- control de calidad de los artículos nuevos ----------
slugs = [a["slug"] for a in ARTICLES]
fallos = [f"slug repetido: {s}" for s in set(slugs) if slugs.count(s) > 1]
for a in ARTICLES:
    for h in re.findall(r'href="([^":#]+)\.html', a["body"]):
        if h not in slugs + ["index", "articulos", "sobre-nosotros", "metodologia", "contacto"]: fallos.append(f'{a["slug"]}: enlace interno roto a {h}.html')
    if a["date"] > "2026-12-26":
        if words(a["body"]) < 800: fallos.append(f'{a["slug"]}: {words(a["body"])} palabras (mínimo 800, sin relleno)')
        if len(a.get("sources", [])) < 2: fallos.append(f'{a["slug"]}: necesita al menos 2 fuentes comprobadas')
if fallos: sys.exit("No se genera la web:\n- " + "\n- ".join(fallos))

# ---------- artículos ----------
for i, a in enumerate(ARTICLES):
    body = a["body"]
    toc = []
    def addid(m):
        t = re.sub(r"<[^>]+>", "", m.group(1)); sid = slugify(t); toc.append((sid, t))
        return f'<h2 id="{sid}">{m.group(1)}</h2>'
    body = re.sub(r"<h2>(.*?)</h2>", addid, body)
    # anuncio tras la introducción y otro a mitad del artículo
    parts = body.split('<h2 id=')
    mid = len(parts) // 2 + 1
    body = parts[0] + ad("tras la introducción") + "".join(('<h2 id=' + p) if j != mid else (ad("mitad del artículo") + '<h2 id=' + p) for j, p in enumerate(parts[1:], 1))
    rel = [x for x in ARTICLES if x is not a][:]
    rel = (rel[i:] + rel[:i])[:3]
    mins = max(3, round(words(a["body"]) / 200))
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"], "datePublished": a["date"], "dateModified": a.get("updated", a["date"]), "inLanguage": "es", "author": ORG, "publisher": ORG, "mainEntityOfPage": f'{DOMAIN}/{a["slug"]}.html'},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Inicio", "item": DOMAIN + "/"},
              {"@type": "ListItem", "position": 2, "name": "Artículos", "item": DOMAIN + "/articulos.html"},
              {"@type": "ListItem", "position": 3, "name": a["short"]}]}]
    tochtml = "".join(f'<li><a href="#{s}">{esc(t)}</a></li>' for s, t in toc)
    page = head(a["title"], a["desc"], a["slug"] + ".html", ld, "article") + f"""
<article class="band art"><div class="wrap artgrid">
  <div class="artmain">
    <nav class="crumbs" aria-label="Migas de pan"><a href="index.html">Inicio</a> › <a href="articulos.html">Artículos</a> › <span>{esc(a["short"])}</span></nav>
    <span class="cat">{esc(a["cat"])}</span>
    <h1>{esc(a["title"])}</h1>
    <p class="meta">Por <a href="metodologia.html">CapilarTalk</a> · {fechas(a)} · {mins} min de lectura</p>
    <p class="lead">{esc(a["desc"])}</p>
    <div class="prose">{body}</div>
    {fuentes(a)}
    {DISCLAIMER}
    {ad("final del artículo")}
  </div>
  <aside class="side">
    <div class="toc"><h2 class="fh">En este artículo</h2><ol>{tochtml}</ol></div>
    {ad("lateral")}
  </aside>
</div></article>
<section class="band" style="background:var(--skin2)"><div class="wrap">
  <h2>Sigue leyendo</h2>
  <div class="cards">{"".join(card(r) for r in rel)}</div>
</div></section>
""" + FOOT + "</body>\n</html>\n"
    write(a["slug"] + ".html", page)

# ---------- listado ----------
cats = sorted({a["cat"] for a in ARTICLES})
listing = head("Artículos sobre salud capilar", "Todas las guías de CapilarTalk sobre caída del cabello, caspa, cuero cabelludo graso o seco, remedios caseros y alimentación para el pelo.", "articulos.html",
    [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Artículos sobre salud capilar", "url": DOMAIN + "/articulos.html", "inLanguage": "es"}]) + f"""
<section class="band hero"><div class="wrap">
  <nav class="crumbs" aria-label="Migas de pan"><a href="index.html">Inicio</a> › <span>Artículos</span></nav>
  <h1>Artículos sobre salud capilar</h1>
  <p class="lead" style="color:var(--cocoa)">Guías completas sobre los problemas más comunes del pelo y el cuero cabelludo, con la evidencia que hay detrás de cada consejo.</p>
</div></section>
<section class="band"><div class="wrap">
""" + "".join(f'<h2 class="cathead">{esc(c)}</h2><div class="cards">' + "".join(card(a) for a in ARTICLES if a["cat"] == c) + "</div>" + (ad("entre categorías") if k == 0 else "") for k, c in enumerate(cats)) + """
</div></section>
""" + FOOT + "</body>\n</html>\n"
write("articulos.html", listing)

# ---------- portada ----------
home = open(os.path.join(HERE, "home_body.html"), encoding="utf-8").read()
DATA = json.load(open(os.path.join(HERE, "home_data.json"), encoding="utf-8"))
GUIA = {"caida": "caida-del-cabello-causas", "caspa": "caspa-dermatitis-seborreica", "graso": "cuero-cabelludo-graso", "seco": "cuero-cabelludo-seco", "rotura": "puntas-abiertas-pelo-quebradizo", "picor": "cuero-cabelludo-seco"}
NOMBRE = {p["id"]: p["n"] for p in DATA["problemas"]}
EVID = ["", "Limitada", "Moderada", "Buena"]
def prob(p):
    return f'<article class="prob" id="p-{p["id"]}"><div class="ico"><svg width="34" height="34" viewBox="0 0 48 48" aria-hidden="true"><path d="{p["ico"]}" stroke="#4a2a1f" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div><h3>{esc(p["n"])}</h3><dl><div><dt>Cómo se nota</dt><dd>{esc(p["s"])}</dd></div><div><dt>Causas habituales</dt><dd>{esc(p["c"])}</dd></div><div><dt>Qué ayuda</dt><dd>{esc(p["a"])}</dd></div></dl><div class="doc"><b>Consulta si:</b> {esc(p["d"])}</div><a class="more" href="{GUIA[p["id"]]}.html">Leer la guía completa</a></article>'
def rem(r):
    dots = "".join(f'<i class="{"on" if i <= r["e"] else ""}"></i>' for i in (1, 2, 3))
    src = f'<a href="{esc(r["url"])}" rel="noopener">{esc(r["f"])}</a>' if r.get("url") else esc(r["f"])
    tags = "".join(f'<span class="tag">{esc(NOMBRE[x])}</span>' for x in r["p"])
    return f'<article class="rem" data-p="{" ".join(r["p"])}"><div class="top"><h3>{esc(r["n"])}</h3><span class="ev" aria-label="Evidencia {EVID[r["e"]].lower()}">{dots} {EVID[r["e"]]}</span></div><div class="tags">{tags}</div><p style="margin:0">{esc(r["u"])}</p><div class="care"><b>Precaución:</b> {esc(r["k"])}</div><div class="src">{src}</div></article>'
for k, v in {
    "probchips": "".join(f'<a class="chip" style="display:inline-flex;align-items:center;text-decoration:none" href="#p-{p["id"]}">{esc(p["n"])}</a>' for p in DATA["problemas"]),
    "probs": "".join(map(prob, DATA["problemas"])),
    "remchips": '<button class="chip" type="button" data-f="all" aria-pressed="true">Todos</button>' + "".join(f'<button class="chip" type="button" data-f="{p["id"]}" aria-pressed="false">{esc(p["n"])}</button>' for p in DATA["problemas"]),
    "rems": "".join(map(rem, DATA["remedios"])),
    "food": "".join(f'<div class="nut"><h3>{esc(n)}</h3><p>{esc(t)}</p></div>' for n, t in DATA["nutrientes"]),
    "myths": "".join(f'<div class="myth"><span class="verdict {"v-r" if v else "v-m"}">{"Realidad" if v else "Mito"}</span><h3>{esc(n)}</h3><p>{esc(t)}</p></div>' for v, n, t in DATA["mitos"]),
}.items():
    home = home.replace("{{" + k + "}}", v)
home_js = open(os.path.join(HERE, "home.js"), encoding="utf-8").read()
latest = f"""
<section class="band" id="articulos"><div class="wrap">
  <div class="sechead"><h2>Guías para cuidar tu pelo</h2><p class="muted">Artículos completos sobre cada problema, con lo que dice la evidencia. <a href="articulos.html">Ver todos los artículos</a>.</p></div>
  <div class="cards">{"".join(card(a) for a in ARTICLES[:6])}</div>
</div></section>
<div class="wrap" style="padding-inline:max(5vw,16px)">{ad("portada, tras las guías")}</div>
"""
home = home.replace("</div></header>", "</div></header>" + latest, 1)
home = home.replace('<section class="band" id="rutina">', '<div class="wrap" style="padding-inline:max(5vw,16px)">' + ad("portada, tras los remedios") + '</div>\n<section class="band" id="rutina">', 1)
home = home.replace("<header class=\"hero band\" id=\"inicio\">", "<section class=\"hero band\" id=\"inicio\">").replace("</div></header>", "</div></section>")
faq = re.findall(r"<summary>(.*?)</summary><p>(.*?)</p>", home)
ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": DOMAIN + "/", "inLanguage": "es"},
      {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": html.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(r)}} for q, r in faq]}]
write("index.html", head("CapilarTalk: salud capilar, remedios y cuidados del pelo", "Salud capilar explicada con claridad: caída del cabello, caspa, cuero cabelludo graso o seco, remedios caseros con su nivel de evidencia y rutinas para cada tipo de pelo.", "index.html", ld)
      + home + FOOT + "<script>" + home_js + "</script>\n</body>\n</html>\n")

# ---------- páginas institucionales ----------
def simple(path, title, desc, inner, noindex=False):
    write(path, head(title, desc, path, [{"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": f"{DOMAIN}/{path}", "inLanguage": "es"}], noindex=noindex)
          + f'<section class="band hero"><div class="wrap"><nav class="crumbs" aria-label="Migas de pan"><a href="index.html">Inicio</a> › <span>{esc(title)}</span></nav><h1>{esc(title)}</h1></div></section>\n<section class="band"><div class="wrap legalpage prose">{inner}</div></section>\n'
          + FOOT + "</body>\n</html>\n")

F = lambda t: f'<mark class="fill">{t}</mark>'
NOTE = '<p class="fillnote">Los campos resaltados deben completarse con los datos reales del titular antes de publicar la web y de solicitar AdSense.</p>'

simple("sobre-nosotros.html", "Sobre nosotros", "Quiénes somos en CapilarTalk, cómo elaboramos los artículos y nuestra política editorial.", f"""
<p class="lead">CapilarTalk es un proyecto divulgativo independiente sobre salud capilar, creado por {OWNER} en 2026.</p>
<h2>Por qué existe CapilarTalk</h2>
<p>En internet abundan los consejos sobre el pelo, pero pocos explican cuánta ciencia hay detrás de cada uno. Nuestro objetivo es ofrecer información clara y útil sobre el cuidado del cabello y del cuero cabelludo, diferenciando lo que tiene respaldo científico de lo que es tradición o moda, y recordando siempre cuándo conviene acudir a un profesional.</p>
<h2>Quién está detrás</h2>
<p>{OWNER} es el titular y responsable de la web. CapilarTalk no es una clínica ni una publicación médica: los artículos no los firma ni los revisa un médico. Por eso enlazamos las fuentes al final de cada uno, para que puedas comprobar lo que decimos.</p>
<h2>Cómo elaboramos el contenido</h2>
<p>Explicamos paso a paso cómo elegimos las fuentes, cómo clasificamos los remedios, para qué usamos inteligencia artificial y cómo corregimos errores en la página <a href="metodologia.html">Cómo trabajamos</a>.</p>
<h2>Lo que no hacemos</h2>
<ul>
<li>No diagnosticamos ni recomendamos tratamientos personalizados.</li>
<li>No vendemos productos. Si algún día publicamos contenido patrocinado, lo señalaremos con claridad.</li>
<li>Los anuncios que ves en la web los gestiona Google y no influyen en lo que escribimos.</li>
</ul>
<h2>Aviso de salud</h2>
<p>La información de CapilarTalk es general y educativa. No sustituye la consulta con un médico o dermatólogo, que es quien puede valorar tu caso concreto.</p>
<h2>Contacto</h2>
<p>¿Has visto un error o quieres proponernos un tema? Escríbenos desde la página de <a href="contacto.html">contacto</a>.</p>
""")

simple("metodologia.html", "Cómo trabajamos", "Cómo elige CapilarTalk sus fuentes, clasifica la evidencia de los remedios, usa la inteligencia artificial y corrige errores.", f"""
<p class="lead">Escribimos sobre salud sin ser médicos. Estas son las reglas que seguimos y también nuestros límites.</p>
<h2>De dónde sale la información</h2>
<ul>
<li>Revisiones y ensayos publicados en revistas científicas, normalmente a través de PubMed.</li>
<li>Organismos sanitarios y reguladores, como la AEMPS, la Comisión Europea, la FDA o los CDC.</li>
<li>Sociedades médicas, como la Academia Americana de Dermatología o la Asociación Española de Pediatría.</li>
</ul>
<p>Cada artículo termina con sus fuentes enlazadas. Muchas están en inglés. No usamos como prueba testimonios, publicaciones de redes sociales ni páginas de marcas.</p>
<h2>Cómo clasificamos los remedios</h2>
<div class="scroll"><table class="stack"><thead><tr><th>Nivel</th><th>Qué exigimos</th><th>Ejemplo</th></tr></thead><tbody>
<tr><td><strong>Buena</strong></td><td>Varios ensayos en personas o uso médico establecido</td><td>Champú con ketoconazol para la caspa</td></tr>
<tr><td><strong>Moderada</strong></td><td>Al menos un ensayo controlado con resultado positivo</td><td>Champú con árbol de té para la caspa</td></tr>
<tr><td><strong>Limitada</strong></td><td>Estudios muy pequeños, sin placebo o solo de laboratorio</td><td>Aceite de romero para la caída</td></tr>
</tbody></table></div>
<p>El nivel indica cuánto se sabe, no cuánto funciona. Un remedio con evidencia limitada puede acabar siendo útil o no servir de nada.</p>
<h2>Inteligencia artificial</h2>
<p>Usamos herramientas de inteligencia artificial para buscar fuentes, redactar los textos y programar la web. Pueden equivocarse, y por eso enlazamos los estudios. No inventamos testimonios, autores ni credenciales.</p>
<h2>Correcciones y actualizaciones</h2>
<p>Si encuentras un error, escríbenos a {CONTACT_EMAIL} con el enlace del artículo. Solo cambiamos la fecha de revisión cuando el contenido cambia de verdad.</p>
<p><strong>26 de diciembre de 2026.</strong> Ampliamos 24 artículos y añadimos fuentes a todos. Estas son las correcciones más importantes:</p>
<ul>
<li>Retiramos la piritiona de zinc de los consejos sobre caspa, porque está prohibida en cosméticos en la Unión Europea desde 2022.</li>
<li>El aceite de coco pasa de evidencia moderada a limitada: solo se ha probado en mechones de laboratorio.</li>
<li>Dejamos de recomendar mezclas caseras con aceite de árbol de té y añadimos el límite europeo del 2 % en champús.</li>
<li>Matizamos el estudio sobre el secador, los datos de caída posparto y la frecuencia de la psoriasis en el cuero cabelludo.</li>
</ul>
<h2>Publicidad</h2>
<p>La web se financia o se financiará con anuncios de Google. Los anunciantes no eligen los temas ni ven los artículos antes de publicarse.</p>
<h2>Lo que no podemos hacer</h2>
<p>No diagnosticamos, no valoramos fotos y no recomendamos tratamientos personales. Si algo te preocupa, consulta con tu médico o dermatólogo.</p>
""")

simple("contacto.html", "Contacto", "Contacta con CapilarTalk para dudas, sugerencias de temas o correcciones.", f"""
<p class="lead">¿Tienes una sugerencia, has encontrado un error o quieres colaborar? Este es el sitio.</p>
<p>No podemos responder consultas médicas personales ni valorar fotos de tu cuero cabelludo; para eso, acude a un dermatólogo.</p>
<p class="panel" style="font-size:19px">Escríbenos a <a href="mailto:{CONTACT_EMAIL}"><strong>{CONTACT_EMAIL}</strong></a> y te responderemos lo antes posible.</p>
<p>Si quieres proponer una colaboración o citar alguno de nuestros artículos, usa la misma dirección indicando "Colaboración" en el asunto.</p>
""")

simple("aviso-legal.html", "Aviso legal", "Aviso legal e información del titular de CapilarTalk conforme a la LSSI-CE.", f"""
<p>Última actualización: {UPDATED}.</p>
<h2>1. Datos identificativos</h2>
<p>En cumplimiento del artículo 10 de la Ley 34/2002, de Servicios de la Sociedad de la Información y de Comercio Electrónico (LSSI-CE), se informa de los datos del titular de este sitio web:</p>
<ul>
<li>Titular: {OWNER}</li>
<li>NIF/CIF: {NIF}</li>
<li>Domicilio: {ADDRESS}</li>
<li>Correo electrónico: {CONTACT_EMAIL}</li>
<li>Sitio web: {DOMAIN.replace("https://", "")}</li>
</ul>
<h2>2. Objeto</h2>
<p>CapilarTalk es un sitio web de carácter divulgativo sobre salud y cuidado capilar. El acceso es gratuito y no requiere registro.</p>
<h2>3. Condiciones de uso</h2>
<p>El usuario se compromete a hacer un uso adecuado de los contenidos y a no emplearlos para actividades ilícitas o contrarias a la buena fe. El titular podrá modificar en cualquier momento la presentación, configuración y contenidos del sitio.</p>
<h2>4. Contenido de carácter sanitario</h2>
<p>La información publicada tiene fines exclusivamente informativos y educativos. No constituye consejo médico, diagnóstico ni tratamiento, y no sustituye la consulta con un profesional sanitario. El titular no se responsabiliza de las decisiones tomadas a partir de la información del sitio.</p>
<h2>5. Propiedad intelectual</h2>
<p>Los textos, ilustraciones, diseño y código de CapilarTalk son titularidad de {OWNER} o se usan con licencia. Queda prohibida su reproducción total o parcial sin autorización, salvo citas breves con enlace a la fuente.</p>
<h2>6. Enlaces y publicidad</h2>
<p>El sitio puede contener enlaces a webs de terceros y anuncios servidos por Google AdSense. El titular no controla ni se responsabiliza del contenido de esos sitios o anuncios.</p>
<h2>7. Protección de datos y cookies</h2>
<p>Consulta la <a href="privacidad.html">política de privacidad</a> y la <a href="cookies.html">política de cookies</a>.</p>
<h2>8. Legislación aplicable</h2>
<p>Este aviso legal se rige por la legislación española. Para cualquier controversia, las partes se someten a los juzgados y tribunales que correspondan conforme a la normativa aplicable.</p>
""")

simple("privacidad.html", "Política de privacidad", "Cómo trata CapilarTalk tus datos personales conforme al RGPD y la LOPDGDD.", f"""
<p>Última actualización: {UPDATED}.</p>
<h2>1. Responsable del tratamiento</h2>
<ul><li>Responsable: {OWNER}</li><li>NIF/CIF: {NIF}</li><li>Domicilio: {ADDRESS}</li><li>Correo electrónico: {CONTACT_EMAIL}</li></ul>
<h2>2. Qué datos tratamos y para qué</h2>
<ul>
<li><strong>Contacto por correo:</strong> tu dirección de correo y tu mensaje, solo para responderte. Base legal: tu consentimiento.</li>
<li><strong>Publicidad:</strong> Google, como proveedor de publicidad, y sus socios pueden usar cookies e identificadores para mostrar anuncios, personalizados o no según tu elección, y medir su rendimiento. Base legal: tu consentimiento, recogido mediante el banner de cookies.</li>
<li><strong>Datos técnicos:</strong> el servidor de alojamiento puede registrar la dirección IP y datos de navegación por seguridad. Base legal: interés legítimo.</li>
</ul>
<h2>3. Conservación</h2>
<p>Los datos de contacto se conservan el tiempo necesario para atender tu consulta y, como máximo, un año. </p>
<h2>4. Destinatarios</h2>
<p>No cedemos datos a terceros salvo obligación legal. Usamos proveedores que actúan como encargados del tratamiento: alojamiento web (GitHub Pages, de GitHub, Inc.), correo electrónico (Gmail, de Google) y Google Ireland Limited para la publicidad. Algunos pueden realizar transferencias internacionales amparadas en el Marco de Privacidad de Datos UE-EE. UU. o en cláusulas contractuales tipo.</p>
<p>Más información sobre cómo usa Google los datos: <a href="https://policies.google.com/technologies/partner-sites?hl=es" rel="noopener">policies.google.com/technologies/partner-sites</a>.</p>
<h2>5. Tus derechos</h2>
<p>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación del tratamiento y portabilidad escribiendo a {CONTACT_EMAIL}. Si consideras que no se han atendido correctamente, puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es" rel="noopener">www.aepd.es</a>).</p>
<h2>6. Menores</h2>
<p>CapilarTalk no está dirigido a menores de 14 años y no recogemos conscientemente sus datos.</p>
""")

simple("cookies.html", "Política de cookies", "Qué cookies utiliza CapilarTalk, incluidas las de Google AdSense, y cómo gestionarlas.", f"""
<p>Última actualización: {UPDATED}.</p>
<h2>¿Qué son las cookies?</h2>
<p>Son pequeños archivos que los sitios web guardan en tu navegador para recordar información sobre tu visita. Algunas son necesarias para que la web funcione y otras sirven para mostrar publicidad o medir audiencias.</p>
<h2>Cookies que utilizamos</h2>
<div class="scroll"><table class="stack">
<thead><tr><th>Cookie o tecnología</th><th>Titular</th><th>Finalidad</th><th>Duración</th></tr></thead>
<tbody>
<tr><td>FCCDCF, FCNEC</td><td>Google (gestor de consentimiento)</td><td>Guardar tus preferencias de cookies</td><td>Hasta 13 meses</td></tr>
<tr><td>__gads, __gpi, __eoi</td><td>Google AdSense</td><td>Mostrar anuncios, limitar su repetición y medir su rendimiento</td><td>Hasta 13 meses</td></tr>
<tr><td>IDE, DSID, test_cookie</td><td>Google (doubleclick.net)</td><td>Publicidad personalizada y medición, solo con tu consentimiento</td><td>Hasta 13 meses</td></tr>
</tbody></table></div>
<p>Google puede usar otras cookies e identificadores similares. Lista actualizada: <a href="https://business.safety.google/adscookies/" rel="noopener">business.safety.google/adscookies</a>.</p>
<h2>Consentimiento</h2>
<p>Al entrar por primera vez se muestra un mensaje de consentimiento gestionado por la plataforma certificada de Google, compatible con el Marco de Transparencia y Consentimiento (TCF) de IAB Europe. Puedes aceptar, rechazar o elegir por finalidades y proveedores. Si rechazas, podrás seguir leyendo la web y, en su caso, verás anuncios no personalizados.</p>
<h2>Cambiar tu elección</h2>
<p>Puedes modificar o retirar tu consentimiento en cualquier momento con el enlace <strong>Configurar cookies</strong> del pie de página, o borrando las cookies desde la configuración de tu navegador.</p>
""")

write("404.html", head("Página no encontrada", "La página que buscas no existe en CapilarTalk.", "404.html", noindex=True) + """
<section class="band hero"><div class="wrap"><h1>No encontramos esta página</h1><p class="lead" style="color:var(--cocoa)">Puede que se haya movido o que el enlace tenga un error.</p><p><a class="btn" style="display:inline-flex;align-items:center;text-decoration:none" href="index.html">Volver a la portada</a></p></div></section>
<section class="band"><div class="wrap"><h2>Quizá te interese</h2><div class="cards">""" + "".join(card(a) for a in ARTICLES[:3]) + "</div></div></section>\n" + FOOT + "</body>\n</html>\n")

# ---------- archivos SEO ----------
pages = ["index.html", "articulos.html"] + [a["slug"] + ".html" for a in ARTICLES] + ["sobre-nosotros.html", "metodologia.html", "contacto.html", "aviso-legal.html", "privacidad.html", "cookies.html"]
nuevo = max(a.get("updated", a["date"]) for a in ARTICLES)
lastmod = {a["slug"] + ".html": a.get("updated", a["date"]) for a in ARTICLES} | {"index.html": nuevo, "articulos.html": nuevo}
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f'  <url><loc>{DOMAIN}/{"" if p == "index.html" else p}</loc>{f"<lastmod>{lastmod[p]}</lastmod>" if p in lastmod else ""}</url>\n' for p in pages) + "</urlset>\n"
write("sitemap.xml", sm)
write("CNAME", DOMAIN.replace("https://", "") + "\n")
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
if ADSENSE_CLIENT:
    write("ads.txt", f"google.com, {ADSENSE_CLIENT.replace('ca-', '')}, DIRECT, f08c47fec0942fa0\n")
elif os.path.exists(os.path.join(OUT, "ads.txt")):
    os.remove(os.path.join(OUT, "ads.txt"))
print("OK:", len(pages), "páginas,", sum(words(a["body"]) for a in ARTICLES), "palabras en artículos")
