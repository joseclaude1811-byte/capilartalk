"""Artículos de CapilarTalk. Cada cuerpo es HTML; los <h2> generan el índice automáticamente.
Para añadir un artículo: copia un bloque, cambia slug, título, descripción, fecha y cuerpo, y ejecuta build.py."""

ARTICLES = [
dict(
slug="caida-del-pelo-al-adelgazar",
title="Caída del pelo al adelgazar rápido: cuándo empieza, cuánto dura y qué mirar en los batidos",
short="Caída al adelgazar",
desc="Si empiezas una dieta estricta en enero, el pelo puede caerse en primavera. Plazos, qué dicen los estudios y cómo leer la etiqueta de los batidos.",
cat="Alimentación",
date="2026-12-31",
sources=[
('Efluvio telógeno tras perder peso: 140 pacientes de un hospital de Seúl (2024, en inglés)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11621640/'),
('Caída del pelo tras dietas drásticas: nueve casos (JAMA, 1976, resumen en inglés)', 'https://pubmed.ncbi.nlm.nih.gov/946869/'),
('Caída del pelo tras cirugía de la obesidad: revisión de 18 estudios (2021, en inglés)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8113177'),
('Agencia Europea de Medicamentos: información de producto de Wegovy (PDF)', 'https://www.ema.europa.eu/es/documents/product-information/wegovy-epar-product-information_es.pdf'),
('AESAN: sustitutivos de comidas y de la dieta completa para el control de peso (PDF)', 'https://www.aesan.gob.es/dam/jcr:8752072e-60a6-41d5-9a47-4390cc3b1de3/Sustitutivos%20de%20comidas%20para%20el%20control%20de%20peso.pdf'),
('MedlinePlus: dietas para bajar de peso rápidamente', 'https://medlineplus.gov/spanish/ency/patientinstructions/000885.htm'),
],
body="""
<p>Empiezas una dieta estricta después de Reyes, la báscula baja y todo parece ir bien. En abril, la ducha se llena de pelo. Lo habitual es culpar al champú, a la primavera o al estrés, porque la dieta queda ya lejos. Pero ese retraso es justo la pista: cuando el cuerpo recibe mucha menos energía de golpe, el pelo suele acusarlo <strong>meses después</strong>.</p>

<h2>Por qué se cae más tarde y no durante la dieta</h2>
<p>El folículo necesita energía para fabricar pelo. Ante un recorte brusco, muchos folículos pasan a la vez a la fase de reposo, y el pelo se desprende al final de esa fase. Es un <a href="efluvio-telogeno-estres.html">efluvio telógeno</a>: una caída repartida por toda la cabeza, sin calvas.</p>
<p>Una descripción clásica es de 1976: nueve personas que habían perdido entre 12 y 25 kilos con dietas muy duras. La caída empezó <strong>entre dos y cinco meses después de iniciar la dieta</strong>, y el pelo volvió a crecer en unos meses. Son solo nueve casos, pero con ese plazo se puede hacer un calendario orientativo:</p>
<div class="scroll"><table class="stack"><thead><tr><th>Si empezaste la dieta estricta en…</th><th>La caída encajaría si empezó entre…</th></tr></thead><tbody><tr><td>Enero, tras las fiestas</td><td>Marzo y junio</td></tr><tr><td>Mayo, antes del verano</td><td>Julio y octubre</td></tr><tr><td>Septiembre, a la vuelta de vacaciones</td><td>Noviembre y febrero</td></tr></tbody></table></div>
<p>Que las fechas encajen no demuestra que la causa sea la dieta. Un parto, una infección con fiebre o una operación en esos mismos meses también pueden explicarlo.</p>

<h2>Cuánto peso hay que perder para que ocurra</h2>
<p>No hay una cifra a partir de la cual el pelo se caiga. El estudio más útil que hemos encontrado revisó las historias de <strong>140 pacientes</strong> de un hospital de Seúl con efluvio y pérdida de peso:</p>
<ul>
<li>Habían perdido de media un <strong>15 % de su peso</strong>, a un ritmo de unos 3,5 kilos al mes. En una persona de 80 kilos, serían unos 12 kilos.</li>
<li>El margen era enorme: había quien había perdido menos del 4 % y quien había perdido más del 35 %.</li>
<li>Perder más peso no se asoció con una caída más temprana ni con una recuperación más lenta.</li>
<li>La dieta era la causa anotada en casi la mitad de los casos. En otros había una enfermedad o una operación.</li>
</ul>
<p>Los autores sospechan que el detonante puede ser <strong>el recorte de calorías, más que los kilos perdidos</strong>, aunque no midieron lo que comía cada persona. Tiene otros límites: es de un solo centro, el peso perdido se anotó según lo que recordaba cada paciente y solo incluye a personas a las que ya se les caía el pelo. Por eso no dice qué riesgo tienes tú al ponerte a dieta.</p>

<h2>¿Y con las inyecciones para adelgazar o la cirugía?</h2>
<p>La pregunta «¿Ozempic hace caer el pelo?» tiene una respuesta más matizada que un sí o un no. La información oficial europea de Wegovy, que lleva el mismo principio activo (semaglutida) y está autorizado para el control del peso, recoge la caída del pelo como efecto adverso. En sus ensayos principales la notificó el <strong>2,5 %</strong> de quienes lo usaban, frente al <strong>1 %</strong> con placebo. Con la dosis más alta estudiada fue el 5,3 %, frente al 1 %.</p>
<p>El mismo documento añade dos datos que suelen perderse por el camino: fue más frecuente en quienes perdieron <strong>un 20 % de su peso o más</strong>, y la mayoría de los casos fueron leves y se recuperaron sin dejar el tratamiento. Eso apunta a que la propia pérdida de peso influye, aunque no descarta otros mecanismos. Si te ocurre, coméntalo con quien te lo recetó y <strong>no lo dejes ni cambies la dosis por tu cuenta</strong>.</p>
<p>Tras la cirugía de la obesidad es bastante más habitual. Una revisión de 18 estudios con 2.538 personas calculó que le pasa a un <strong>57 %</strong>, con resultados muy dispares: del 4,5 % al 80 % según el estudio.</p>

<h2>Batidos sustitutivos: lo que dice la etiqueta en Europa</h2>
<p>En la tienda se parecen, pero hay dos productos distintos, y confundirlos puede dejarte sin nutrientes. Según la Agencia Española de Seguridad Alimentaria y Nutrición (AESAN):</p>
<div class="scroll"><table class="stack"><thead><tr><th>Qué mirar</th><th>Sustitutivo de la <em>dieta completa</em></th><th>Sustitutivo de <em>una comida</em></th></tr></thead><tbody><tr><td>Para qué está pensado</td><td>Reemplazar todo lo que comes en el día, en adultos sanos con sobrepeso u obesidad</td><td>Reemplazar una o dos comidas principales; el resto se come normal</td></tr><tr><td>Energía al día</td><td>Entre 600 y 1.200 kcal</td><td>Depende de lo demás que comas</td></tr><tr><td>Proteína al día</td><td>Entre 75 y 105 g</td><td>El batido solo no cubre el día</td></tr><tr><td>Límite de uso</td><td>No más de ocho semanas sin consultar a un profesional sanitario</td><td>No es una dieta completa: no vivas solo de él</td></tr></tbody></table></div>
<p>El error habitual es <strong>comprar el de una comida y usarlo para todas</strong>. Una pista para detectar un mal vendedor: en los de dieta completa, la norma europea prohíbe mencionar el ritmo o la cantidad de peso que se pierde. Si uno de estos productos promete «5 kilos en 10 días», no la cumple.</p>
<p>Las embarazadas, las mujeres que dan el pecho y los adolescentes no deben tomar los de dieta completa sin consultar antes.</p>

<h2>Cómo adelgazar cuidando también el pelo</h2>
<p>Ningún plan garantiza que no se te caiga: no hemos encontrado ensayos que comparen dietas midiendo el pelo. Esto es lo razonable con lo que se sabe:</p>
<ol>
<li><strong>Baja despacio.</strong> MedlinePlus, el servicio de información sanitaria de la Biblioteca Nacional de Medicina de EE. UU., considera seguro para la mayoría perder entre 225 y 500 gramos por semana, y desaconseja pasar de 0,5 a 1 kilo.</li>
<li><strong>No bajes a unas 800 kcal al día por tu cuenta.</strong> Esas dietas solo deben hacerse con supervisión sanitaria.</li>
<li><strong>Pon proteína en cada comida</strong>, como legumbres, huevos, pescado, lácteos o carne. Tienes más ideas en <a href="alimentacion-pelo-sano.html">alimentación para un pelo sano</a>.</li>
<li><strong>Anota la fecha de inicio y tu peso.</strong> Si en unos meses se te cae el pelo, le ahorrarás tiempo al médico.</li>
<li><strong>No compres suplementos «por si acaso».</strong> En la revisión sobre cirugía, quienes perdían pelo tenían de media la ferritina y el ácido fólico más bajos, pero son pocos estudios y no prueban que tomar cápsulas lo evite. Primero, un análisis: lo explicamos en <a href="hierro-ferritina-caida-del-pelo.html">hierro, ferritina y caída del pelo</a>.</li>
</ol>

<h2>Si ya se te está cayendo: cuánto dura</h2>
<p>En el estudio de Seúl, los pacientes mejoraron <strong>sin tratamiento en unos cinco meses de media</strong>, aunque hubo desde dos semanas hasta dieciséis meses. No se sabe si recuperaron peso entretanto, así que no se puede afirmar que haga falta engordar para que vuelva el pelo. Lo que sí tiene sentido es no encadenar otra dieta drástica y revisar con un dietista-nutricionista si comes lo suficiente.</p>

<h2>Cuándo consultar</h2>
<p>Pide cita con tu médico o dermatólogo si la caída dura más de tres meses, si ves calvas o la raya cada vez más ancha, o si tienes cansancio intenso, mareos o la regla ha desaparecido. Consulta también, sin esperar, si <strong>adelgazas sin proponértelo</strong>, o si la comida y el peso ocupan cada vez más espacio en tu cabeza y te cuesta parar de restringir. Ahí el pelo es lo de menos, y pedir ayuda pronto importa.</p>
"""),

dict(
slug="tina-cuero-cabelludo-peluqueria-rapado",
title="Tiña tras un rapado o degradado: cómo reconocerla y qué pedir en la peluquería",
short="Tiña tras un rapado",
desc="Dermatólogos españoles han visto más tiñas ligadas a rapados y degradados. Qué señales mirar, qué no ponerte y qué pedir en la peluquería.",
cat="Problemas",
date="2026-12-28",
sources=[
('Brote de dermatofitosis asociadas al rasurado en peluquerías: 107 casos en España (Actas Dermo-Sifiliográficas, 2023)', 'https://www.actasdermo.org/es-brote-dermatofitosis-region-cabeza-cuello-articulo-S000173102300090X'),
('Brote de tiña en una misma peluquería: ocho casos (Revista Pediatría de Atención Primaria, 2025)', 'https://pap.es/articulo/14332/si-la-envidia-fuera-a-proposito-de-un-brote-de-tina'),
('Inspección de una barbería de Kiel tras nueve infecciones (GMS Hygiene and Infection Control, 2024, en inglés)', 'https://www.egms.de/static/en/journals/dgkh/2024-19/dgkh000507.shtml'),
('Tiña por Trichophyton tonsurans: la importancia de un diagnóstico precoz (caso clínico, 2024)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11578430/'),
('Asociación Británica de Dermatólogos: tiña del cuero cabelludo, información para pacientes (en inglés)', 'https://www.skinhealthinfo.org.uk/condition/tinea-capitis'),
('Ayuntamiento de Las Rozas: ficha higiénico-sanitaria de peluquerías, 2023 (PDF)', 'https://www.lasrozas.es/sites/default/files/inline-files/230405_FICHA%20TECNICA_HS_%20PELUQUERIAS%2C%20INSTITUTOS%20DE%20BELLEZA%20Y%20SERVICIOS%20DE%20ESTETICA.pdf'),
],
body="""
<p>Te haces un degradado, y unos días después aparece en la nuca una placa roja que pica y se descama. Lo normal es pensar en la irritación de la maquinilla y echar mano de la primera crema del botiquín. Puede ser solo eso, pero desde 2021 los dermatólogos españoles ven más casos de <strong>tiña</strong> en chicos que se rapan la nuca y los lados, y esa crema puede ser justo lo que no conviene.</p>

<h2>Qué se sabe del brote en España, y qué no</h2>
<p>La tiña es una infección de la piel y el pelo por hongos. Se asocia a niños pequeños, y por eso llamó la atención una serie publicada en 2023 en <em>Actas Dermo-Sifiliográficas</em>. Reunió <strong>107 casos</strong> diagnosticados en España en 2021 y 2022:</p>
<ul>
<li>106 de los 107 eran varones, con una edad media de unos 19 años.</li>
<li>En el <strong>84 %</strong> la infección empezó en la nuca, y en casi el 16 %, en la sien o detrás de la oreja.</li>
<li>El hongo más frecuente, en tres de cada cuatro casos, fue <em>Trichophyton tonsurans</em>, que pasa de persona a persona.</li>
<li>En el 15 % hubo contagio posterior a familiares o parejas.</li>
</ul>
<p>Hay un matiz que muchos titulares pasaron por alto. Para entrar en el estudio <strong>era requisito haberse rasurado en una peluquería en las dos semanas anteriores</strong>. Por tanto, no sirve para calcular qué parte de las tiñas viene de la peluquería, ni qué riesgo tienes tú en cada corte. Además, participaron 44 de los 883 dermatólogos contactados y no se analizaron las maquinillas.</p>
<p>Otras investigaciones apuntan en la misma dirección. En la ciudad alemana de Kiel, las autoridades inspeccionaron una barbería tras saber de <strong>nueve personas infectadas</strong> que habían pasado por ella y encontraron el hongo en 3 de 10 muestras: dos de utensilios de afeitar y una del cajón donde se guardaban. Y un equipo de pediatría de Madrid describió ocho casos en varones de 4 a 15 años que habían ido a la misma peluquería. Son estudios pequeños: apoyan que el material puede contagiar, pero no dicen con qué frecuencia ocurre.</p>

<h2>Cómo distinguirla de una irritación</h2>
<p>A simple vista no siempre se puede. En la serie española, casi tres de cada cuatro casos eran formas no inflamatorias, menos llamativas. Esta tabla no sirve para diagnosticarte, sino para decidir qué hacer:</p>
<div class="scroll"><table class="stack"><thead><tr><th>Lo que ves</th><th>Qué hacer</th></tr></thead><tbody><tr><td>Rojez o escozor justo tras el corte, que mejora cada día</td><td>Encaja con una irritación. No vuelvas a rapar la zona hasta que cure</td></tr><tr><td>Placa roja con escamas, a veces en forma de anillo, que crece o no se va</td><td>Pide cita y di cuándo y dónde te cortaste el pelo</td></tr><tr><td>Escamas junto a pelos rotos o una zona sin pelo</td><td>Pide cita cuanto antes: es la combinación más sospechosa</td></tr><tr><td>Bulto blando y doloroso, con pus, fiebre o ganglios inflamados en el cuello</td><td>Consulta el mismo día: puede ser un <em>querion</em>, una forma muy inflamatoria de tiña</td></tr></tbody></table></div>
<p>Una calva redonda con la piel lisa y sin escamas apunta más a una <a href="alopecia-areata.html">alopecia areata</a>. Y si las escamas están repartidas por toda la cabeza y van y vienen, repasa nuestra guía sobre la <a href="caspa-dermatitis-seborreica.html">caspa</a>.</p>

<h2>El error más habitual: la crema con corticoide</h2>
<p>Una pomada con corticoide que sobró de otra vez calma el picor, pero no mata el hongo. En la serie de 107 casos, <strong>17 personas</strong> se la habían puesto antes de consultar, y los autores advierten de que estos tratamientos ineficaces podrían favorecer que la infección se extienda.</p>
<p>Un caso español publicado en 2024 lo ilustra bien. Un joven de 21 años llevaba unos seis meses con lesiones en el cuello y la cabeza y había usado corticoides en la piel. Cuando por fin se hizo el cultivo, las lesiones estaban más inflamadas y tenía una placa sin pelo. Era <em>T. tonsurans</em>. Es un solo caso, pero deja una lección práctica: si ya te has puesto algo, <strong>díselo al médico</strong>, porque puede cambiar el aspecto de la lesión y dificultar el diagnóstico.</p>

<h2>Cómo se confirma y se trata</h2>
<p>El médico toma una muestra de escamas o pelos para verla al microscopio y cultivarla. El cultivo puede tardar <strong>hasta seis semanas</strong>, así que, si la sospecha es fuerte, puede empezar el tratamiento antes de tener el resultado.</p>
<p>La tiña del cuero cabelludo se trata con <strong>antifúngicos por vía oral, con receta</strong>, durante varias semanas. El champú antifúngico ayuda a no contagiar a otros, pero no sustituye a las pastillas. Aquí los remedios caseros no son una alternativa, porque una tiña sin tratar puede dejar <strong>cicatriz y pérdida de pelo permanente</strong>.</p>
<p>La buena noticia es que en la serie española todos los pacientes se curaron, sin recaídas comunicadas.</p>

<h2>Qué mirar y qué pedir en la peluquería</h2>
<p>Hay exigencias de higiene en normas autonómicas y ordenanzas municipales, así que los detalles pueden cambiar según dónde vivas. Como ejemplo, la ficha sanitaria del Ayuntamiento de Las Rozas (Madrid) exige que las <strong>cuchillas y el material de rasurado sean de un solo uso</strong> y que peines y cepillos se laven con detergente y agua entre un cliente y otro. Los autores de la serie de 2023 piden que las piezas que tocan la piel sean desechables o se puedan esterilizar.</p>
<p>Puedes comprobarlo en un minuto:</p>
<ol>
<li><strong>Mira la máquina antes de empezar.</strong> Si el cabezal o el peine guía tienen pelos de otra persona, pide que los limpien y desinfecten.</li>
<li><strong>Pregunta cómo la desinfectan y cada cuánto.</strong> Soplar los pelos o pasar un cepillo no es desinfectar. En el caso de Kiel, el local no tenía plan de higiene y aplicaba mal el desinfectante.</li>
<li><strong>Pide cuchilla nueva</strong> si te perfilan el cuello o la barba, y que la abran delante de ti.</li>
<li><strong>Fíjate en la toalla y la capa:</strong> toalla limpia o papel desechable alrededor del cuello.</li>
</ol>
<p>Las autoras del estudio de Madrid cuentan que los casos bajaron después de avisar a Salud Pública. Si sospechas que te contagiaste en un local, coméntaselo a tu médico, que puede notificarlo, y avisa también a la peluquería.</p>

<h2>Si te la diagnostican: cómo no contagiar en casa</h2>
<p>Estas son las pautas de la Asociación Británica de Dermatólogos:</p>
<ul>
<li>No compartas peines, cepillos, gorras, cascos, toallas ni fundas de almohada.</li>
<li>Lava la ropa de cama, las toallas y los gorros a 60 ºC.</li>
<li>Limpia con lejía los peines y cepillos, o cámbialos por otros nuevos.</li>
<li>No vuelvas a la peluquería hasta que la infección haya desaparecido.</li>
<li>Pide que revisen a quienes viven contigo, y que un veterinario mire a tus mascotas.</li>
<li>Los niños pueden volver a clase cuando hayan empezado el tratamiento oral y el champú.</li>
</ul>

<h2>Cuándo consultar</h2>
<p>Pide cita con tu médico o pediatra si una placa con escamas sigue ahí o crece después de un corte, si ves pelos rotos o zonas sin pelo, o si alguien de tu entorno tiene tiña. No esperes si hay <strong>dolor, pus, un bulto blando, fiebre o ganglios inflamados</strong>. Hasta que te vean, no te pongas cremas con corticoide por tu cuenta.</p>
"""),
dict(
slug="alisado-de-keratina-riesgos",
title="Alisado de keratina: cómo funciona, qué riesgos tiene y qué mirar en la etiqueta",
short="Alisado de keratina",
desc="Formaldehído, ácido glioxílico, daño en la fibra: qué se sabe de los riesgos del alisado de keratina o brasileño y qué comprobar antes de hacértelo.",
cat="Cuidados",
date="2026-12-24",
sources=[
('Alisadores químicos: efectos en el tallo y el cuero cabelludo (Anais Brasileiros de Dermatologia, 2022)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9073307/'),
('ANSES: alerta confirmada sobre el ácido glioxílico en alisadores, 2025 (en inglés)', 'https://www.anses.fr/en/news/alert-confirmed-glyoxylic-acid-hair-straightening-products'),
('Daño renal agudo por alisadores: revisión sistemática', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12754416/'),
('AEMPS: retirada de dos productos de alisado Inoar', 'https://www.aemps.gob.es/informa/la-aemps-informa-del-cese-de-comercializacion-retirada-y-recuperacion-de-los-cosmeticos-inoar-g-hair-2-anti-volume-treatment-e-inoar-moroccan-step-2-capilary-treatment/'),
],
body="""
<p>Pelo liso, sin encrespamiento y fácil de peinar durante meses. El alisado de keratina, también llamado alisado brasileño, promete mucho y suena inofensivo: al fin y al cabo, la keratina es la proteína de la que está hecho el pelo. Pero lo que alisa no es la keratina, sino otros ingredientes del producto, y algunos preocupan a las autoridades sanitarias. Esto es lo que conviene saber antes de pedir cita.</p>

<h2>Cómo funciona de verdad</h2>
<p>El procedimiento suele ser parecido en todos los salones: se lava el pelo, se aplica el producto, se deja actuar, se seca y se pasa la plancha muy caliente para «sellarlo». Según la Cleveland Clinic, el resultado puede durar hasta unos seis meses si no se lava el pelo con demasiada frecuencia.</p>
<p>La clave está en la combinación de <strong>un activo químico y calor</strong>. Tradicionalmente ese activo era el <strong>formaldehído</strong>, que crea uniones nuevas entre las proteínas del pelo y lo mantiene liso. Una revisión de 33 estudios publicada en 2022 en <em>Anais Brasileiros de Dermatologia</em> señala que no hay pruebas de que la keratina del producto penetre en la fibra, que es como se suele explicar su efecto.</p>
<p>No es lo mismo que los alisados con hidróxidos o tioglicolato, que rompen los enlaces internos de la fibra y cambian la forma del pelo hasta que crece el nuevo. Esos tienen sus propios riesgos y no los tratamos aquí.</p>

<h2>El problema del formaldehído</h2>
<p>El formaldehído está clasificado como <strong>cancerígeno para las personas</strong> por la Agencia Internacional para la Investigación del Cáncer. El riesgo depende de cuánto y durante cuánto tiempo se respira, por lo que preocupa sobre todo en quienes trabajan a diario con estos productos. Además, su vapor puede causar a corto plazo:</p>
<ul>
<li>Irritación de ojos, nariz y garganta.</li>
<li>Tos, pitidos al respirar o dolor de cabeza.</li>
<li>Erupciones y dermatitis alérgica de contacto.</li>
</ul>
<p>En la Unión Europea <strong>está prohibido como ingrediente cosmético</strong>, pero siguen apareciendo productos que lo llevan. En mayo de 2026, la Agencia Española de Medicamentos y Productos Sanitarios (AEMPS) ordenó retirar dos tratamientos capilares por contenerlo, y en julio de 2025 ya se habían retirado otros dos kits de alisado por incumplir la normativa europea de cosméticos.</p>

<h2>«Sin formol» no significa sin riesgo: el ácido glioxílico</h2>
<p>Muchos alisados «sin formol» lo sustituyen por <strong>ácido glioxílico</strong>. Tiene dos inconvenientes. El primero es que, según la revisión de 2022, también <strong>puede liberar formaldehído al calentarse</strong> con la plancha.</p>
<p>El segundo es más reciente: se ha relacionado con casos de <strong>daño renal agudo</strong>. La explicación más aceptada es que una parte se absorbe a través del cuero cabelludo y el cuerpo la transforma en oxalato, que forma cristales en los riñones. Esto es lo que se sabe:</p>
<ul>
<li>En enero de 2025, la agencia sanitaria francesa (ANSES) contó <strong>46 casos</strong>, entre los publicados y los notificados en Francia, y calificó de «muy probable» el papel del ácido glioxílico. Recomienda no usar alisadores que lo contengan.</li>
<li>Un hospital de Tel Aviv describió en 2025, en la revista <em>Clinical Toxicology</em>, a <strong>13 mujeres</strong> atendidas por náuseas, vómitos o dolor abdominal tras un alisado de este tipo. Doce tenían daño renal agudo. Ninguna necesitó diálisis ni falleció.</li>
<li>En diciembre de 2026, el comité científico europeo que evalúa los cosméticos (SCCS) publicó un dictamen <strong>preliminar</strong> que concluye que su uso en productos alisadores no es seguro. Está abierto a comentarios hasta febrero de 2027, así que todavía no es definitivo.</li>
</ul>
<p>Pongámoslo en contexto: son series de casos, no estudios que permitan calcular la probabilidad de que te ocurra. Se conocen pocos casos en comparación con lo extendidos que están estos tratamientos, aunque es posible que otros no se hayan reconocido. Aun así, es un riesgo serio para un beneficio puramente estético.</p>

<h2>Qué le hace al pelo</h2>
<p>Que el pelo se vea más brillante no significa que esté más sano. En pruebas de laboratorio recogidas en la revisión de 2022, tanto el formaldehído como el ácido glioxílico <strong>redujeron la resistencia a la rotura</strong> y la capacidad del pelo para retener agua, y el daño fue mayor con el ácido glioxílico. También se han descrito cambios de color, algo importante si llevas tinte o mechas.</p>
<p>La evidencia es limitada: hay pocos estudios, muchos se hacen con mechones cortados y los efectos a largo plazo no se conocen bien. Si tu pelo ya está decolorado o se parte con facilidad, parte con desventaja. Repasa antes cómo cuidar las <a href="puntas-abiertas-pelo-quebradizo.html">puntas abiertas y el pelo quebradizo</a>.</p>

<h2>Qué comprobar antes de hacértelo</h2>
<p>Lo más prudente es evitar los productos con cualquiera de estos dos ingredientes. Pide ver el envase original y busca en la lista de ingredientes:</p>
<ul>
<li><strong>Formaldehído y similares:</strong> <em>formaldehyde</em>, <em>formalin</em> o <em>methylene glycol</em>.</li>
<li><strong>Ácido glioxílico:</strong> <em>glyoxylic acid</em>.</li>
<li><strong>Derivados que pueden transformarse en él:</strong> <em>glyoxyloyl carbocysteine</em> y <em>glyoxyloyl keratin amino acids</em>. La ANSES pide precaución con ellos.</li>
</ul>
<p>Otras señales para decir que no: que no te enseñen la etiqueta, que el producto venga en un bote sin identificar, que el local no esté bien ventilado o que notes picor de ojos y un olor muy fuerte. Tampoco te lo hagas con <strong>heridas, irritación o eczema</strong> en el cuero cabelludo, y evita los kits caseros comprados en webs de origen dudoso.</p>
<p>La Cleveland Clinic lo desaconseja además <strong>durante el embarazo</strong>. Si tienes una enfermedad renal, asma o alergia al formaldehído, habla antes con tu médico.</p>

<h2>Alternativas para controlar el encrespamiento</h2>
<p>Ninguna deja el pelo liso durante meses, pero son más suaves:</p>
<ul>
<li><strong>Acondicionador en cada lavado y productos sin aclarado (evidencia buena para suavizar).</strong> Reducen la fricción y el encrespamiento, aunque el efecto se va con el lavado.</li>
<li><strong>Alisado puntual con secador o plancha (funciona, pero con cuidado).</strong> Usa protector térmico, temperatura moderada y el pelo completamente seco antes de la plancha. Te lo contamos en <a href="secar-el-pelo-sin-danarlo.html">cómo secar el pelo sin dañarlo</a>.</li>
<li><strong>Trabajar tu textura natural.</strong> A veces lo que parece encrespamiento es una onda o un rizo mal hidratado. Prueba unas semanas la <a href="cuidar-el-pelo-rizado.html">rutina para el pelo rizado</a>.</li>
</ul>
<p>Si aun así decides alisártelo, no lo combines con otros tratamientos químicos y evita los <a href="alopecia-por-traccion-peinados-tirantes.html">peinados tirantes</a>, que suman tensión a una fibra ya debilitada.</p>

<h2>Cuándo consultar</h2>
<p>Acude a <strong>urgencias</strong> si durante el alisado o en las horas siguientes tienes náuseas, vómitos, dolor abdominal o en la zona lumbar, orinas menos o sientes un cansancio extraño. Di expresamente que te has hecho un alisado y, si puedes, lleva el nombre o una foto del producto: es un dato que el médico puede no imaginar. Ve también si te cuesta respirar.</p>
<p>Pide cita con el <strong>dermatólogo</strong> si te aparecen escozor persistente, ampollas, costras o eczema en el cuero cabelludo, o si pierdes pelo después del tratamiento. En nuestra guía sobre <a href="caida-del-cabello-causas.html">las causas de la caída del cabello</a> verás cómo distinguir otros motivos.</p>
<p>Cualquier reacción a un cosmético se puede notificar en <strong>NotificaCS</strong>, el portal de la AEMPS. Ayuda a detectar y retirar productos peligrosos.</p>
""",
),
dict(
slug="agua-dura-cal-y-pelo",
title="Agua dura y pelo: qué le hace la cal y cómo cuidarlo",
short="Agua dura y pelo",
desc="La cal del agua puede dejar el pelo áspero y sin brillo, pero ¿lo hace caer? Qué dicen los estudios y qué medidas ayudan de verdad.",
cat="Cuidados",
date="2026-12-21",
sources=[
('Captación de los metales del agua dura por el pelo, 2011', 'https://pubmed.ncbi.nlm.nih.gov/21982353/'),
('Consecuencias estructurales de esa captación, 2011', 'https://pubmed.ncbi.nlm.nih.gov/21923661/'),
('Efectos del agua dura en el pelo, 2013 (15 mujeres)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3927171/'),
('Agua dura y resistencia del pelo, 2018 (70 hombres)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6028999/'),
('Ensayo de descalcificadores en niños con eczema, 2011', 'https://pubmed.ncbi.nlm.nih.gov/21358807/'),
],
body="""
<p>Te mudas de ciudad, te lavas el pelo con el mismo champú de siempre y, de repente, lo notas áspero, apagado y difícil de desenredar. Muchas veces la explicación está en el grifo: el <strong>agua dura</strong>, la que lleva mucha cal. En buena parte de España es la norma, así que conviene saber qué le hace al pelo y qué puedes hacer.</p>

<h2>Qué es el agua dura y cómo saber si la tienes</h2>
<p>La dureza del agua depende de la cantidad de <strong>calcio y magnesio</strong> que lleva disuelta. Es más alta cuando el agua procede de terrenos calizos, y no es peligrosa para la salud: es la misma que bebes. La Organización de Consumidores y Usuarios (OCU) la clasifica en grados franceses (ºf), donde 1 ºf equivale a 10 mg de carbonato cálcico por litro:</p>
<ul>
<li><strong>Blanda:</strong> menos de 12 ºf.</li>
<li><strong>Moderadamente dura:</strong> de 12 a 30 ºf.</li>
<li><strong>Dura:</strong> de 30 a 40 ºf.</li>
<li><strong>Muy dura:</strong> más de 40 ºf.</li>
</ul>
<p>Según los datos municipales que recoge la OCU, ciudades como Valencia, Zaragoza o Teruel tienen agua dura o muy dura, pero la dureza cambia mucho de un municipio a otro. Para conocer la tuya, consulta el análisis que publica tu compañía de aguas o el <strong>SINAC</strong>, el sistema de información sobre el agua de consumo del Ministerio de Sanidad. Una pista casera: manchas blancas en la mampara y la grifería.</p>

<h2>Qué le hace la cal al pelo</h2>
<p>El calcio y el magnesio no se quedan solo en la mampara. El pelo los <strong>absorbe y los acumula</strong>, sobre todo en la capa externa, la cutícula. Un estudio de 2011 de la Universidad de Cincinnati y Procter &amp; Gamble, publicado en el <em>Journal of Cosmetic Science</em>, observó que lo que más influye en cuánto mineral retiene el pelo es <strong>su estado</strong>: el pelo dañado por decoloraciones tiene más puntos donde se fijan estos metales. La dureza del agua influía menos de lo esperado, e incluso el pelo lavado con agua blanda acababa reteniendo cantidades apreciables.</p>
<p>Otro trabajo de 2011 en el <em>International Journal of Cosmetic Science</em> comprobó que estos minerales <strong>vuelven la fibra más rígida</strong>. Eso encaja con la sensación de pelo áspero y con menos brillo.</p>
<p>Además, la cal reacciona con el jabón. Si usas <strong>pastillas de jabón tradicional</strong> para lavarte el pelo (no confundir con los champús sólidos, que suelen llevar detergentes sintéticos), con agua dura se forma un residuo insoluble que deja el pelo pesado y sin brillo. Los champús líquidos habituales toleran mejor la cal.</p>

<h2>¿Debilita el pelo? Lo que dicen los estudios</h2>
<p>Aquí la evidencia es escasa y no del todo coherente:</p>
<ul>
<li>Un estudio indio de 2013 en el <em>International Journal of Trichology</em> sumergió mechones de <strong>15 mujeres</strong> en agua dura o en agua destilada, diez minutos en días alternos durante un mes. <strong>No encontró diferencias</strong> en la resistencia ni en la elasticidad del pelo. Los propios autores admiten que el resultado podría cambiar con agua más dura o una exposición más larga.</li>
<li>Un estudio paquistaní de 2018 en la misma revista usó pelo de <strong>70 hombres</strong> expuesto durante tres meses a agua muy dura de su región. En ese caso la resistencia del pelo <strong>sí bajó</strong> de forma significativa, lo que podría favorecer la rotura.</li>
</ul>
<p>Los dos estudios son pequeños, se hicieron en el laboratorio con mechones cortados y no con personas lavándose el pelo en casa, y usaron aguas y tiempos distintos. La conclusión honesta es que el agua dura <strong>puede</strong> contribuir a que el pelo se note más áspero y quizá algo más frágil, pero no hay pruebas sólidas de que lo dañe de forma importante.</p>

<h2>¿El agua dura hace que se caiga el pelo?</h2>
<p>Es una duda muy frecuente y la respuesta, con lo que se sabe hoy, es <strong>no</strong>: no hay estudios que demuestren que el agua dura cause alopecia. Los trabajos disponibles miden la resistencia de la fibra, no la salud del folículo, que es de donde nace el pelo.</p>
<p>Si pierdes más pelo de lo habitual, busca otra causa, como el estrés, las hormonas, la falta de hierro o la genética. Lo explicamos en nuestra guía sobre <a href="caida-del-cabello-causas.html">las causas de la caída del cabello</a>.</p>

<h2>Qué puedes hacer: medidas según su evidencia</h2>
<p>Casi todo lo que se recomienda se basa en la química y la experiencia práctica más que en ensayos con personas. Así lo clasificamos:</p>
<ul>
<li><strong>Usar acondicionador después de cada lavado (evidencia moderada).</strong> No hay estudios específicos con agua dura, pero está bien demostrado que el acondicionador suaviza la cutícula, reduce la fricción y facilita el desenredado, justo lo que empeora la cal.</li>
<li><strong>Champú clarificante o «quelante» de vez en cuando (evidencia limitada).</strong> Llevan ingredientes como el EDTA o el ácido cítrico, que atrapan los minerales para que se vayan con el aclarado. Tiene lógica química, pero faltan estudios en personas. Úsalo una vez cada una o dos semanas, porque reseca. Si dudas qué champú usar a diario, revisa <a href="como-elegir-champu.html">cómo elegir el champú adecuado</a>.</li>
<li><strong>Aclarado con vinagre o zumo de limón diluido (evidencia limitada).</strong> Su acidez ayuda a disolver la cal en teoría, pero no hay estudios que midan su efecto en el pelo y, poco diluido, puede irritar el cuero cabelludo. Lo comentamos en <a href="remedios-caseros-para-el-pelo.html">remedios caseros para el pelo</a>.</li>
<li><strong>Filtros de ducha (evidencia limitada).</strong> La mayoría usan carbón activo, KDF o vitamina C y están pensados para reducir el cloro, no la cal. Antes de comprar uno, comprueba si dice expresamente que reduce el calcio y el magnesio.</li>
<li><strong>Descalcificador para toda la casa (evidencia limitada para el pelo).</strong> Sí reduce la dureza, pero no hay estudios que demuestren que mejore el pelo. En un ensayo británico publicado en 2011 en <em>PLoS Medicine</em>, con 336 niños con eczema, instalar un descalcificador no mejoró la piel más que el tratamiento habitual. Puede compensarte por otros motivos, como los electrodomésticos, no por el pelo.</li>
</ul>
<p>En cualquier caso, aclara bien, termina con <strong>agua tibia o fresca</strong> y evita frotar con la toalla, como explicamos al hablar de <a href="secar-el-pelo-sin-danarlo.html">cómo secar el pelo sin dañarlo</a>.</p>

<h2>Si tienes el pelo teñido, decolorado o rizado</h2>
<p>El pelo que ya ha pasado por tintes o decoloraciones absorbe más minerales, así que suele notar más la cal. En estos casos, el acondicionador y una mascarilla semanal son aún más importantes, y conviene espaciar el champú clarificante para no resecar.</p>
<p>El pelo rizado, que ya tiende a la sequedad, puede notar más la aspereza que deja la cal. Te puede ayudar nuestra <a href="cuidar-el-pelo-rizado.html">rutina para cuidar el pelo rizado</a>. Y si las puntas se abren con facilidad, repasa cómo prevenir las <a href="puntas-abiertas-pelo-quebradizo.html">puntas abiertas y el pelo quebradizo</a>.</p>

<h2>Cuándo consultar</h2>
<p>La cal no es un problema médico, pero a veces se le culpa de algo que tiene otra causa. Pide cita con el dermatólogo si:</p>
<ul>
<li>Pierdes más pelo de lo normal durante semanas, o ves zonas con menos densidad.</li>
<li>Tienes picor, descamación, rojez o costras en el cuero cabelludo que no mejoran al cambiar de champú. Puede tratarse de <a href="caspa-dermatitis-seborreica.html">dermatitis seborreica</a>, psoriasis u otro problema con tratamiento propio.</li>
</ul>
<p>Si además se te reseca, sobre todo en invierno, lee nuestra guía sobre el <a href="cuero-cabelludo-seco.html">cuero cabelludo seco</a>.</p>
""",
),
dict(
slug="alopecia-por-traccion-peinados-tirantes",
title="Alopecia por tracción: cuando los peinados tirantes hacen caer el pelo",
short="Alopecia por tracción",
desc="Coletas, moños, trenzas o extensiones muy tirantes pueden hacer caer el pelo. Cómo reconocer la alopecia por tracción a tiempo y evitarla.",
cat="Problemas",
date="2026-12-17",
sources=[
('Khumalo y colaboradores, 2007. Peinados y enfermedades del cuero cabelludo en escolares', 'https://pubmed.ncbi.nlm.nih.gov/17553035/'),
('Traction alopecia: the root of the problem, 2018 (revisión)', 'https://pubmed.ncbi.nlm.nih.gov/29670386/'),
('El arte de la prevención: peinados demasiado tirantes, 2021', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8072502/'),
('AAD: hábitos que dañan el pelo y cómo evitarlos', 'https://www.aad.org/public/diseases/hair-loss/insider/stop-damage'),
],
body="""
<p>Una coleta alta bien tirante, un moño impecable para el trabajo, unas trenzas pegadas que aguantan semanas o unas extensiones que dan volumen al instante. Son peinados cómodos y muy habituales, pero tienen algo en común: tiran del pelo desde la raíz. Si esa tensión se repite un día tras otro, durante meses o años, el folículo acaba resintiéndose y el pelo empieza a clarear justo donde más se tensa. A eso se le llama <strong>alopecia por tracción</strong>.</p>
<p>Si se detecta pronto, suele tener arreglo. El problema es que muchas personas no la reconocen hasta que el daño es difícil de revertir.</p>

<h2>Qué es la alopecia por tracción</h2>
<p>Es una pérdida de pelo causada por un <strong>tirón constante y mantenido</strong> sobre los folículos, casi siempre por la forma de peinarse. No es lo mismo que la tricotilomanía, en la que la persona se arranca el pelo, ni que la <a href="alopecia-areata.html">alopecia areata</a>, que es un problema autoinmune. Aquí la causa es mecánica: el pelo está sometido a una tensión que el folículo no soporta indefinidamente.</p>
<p>Tiene dos fases. Al principio la pérdida <strong>no deja cicatriz</strong> y el pelo puede volver a crecer si se elimina la tensión. Pero si el tirón continúa mucho tiempo, el folículo se inflama de forma crónica y puede acabar sustituido por tejido cicatricial. En ese punto la pérdida pasa a ser <strong>permanente</strong>. Por eso el momento en que la detectas marca la diferencia.</p>

<h2>Qué peinados y hábitos la favorecen</h2>
<p>La Academia Americana de Dermatología (AAD) y la Asociación Británica de Dermatólogos (BAD) señalan como principales culpables:</p>
<ul>
<li><strong>Coletas y moños muy tirantes</strong>, sobre todo si se llevan a diario. Las coletas suelen afectar a la frente y las sienes; los moños, a los laterales y la nuca.</li>
<li><strong>Trenzas pegadas al cuero cabelludo</strong>, rastas y trenzas finas y apretadas, en las que el pelo cae entre una trenza y otra.</li>
<li><strong>Extensiones y postizos</strong> cosidos, pegados o fijados al pelo, que añaden peso y tensión.</li>
<li><strong>Rulos</strong> puestos para dormir la mayoría de las noches.</li>
<li><strong>Pinzas, horquillas y pañuelos o gorros</strong> que rozan o aprietan siempre en el mismo sitio, sobre todo con el pelo recogido muy tenso debajo.</li>
</ul>
<p>El riesgo aumenta cuando se combinan los peinados tirantes con <strong>alisados químicos</strong>: estos productos rompen enlaces internos de la fibra y la dejan más frágil. Un lema que repiten los especialistas resume la idea: nada de trenzas ni extensiones sobre pelo alisado químicamente.</p>

<h2>A quién le pasa con más frecuencia</h2>
<p>Puede afectar a cualquiera, incluidos niños y hombres. Es especialmente frecuente en mujeres y niñas de ascendencia africana, que a menudo llevan trenzas, extensiones o alisados, y también aparece en bailarinas, en quienes deben llevar el pelo recogido por su trabajo y en quienes lo recogen bajo un turbante, como algunos hombres sijs.</p>
<p>Un estudio publicado en 2007 en el <em>British Journal of Dermatology</em> examinó el cuero cabelludo de 1.042 escolares africanos. Encontró alopecia por tracción en el 9,4 % del total, y en las chicas pasaba del 8,6 % en el primer curso de secundaria al 21,7 % en el último, lo que sugiere que el daño se acumula con los años de peinados tirantes. Era más frecuente con el pelo alisado. Es un estudio transversal en una sola población, así que no permite calcular el riesgo en España, pero muestra que el problema puede empezar muy pronto.</p>

<h2>Señales de alarma: cómo detectarla a tiempo</h2>
<p>La AAD recomienda revisar el nacimiento del pelo una vez al mes, porque suele ser el primer sitio donde se nota. Fíjate en estas señales:</p>
<ul>
<li><strong>Dolor, escozor o picor</strong> al hacerte el peinado o en los días siguientes. Si un peinado duele, está demasiado apretado.</li>
<li><strong>Granitos o pequeñas pústulas</strong> alrededor de los pelos en las zonas que más tiran, y rojez.</li>
<li><strong>Piel que se levanta</strong> en forma de «tienda de campaña» en la base de las trenzas.</li>
<li><strong>Pelos rotos o más cortos</strong> en la frente y las sienes, y un nacimiento del pelo que retrocede.</li>
<li>Unas <strong>pequeñas vainas blanquecinas</strong> que rodean el pelo cerca de la raíz y se deslizan a lo largo de él, que indican que la tracción sigue activa.</li>
</ul>
<p>Un detalle curioso que usan los dermatólogos es el llamado <strong>«signo del flequillo»</strong>: en el borde de la zona despoblada suele quedar una fila de pelos finos y cortos que se salvan porque no llegan a entrar en el recogido. Si la zona ya se ve <strong>lisa y brillante</strong>, sin rastro de folículos, es posible que el daño sea definitivo.</p>

<h2>Cómo prevenirla sin renunciar a tus peinados</h2>
<p>No hace falta llevar siempre el pelo suelto: se trata de reducir la tensión y no repetirla en el mismo sitio. Estas pautas siguen las recomendaciones de la AAD y la BAD:</p>
<ul>
<li><strong>Afloja.</strong> Un recogido ocasional tirante no es un problema; uno diario, sí. Haz coletas y moños más bajos y sueltos, y cambia su posición.</li>
<li><strong>Alterna peinados</strong> para dar descanso a las zonas que más sufren. Tras una temporada con trenzas, deja el pelo suelto o con trenzas holgadas unos meses.</li>
<li><strong>Trenzas más gruesas y no muy largas</strong>, que pesan menos. La AAD aconseja no mantenerlas más de 6 a 8 semanas y aflojarlas sobre todo en el nacimiento del pelo.</li>
<li><strong>Extensiones por poco tiempo</strong>, mejor cosidas que pegadas con adhesivo, y quítalas en cuanto duelan o irriten.</li>
<li><strong>No duermas con rulos ni con recogidos tirantes</strong>, y si llevas pañuelo o gorro, recoge el pelo de forma holgada debajo. Los pañuelos de seda o satén rozan menos.</li>
<li><strong>Evita combinar</strong> alisados químicos o mucho calor con peinados tensos. Si usas herramientas de calor, te puede ayudar nuestra guía para <a href="secar-el-pelo-sin-danarlo.html">secar el pelo sin dañarlo</a>.</li>
</ul>

<h2>¿Vuelve a crecer el pelo?</h2>
<p>Depende de la fase. Según la BAD, si se detecta pronto y se abandonan los peinados tirantes, el pelo puede recuperarse por completo, y el nuevo crecimiento suele empezar a notarse a partir de unos <strong>tres meses</strong>, que es lo que tarda el ciclo del pelo en reactivarse.</p>
<p>El paso más importante del tratamiento es siempre el mismo: <strong>quitar la tensión</strong>. Además, el dermatólogo puede valorar tratamientos para calmar la inflamación o estimular el crecimiento, y en los casos con cicatriz, opciones como el trasplante capilar. Mientras, puedes disimular las zonas claras con otro peinado o fibras capilares, y proteger del sol la piel que quede al descubierto.</p>

<h2>Cuándo consultar</h2>
<p>Pide cita con el dermatólogo en cuanto notes que el pelo clarea, aunque creas que la causa es tu peinado. La AAD insiste en que nunca es demasiado pronto: la tracción puede sumarse a otras causas, como la alopecia de origen genético o un <a href="efluvio-telogeno-estres.html">efluvio telógeno</a>, y solo una exploración, a veces con dermatoscopio, permite saber qué está pasando. Consulta sobre todo si:</p>
<ul>
<li>Tienes zonas despobladas que no mejoran tras unos meses sin peinados tirantes.</li>
<li>Notas dolor, granitos con pus, costras o rojez persistente en el cuero cabelludo.</li>
<li>La piel de la zona se ve lisa y brillante.</li>
</ul>
<p>Si quieres repasar otros motivos por los que se cae el pelo, consulta nuestra guía sobre <a href="caida-del-cabello-causas.html">las causas de la caída del cabello</a>.</p>
""",
),
dict(
slug="alergia-al-tinte-de-pelo",
title="Alergia al tinte de pelo: síntomas, prueba previa y alternativas",
short="Alergia al tinte",
desc="Picor, rojez o párpados hinchados tras teñirte pueden ser alergia al tinte. Cómo reconocerla, hacer la prueba previa y qué opciones tienes.",
cat="Cuidados",
date="2026-12-14",
sources=[
('Alergia a la parafenilendiamina: diagnóstico y manejo, 2017 (revisión)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5261844'),
('AAD: hábitos que dañan el pelo y cómo evitarlos', 'https://www.aad.org/public/diseases/hair-loss/insider/stop-damage'),
],
body="""
<p>Teñirse el pelo es de lo más habitual: para tapar las canas, para cambiar de look o simplemente porque apetece. La mayoría de las veces no pasa nada, pero a veces, unas horas o un par de días después, aparece picor en el cuero cabelludo, rojez detrás de las orejas o los párpados hinchados. Puede ser una alergia al tinte, y conviene tomársela en serio porque suele empeorar con cada nueva exposición.</p>

<h2>Qué ingrediente suele causar la alergia</h2>
<p>El principal responsable es la <strong>parafenilendiamina</strong>, más conocida como <strong>PPD</strong>. Es un ingrediente de los tintes permanentes, los llamados de oxidación: viene incoloro en un frasco y solo se convierte en color cuando se mezcla con el oxidante (el agua oxigenada del otro frasco). Según DermNet, una referencia de dermatología de Nueva Zelanda, los tonos más oscuros suelen llevar más PPD que los claros.</p>
<p>Un pariente cercano, la <strong>toluen-2,5-diamina</strong> (abreviada PTD), se usa también en muchos tintes, incluidos algunos que se anuncian «sin PPD». Como las dos sustancias se parecen mucho, quien reacciona a una puede reaccionar a la otra.</p>
<p>¿Es frecuente? Una revisión publicada en 2017 en <em>Journal of Asthma and Allergy</em> recopiló estudios de personas con dermatitis a las que se hicieron pruebas de alergia en consultas de dermatología: la mediana de positivos a la PPD fue del 4 % en Europa y algo más alta en Norteamérica. Ojo, esa cifra corresponde a pacientes que ya tenían problemas de piel, no a la población general, en la que es menor.</p>

<h2>Cómo reconocer una reacción al tinte</h2>
<p>La alergia a la PPD es de tipo retardado: no salta en el momento, sino que los síntomas suelen aparecer entre unas horas y unos días después de teñirte. El Servicio Nacional de Salud británico (NHS) indica que pueden tardar hasta 72 horas. Las señales más típicas son:</p>
<ul>
<li><strong>Picor, escozor o sensación de tirantez</strong> en el cuero cabelludo.</li>
<li><strong>Rojez, granitos o pequeñas ampollas</strong>, sobre todo en la línea del nacimiento del pelo, la nuca y detrás de las orejas. En pieles oscuras, la zona puede verse más oscura, morada o grisácea en lugar de roja.</li>
<li><strong>Párpados hinchados o con picor</strong>, a veces el primer signo, porque la piel de los párpados es muy fina.</li>
<li>En casos más intensos, <strong>hinchazón de la cara, el cuello o el cuero cabelludo</strong> y ampollas que supuran.</li>
</ul>
<p>No la confundas con la <strong>irritación</strong>: un escozor leve durante la aplicación que se calma al aclarar no suele indicar alergia. La alergia aparece más tarde, se extiende y empeora. Si tienes descamación o picor sin haberte teñido, quizá se trate de otra cosa, como un <a href="cuero-cabelludo-seco.html">cuero cabelludo seco</a> o una <a href="psoriasis-cuero-cabelludo.html">psoriasis</a>.</p>

<h2>La prueba previa: por qué hacerla siempre</h2>
<p>Los fabricantes indican hacer una <strong>prueba de alergia 48 horas antes</strong> de cada coloración, siguiendo las instrucciones del envase. Normalmente consiste en aplicar un poco de la mezcla en una zona pequeña, como detrás de la oreja o en la cara interna del codo, dejarla sin tapar y vigilar si aparece picor, rojez, hinchazón o ampollas en los dos días siguientes. Si notas cualquiera de esas reacciones, no te tiñas con ese producto.</p>
<p>Hazla aunque lleves años usando el mismo tinte. La alergia de contacto se desarrolla con exposiciones repetidas, así que haber tolerado un producto antes no garantiza que lo vayas a seguir tolerando.</p>
<p>Eso sí, la prueba casera tiene límites. La revisión de 2017 citada antes recoge un estudio pequeño (34 personas alérgicas y 49 sin alergia) en el que todas las alérgicas reaccionaron a la prueba abierta, pero los autores advierten de que puede pasar por alto reacciones débiles o que aparecen pasadas las 48 horas. Un resultado negativo reduce el riesgo, pero no lo elimina.</p>

<h2>El riesgo de los tatuajes de «henna negra»</h2>
<p>La henna natural da un tono rojizo anaranjado. La llamada «henna negra» de los tatuajes temporales que se ofrecen en playas, ferias y viajes suele llevar PPD añadida para oscurecerla y que dure más. La Agencia Española de Medicamentos y Productos Sanitarios (AEMPS) recuerda que la PPD no está permitida para aplicarse directamente sobre la piel y advierte de que estos tatuajes pueden causar picor, rojez, cicatrices y una <strong>sensibilización permanente</strong>.</p>
<p>Ese es el gran problema: quien se ha sensibilizado con un tatuaje de henna negra puede tener después una reacción fuerte la primera vez que se tiñe el pelo. Por eso la normativa europea obliga a que los tintes con PPD avisen en el envase de que estos tatuajes aumentan el riesgo de alergia. Si te has hecho uno y tuviste reacción, coméntaselo al dermatólogo antes de teñirte.</p>

<h2>Qué dice la normativa europea</h2>
<p>El Reglamento europeo de cosméticos limita la PPD en los tintes de oxidación al <strong>2 % una vez mezclada</strong> y aplicada en el pelo, y fija el mismo tope para la PTD. Además, el envase debe incluir advertencias como estas:</p>
<ul>
<li>Los tintes capilares pueden causar reacciones alérgicas graves.</li>
<li>No es para menores de 16 años.</li>
<li>No te tiñas si tienes una erupción en la cara, el cuero cabelludo sensible, irritado o dañado, si ya has reaccionado a un tinte o a un tatuaje de henna negra.</li>
<li>No lo uses para teñir cejas ni pestañas.</li>
</ul>

<h2>Si ya has tenido una reacción: alternativas</h2>
<p>La sensibilización a la PPD suele durar toda la vida, así que lo prudente es <strong>no volver a usar tintes permanentes con PPD</strong>. Algunas opciones, siempre con prueba previa:</p>
<ul>
<li><strong>Tintes sin PPD a base de PTD:</strong> según DermNet, alrededor de la mitad de las personas alérgicas a la PPD los toleran. La otra mitad reacciona, así que mejor que lo valore un dermatólogo.</li>
<li><strong>Tintes semipermanentes:</strong> pueden servir a muchas personas, aunque DermNet calcula que en torno a 1 de cada 10 alérgicos a la PPD también reacciona a ellos.</li>
<li><strong>Henna natural pura:</strong> solo da tonos rojizos y no aclara. Comprueba que no lleve PPD ni otros colorantes añadidos.</li>
<li><strong>Dejar las canas a la vista</strong> o hacer reflejos que no tocan el cuero cabelludo.</li>
</ul>
<p>Si sigues tiñéndote, usa guantes, no dejes el tinte más tiempo del indicado, aclara a fondo. Y recuerda que teñir con frecuencia también castiga la fibra: tienes consejos en nuestra guía sobre <a href="puntas-abiertas-pelo-quebradizo.html">puntas abiertas y pelo quebradizo</a> y, si te tiñes por las canas, en <a href="canas-por-que-salen.html">por qué salen las canas</a>.</p>

<h2>Cuándo consultar</h2>
<ul>
<li><strong>Llama al 112 o acude a urgencias</strong> si notas hinchazón de labios, lengua o garganta, dificultad para respirar o tragar, mareo intenso o desmayo. Son raras, pero urgentes.</li>
<li><strong>Ve al médico</strong> si la cara o los párpados se hinchan mucho, aparecen ampollas extensas o los síntomas empeoran o no mejoran en unos días.</li>
<li><strong>Pide cita con el dermatólogo</strong> si has tenido una reacción y quieres saber qué puedes usar. Puede hacerte unas pruebas epicutáneas (parches con pequeñas cantidades de alérgenos que se leen a los pocos días) para confirmar a qué eres alérgico.</li>
</ul>
<p>Ante los primeros síntomas, lava bien el pelo y el cuero cabelludo con un champú suave, no te apliques remedios caseros sobre la piel irritada y, si las molestias son leves, pregunta en la farmacia.</p>
""",
),
dict(
slug="biotina-para-el-pelo",
title="Biotina para el pelo: qué dice la evidencia antes de tomarla",
short="Biotina",
desc="La biotina es el suplemento estrella contra la caída, pero ¿funciona? Qué dicen los estudios, quién puede necesitarla y por qué altera algunos análisis.",
cat="Alimentación",
date="2026-12-10",
sources=[
('Uso de la biotina para la caída del pelo: revisión de 2017', 'https://pubmed.ncbi.nlm.nih.gov/28879195/'),
('Biotina y caída del pelo: análisis de la evidencia, 2024', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11324195/'),
('¿Es segura la biotina en pacientes de dermatología?', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6219240/'),
('Almohanna y colaboradores, 2019. Vitaminas y minerales en la caída del pelo (revisión)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6380979/'),
],
body="""
<p>Si alguna vez has buscado algo para frenar la caída del pelo, seguro que te has topado con la biotina. Aparece en casi todos los suplementos «para pelo, piel y uñas» y se recomienda en foros y redes como si fuera la solución definitiva. La realidad es bastante más modesta: la biotina es imprescindible para el cuerpo, pero tomarla en pastillas solo ayuda al pelo en situaciones muy concretas. Y tiene un efecto secundario poco conocido que conviene saber antes de empezar.</p>

<h2>Qué es la biotina y para qué la usa el cuerpo</h2>
<p>La biotina, también llamada vitamina B7 (o vitamina H en textos antiguos), es una vitamina del grupo B que se disuelve en agua. Funciona como ayudante de varias enzimas que intervienen en el metabolismo de las grasas, los hidratos de carbono y las proteínas. Como el cuerpo no puede fabricarla en cantidad suficiente, hay que obtenerla con la dieta.</p>
<p>La buena noticia es que se necesita muy poca. La Autoridad Europea de Seguridad Alimentaria (EFSA) fija una <strong>ingesta adecuada de 40 microgramos al día</strong> para adultos, también durante el embarazo, y de unos 45 microgramos durante la lactancia. Son cantidades que una dieta variada cubre sin esfuerzo.</p>

<h2>Dónde se encuentra en la alimentación</h2>
<p>La biotina está repartida en muchos alimentos, aunque en cantidades pequeñas. Según la ficha de la Oficina de Suplementos Dietéticos de los Institutos Nacionales de Salud de EE. UU. (NIH), algunas de las mejores fuentes son:</p>
<ul>
<li><strong>Hígado:</strong> es la fuente más concentrada; una ración de unos 85 gramos de hígado de ternera cocinado aporta alrededor de 30 microgramos.</li>
<li><strong>Huevo cocinado:</strong> un huevo entero aporta unos 10 microgramos.</li>
<li><strong>Pescado</strong> como el salmón.</li>
<li><strong>Semillas y frutos secos</strong>, como las pipas de girasol o las almendras.</li>
</ul>
<p>Un detalle curioso: la clara de huevo <em>cruda</em> contiene avidina, una proteína que se une a la biotina e impide que se absorba. Al cocinar el huevo, la avidina se desactiva y deja de ser un problema.</p>
<p>Si quieres repasar el resto de nutrientes que influyen en el cabello, tienes más información en nuestra guía de <a href="alimentacion-pelo-sano.html">vitaminas y alimentos para un pelo sano</a>.</p>

<h2>Lo que dicen los estudios sobre biotina y caída del pelo</h2>
<p>La falta de biotina puede hacer que el pelo se caiga, y de ahí viene la fama del suplemento. El problema es dar el salto contrario: que tomar más biotina haga crecer más pelo en alguien que ya tiene suficiente.</p>
<p>En 2017, una revisión publicada en la revista <em>Skin Appendage Disorders</em> buscó todos los casos publicados en los que la biotina había mejorado el pelo o las uñas. Encontró solo <strong>18 casos</strong>, y todos tenían una causa de fondo: enfermedades hereditarias que impiden aprovechar la biotina, el llamado síndrome del pelo impeinable (un trastorno raro de la infancia), uñas frágiles o una carencia provocada por la dieta o por un medicamento. Los autores concluyeron que <strong>no hay ensayos clínicos que demuestren que la biotina sirva para el pelo en personas sanas</strong>.</p>
<p>A menudo se cita otro estudio, de 2016, que midió la biotina en sangre de 541 mujeres que consultaban por caída del pelo y encontró niveles bajos en un 38 %. Tiene limitaciones importantes: no había un grupo de comparación sin caída, solo una minoría tenía un motivo claro para la carencia y muchas presentaban otros problemas del cuero cabelludo que también podían explicar la caída. No demuestra que la biotina fuera la causa ni que suplementarla resolviera el problema.</p>
<p><strong>Nivel de evidencia: limitado.</strong> La biotina funciona cuando hay una carencia real, pero no hay pruebas de que ayude al pelo de quien ya la obtiene con la dieta.</p>

<h2>Quién puede tener una carencia de verdad</h2>
<p>La deficiencia de biotina es rara en personas sanas que comen de forma variada. Los organismos sanitarios señalan algunos grupos con más riesgo:</p>
<ul>
<li>Personas con <strong>deficiencia de biotinidasa</strong>, una enfermedad hereditaria poco frecuente que se suele detectar en la prueba del talón del recién nacido.</li>
<li>Personas con <strong>consumo excesivo de alcohol</strong> mantenido, porque el alcohol dificulta su absorción.</li>
<li><strong>Embarazo y lactancia</strong>: una parte de las embarazadas desarrolla una carencia leve aunque coma bien. Aun así, la caída del pelo tras el parto suele tener otra explicación, como contamos en el artículo sobre <a href="caida-del-pelo-posparto.html">la caída del pelo posparto</a>.</li>
<li>Quienes toman durante mucho tiempo <strong>algunos antiepilépticos</strong>, que se han asociado a niveles más bajos.</li>
</ul>
<p>Además de la caída del pelo, la carencia suele dar otras señales: una erupción roja y descamativa alrededor de los ojos, la nariz y la boca, uñas frágiles, conjuntivitis, cansancio o síntomas neurológicos. Que solo notes más pelo en el cepillo, sin nada más, apunta más bien a otras causas.</p>

<h2>Un riesgo poco conocido: puede falsear tus análisis</h2>
<p>Aunque no se ha descrito toxicidad por tomar biotina, sí tiene un efecto que preocupa a los médicos: <strong>interfiere con muchos análisis de sangre</strong>. Numerosas pruebas de laboratorio utilizan la biotina como parte de su mecanismo, y si tienes mucha en sangre los resultados pueden salir falsamente altos o bajos.</p>
<p>La agencia estadounidense del medicamento (FDA) ha advertido de este problema en varias ocasiones. Entre las pruebas afectadas están las de <strong>tiroides</strong>, donde la biotina puede simular un hipertiroidismo que no existe, y la de <strong>troponina</strong>, que se usa para diagnosticar un infarto: la FDA recibió notificaciones de resultados falsamente normales, incluido un fallecimiento. El Instituto Federal Alemán de Evaluación de Riesgos (BfR) también recomienda informar siempre al médico o al laboratorio si tomas biotina, ya sea ahora o en los días previos.</p>
<p>Por eso, si tomas un suplemento con biotina, díselo a tu médico antes de cualquier análisis y pregúntale si conviene dejarlo unos días antes.</p>

<h2>Entonces, ¿merece la pena tomarla?</h2>
<p>Para la mayoría de las personas con caída, probablemente no. Las causas más frecuentes de caída son otras: la alopecia de origen hormonal y genético, el <a href="efluvio-telogeno-estres.html">efluvio telógeno</a> tras un estrés, una enfermedad o una dieta estricta, o la falta de hierro, que sí es frecuente y que explicamos en <a href="hierro-ferritina-caida-del-pelo.html">hierro, ferritina y caída del pelo</a>. Tomar biotina «por si acaso» puede retrasar que se busque la causa real.</p>
<p>Si quieres cuidar tu pelo desde la alimentación, apuesta por una dieta variada con proteína suficiente, huevos, legumbres, pescado y frutos secos. Y si aun así te planteas un suplemento, consúltalo antes con un profesional sanitario. Puedes leer más sobre creencias populares en nuestro artículo de <a href="mitos-sobre-el-pelo.html">mitos sobre el pelo</a>.</p>

<h2>Cuándo consultar al dermatólogo</h2>
<ul>
<li>Si la caída dura más de tres meses o notas que el pelo clarea de forma visible.</li>
<li>Si aparecen zonas sin pelo, picor intenso, descamación o lesiones en el cuero cabelludo.</li>
<li>Si la caída va acompañada de cansancio, cambios de peso, problemas en la piel o en las uñas.</li>
<li>Si estás embarazada, en lactancia o tomas medicación habitual y piensas tomar un suplemento.</li>
</ul>
<p>El dermatólogo puede valorar el tipo de caída y, si lo ve necesario, pedir análisis para descartar carencias o problemas hormonales. En nuestra guía sobre <a href="caida-del-cabello-causas.html">las causas de la caída del cabello</a> tienes un repaso de los tipos más habituales.</p>
""",
),
dict(
slug="canas-por-que-salen",
title="Canas: por qué salen y qué puedes hacer",
short="Canas",
desc="Por qué el pelo pierde su color, qué papel tienen la genética, el estrés y algunas carencias, y qué opciones reales existen para cuidarlas o cubrirlas.",
cat="Problemas",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Encanecimiento prematuro: revisión', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6290285/'),
('Rosenberg y colaboradores, 2021. Canas, reversión y estrés en humanos (eLife)', 'https://elifesciences.org/articles/67437'),
('Tabaco y encanecimiento prematuro: estudio con 207 personas', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3673399/'),
('Almohanna y colaboradores, 2019. Vitaminas y minerales en la caída del pelo (revisión)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6380979/'),
],
body="""
<p>La primera cana suele llegar por sorpresa y casi siempre con preguntas: ¿por qué ahora?, ¿es por el estrés?, ¿si me la arranco saldrán más? Las canas son un proceso natural, pero entender cómo se forman ayuda a separar los mitos de lo que sí se puede hacer.</p>

<h2>De dónde sale el color del pelo</h2>
<p>El color del cabello lo aportan los <strong>melanocitos</strong>, unas células situadas en el bulbo del folículo que fabrican melanina y la transfieren al pelo mientras crece. Hay dos tipos principales de melanina: la eumelanina, que da tonos castaños y negros, y la feomelanina, responsable de los tonos rojizos y rubios. La mezcla de ambas define tu color.</p>
<p>Con los años, las células madre que reponen los melanocitos se van agotando. El folículo sigue produciendo pelo, pero sin pigmento. Ese pelo no es realmente blanco: es transparente, y la forma en que refleja la luz hace que lo veamos blanco o gris. Además, al no tener pigmento, suele tener una textura algo diferente, más rígida o rebelde.</p>

<h2>Por qué unas personas encanecen antes que otras</h2>
<ul>
<li><strong>Genética:</strong> es el factor principal. Si tus padres encanecieron pronto, es probable que a ti te ocurra algo parecido.</li>
<li><strong>Origen étnico:</strong> de media, las personas de piel clara empiezan a encanecer antes que las de origen asiático o africano.</li>
<li><strong>Edad:</strong> lo habitual es que las primeras canas aparezcan entre los 30 y los 40 años. Se habla de encanecimiento prematuro cuando aparecen mucho antes, en la infancia o la adolescencia.</li>
</ul>

<h2>¿El estrés produce canas?</h2>
<p>Durante mucho tiempo fue una creencia popular sin pruebas, pero en 2020 un estudio en ratones publicado en la revista <em>Nature</em> mostró que el estrés agudo activa el sistema nervioso simpático y puede agotar las células madre de los melanocitos, provocando canas. Es una pista interesante, aunque se hizo en animales y no explica por sí sola el encanecimiento humano, que sigue dependiendo sobre todo de la genética.</p>
<p>El <strong>tabaco</strong> también se asocia a canas más tempranas. En un estudio jordano con 207 personas, fumaba el 40 % de quienes tenían canas antes de los 30 años, frente al 25 % del resto. Es una asociación: ese tipo de estudio no demuestra que el tabaco sea la causa.</p>

<h2>Cuándo conviene descartar otras causas</h2>
<p>Si las canas aparecen muy pronto o de forma brusca, merece la pena comentarlo con el médico. Algunas situaciones se han relacionado con el encanecimiento prematuro:</p>
<ul>
<li>Déficit de vitamina B12, por ejemplo en dietas veganas sin suplementar o en la anemia perniciosa.</li>
<li>Alteraciones de la tiroides.</li>
<li>Vitíligo, que destruye melanocitos de la piel y también puede afectar al pelo.</li>
<li>Alopecia areata: al recuperarse una placa, el pelo puede salir blanco durante un tiempo.</li>
</ul>
<p>Cuando la causa es una carencia y se corrige, en algunos casos el color puede recuperarse en parte. En el encanecimiento por edad o genética, en cambio, no hay ningún tratamiento que devuelva el pigmento de forma demostrada.</p>

<h2>Arrancar canas: lo que pasa de verdad</h2>
<p>Arrancar una cana no hace que salgan más: de cada folículo vuelve a crecer un solo pelo, y será cano igualmente. El problema es otro: arrancarlas de forma repetida puede dañar el folículo y, con el tiempo, hacer que deje de producir pelo. Si te molestan, es mejor cortarlas a ras con unas tijeras pequeñas.</p>

<h2>Cómo cuidar el pelo con canas</h2>
<ul>
<li><strong>Hidratación:</strong> el pelo cano tiende a ser más seco y áspero. Usa acondicionador en cada lavado y una mascarilla semanal.</li>
<li><strong>Tono amarillento:</strong> el sol, el tabaco y algunos productos pueden amarillear las canas. Los champús con pigmentos violetas neutralizan ese tono; úsalos una o dos veces por semana.</li>
<li><strong>Protección solar:</strong> sin pigmento, el pelo está menos protegido frente a la radiación ultravioleta. Un sombrero o productos con filtro ayudan en verano.</li>
</ul>

<h2>Opciones para cubrirlas</h2>
<ul>
<li><strong>Tintes permanentes:</strong> cubren el 100 % de las canas, pero requieren retoques de raíz cada 4 a 6 semanas.</li>
<li><strong>Semipermanentes o tono sobre tono:</strong> más suaves, se van con los lavados y matizan sin cubrir del todo.</li>
<li><strong>Mechas o reflejos:</strong> disimulan la transición y reducen la frecuencia de retoques.</li>
<li><strong>Henna:</strong> es una alternativa vegetal, pero comprueba que sea henna pura. La llamada "henna negra" suele contener parafenilendiamina (PPD) en concentraciones altas y puede causar reacciones alérgicas graves.</li>
<li><strong>Dejarlas al natural:</strong> cada vez más gente opta por lucir sus canas. La transición se hace más llevadera con cortes que eliminen poco a poco el pelo teñido.</li>
</ul>
<p>Antes de cualquier tinte, haz la prueba de alergia que indica el fabricante 48 horas antes, aunque lo hayas usado otras veces.</p>

<h2>¿Puede una cana recuperar su color?</h2>
<p>A veces sí, aunque no como prometen los suplementos. En 2021, un equipo publicó en <em>eLife</em> un método para medir el color a lo largo de un solo pelo, como si fueran los anillos de un árbol. En 14 personas encontró cabellos que habían perdido el pigmento y lo habían recuperado después, dentro del mismo ciclo de crecimiento. Algunos de esos cambios coincidían con periodos en los que la persona decía haber tenido más o menos estrés.</p>
<p>Conviene leerlo con cautela: son muy pocas personas, el estrés lo recordaban ellas mismas y los autores plantean que solo ocurre en pelos que están justo en el umbral de volverse canos. No significa que relajarte vaya a devolver el color a una melena que lleva años blanca.</p>
<h2>¿Son prematuras mis canas?</h2>
<p>La definición depende del origen, y es orientativa:</p>
<div class="scroll"><table class="stack"><thead><tr><th>Origen</th><th>Se consideran prematuras</th><th>Edad media de inicio</th></tr></thead><tbody><tr><td>Personas blancas</td><td>Antes de los 20 años</td><td>Unos 34 años</td></tr><tr><td>Personas negras</td><td>Antes de los 30 años</td><td>Unos 44 años</td></tr><tr><td>Personas asiáticas</td><td>Sin definición consensuada; algunos autores usan los 25</td><td>No indicada en la revisión</td></tr></tbody></table></div>
<h2>Cuándo consultar</h2>
<p>Consulta si las canas aparecen antes de los 20 años, si salen de forma muy rápida o en mechones localizados, o si van acompañadas de cansancio, manchas blancas en la piel o caída de pelo en placas. Si alguna vez notas picor intenso, hinchazón o ampollas tras un tinte, acude a urgencias.</p>
"""),

dict(
slug="alopecia-areata",
title="Alopecia areata: qué es, por qué aparece y cómo se trata",
short="Alopecia areata",
desc="La alopecia areata causa calvas redondas de forma repentina. Te explicamos su origen autoinmune, cómo evoluciona y qué tratamientos existen.",
cat="Problemas",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Comparación de las guías internacionales sobre alopecia areata, 2025', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12429261/'),
('Sharquie y Al-Obaidi, 2002. Zumo de cebolla en la alopecia areata', 'https://pubmed.ncbi.nlm.nih.gov/12126069/'),
],
body="""
<p>Descubrir de repente una calva redonda y lisa, a veces del tamaño de una moneda, es una experiencia muy desconcertante. Lo más frecuente es que se trate de una alopecia areata, una enfermedad común que puede aparecer a cualquier edad y que, en muchos casos, mejora por sí sola.</p>

<h2>Qué es la alopecia areata</h2>
<p>Es una enfermedad <strong>autoinmune</strong>: el sistema de defensa del organismo ataca por error a los folículos pilosos en fase de crecimiento. El folículo no se destruye, solo se "apaga", y por eso el pelo puede volver a crecer.</p>
<p>Se calcula que alrededor del 2 % de la población la padecerá en algún momento de su vida. Afecta por igual a hombres y mujeres, y es frecuente que empiece en la infancia o en la juventud.</p>

<h2>Cómo se reconoce</h2>
<ul>
<li>Una o varias <strong>placas redondas u ovaladas</strong> sin pelo, con la piel lisa y de aspecto normal, sin descamación ni cicatriz.</li>
<li>Suele aparecer en el cuero cabelludo, pero también en la barba, las cejas o las pestañas.</li>
<li>En el borde de la placa pueden verse pelos cortos que se estrechan hacia la raíz, llamados "pelos en signo de exclamación".</li>
<li>A veces hay un leve hormigueo o picor antes de que aparezca la calva.</li>
<li>Algunas personas presentan pequeños hoyuelos o estrías en las uñas.</li>
</ul>

<h2>Tipos y evolución</h2>
<p>La forma más común es la <strong>alopecia areata en placas</strong>, con una o pocas calvas. Con menos frecuencia, la pérdida se extiende a todo el cuero cabelludo (alopecia total) o a todo el vello corporal (alopecia universal). También existe una forma difusa que se confunde con otros tipos de caída.</p>
<p>La evolución es difícil de predecir. Muchas placas aisladas se repueblan solas en meses, a veces con pelo blanco al principio que después recupera el color. Pero la enfermedad puede reaparecer en otro momento. Las formas extensas, la aparición en la infancia y la afectación de la nuca suelen tener peor pronóstico.</p>

<h2>Por qué aparece</h2>
<p>No se conoce una causa única. Influyen:</p>
<ul>
<li><strong>Genética:</strong> es más frecuente si hay familiares afectados.</li>
<li><strong>Otras enfermedades autoinmunes:</strong> se asocia con más frecuencia a problemas de tiroides, vitíligo, dermatitis atópica o asma.</li>
<li><strong>Desencadenantes:</strong> muchas personas relacionan el inicio con un episodio de estrés o una infección, aunque no siempre se identifica.</li>
</ul>
<p>No es contagiosa y no se debe a ningún producto capilar ni a falta de higiene.</p>

<h2>Diagnóstico</h2>
<p>El dermatólogo suele diagnosticarla por su aspecto, ayudándose de la tricoscopia, una lupa que amplía el cuero cabelludo. Puede pedir un análisis de sangre para revisar la tiroides o el hierro, y en casos dudosos, una biopsia. Es importante descartar otras causas de calvas, como la tiña o las alopecias cicatriciales.</p>

<h2>Tratamientos disponibles</h2>
<p>El tratamiento lo decide el dermatólogo según la extensión, la edad y el tiempo de evolución. Entre las opciones habituales están:</p>
<ul>
<li><strong>Corticoides</strong> en inyección dentro de la placa o aplicados sobre la piel, muy usados en las formas localizadas.</li>
<li><strong>Inmunoterapia tópica</strong>, que provoca una reacción controlada en la piel para "distraer" al sistema inmune.</li>
<li><strong>Minoxidil</strong> como apoyo para estimular el crecimiento.</li>
<li><strong>Inhibidores de JAK</strong>, una familia de fármacos orales aprobados en los últimos años para la alopecia areata grave, que han supuesto un avance importante en los casos extensos. Necesitan receta y seguimiento: la Agencia Europea de Medicamentos pide reservarlos para cuando no haya alternativa adecuada en mayores de 65 años, fumadores y personas con más riesgo cardiovascular o de cáncer.</li>
</ul>
<p>Ningún remedio casero ha demostrado curar la alopecia areata. El zumo de cebolla aparece a menudo en internet por un estudio de 2002 con solo 38 personas; es una evidencia muy limitada y no debe retrasar la consulta.</p>

<h2>El impacto emocional</h2>
<p>Aunque no afecta a la salud general, la alopecia areata puede tener un gran impacto en la autoestima, sobre todo en niños y adolescentes. Hablarlo, buscar apoyo psicológico si hace falta y contactar con asociaciones de pacientes ayuda mucho. Pelucas, prótesis capilares, micropigmentación de cejas o pañuelos son opciones válidas mientras el pelo se recupera o si se prefiere no tratar.</p>

<h2>Qué preguntar en la consulta</h2>
<p>La primera visita se aprovecha más si llevas fotos fechadas de la placa, una lista de tus enfermedades y las de tu familia, y estas preguntas:</p>
<ul>
<li>¿Seguro que es alopecia areata y no una tiña u otra causa?</li>
<li>¿Qué porcentaje del cuero cabelludo está afectado? Los dermatólogos lo miden con una escala llamada SALT, que va de 0 (sin pérdida) a 100 (pérdida total), y ayuda a decidir el tratamiento.</li>
<li>¿Es razonable esperar o conviene tratar ya?</li>
<li>¿Qué efectos adversos tiene la opción que me propones y cuándo sabremos si funciona?</li>
</ul>
<h2>Esperar o tratar: por qué cuesta valorar los remedios</h2>
<p>Una comparación de guías internacionales publicada en 2025 recoge que entre el 34 y el 50 % de los pacientes se recupera de forma espontánea durante el primer año. Es una buena noticia, y también explica por qué tantos remedios parecen funcionar: si una de cada dos o tres personas mejora sin hacer nada, un testimonio no demuestra que la loción o el zumo hicieran algo. Para saberlo hace falta comparar con un grupo sin tratar.</p>
<h2>Cuándo consultar</h2>
<p>Pide cita con el dermatólogo en cuanto veas una calva nueva, sobre todo si hay varias, si crecen rápido, si afectan a cejas o pestañas, o si la piel de la zona está roja, descamada o con cicatriz. Cuanto antes se valore, más opciones de tratamiento hay.</p>
"""),

dict(
slug="caida-del-pelo-posparto",
title="Caída del pelo después del parto: por qué ocurre y cuánto dura",
short="Caída posparto",
desc="Perder mucho pelo a los pocos meses de dar a luz es muy frecuente. Te contamos por qué pasa, cuánto suele durar y qué puedes hacer mientras se recupera.",
cat="Problemas",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Caída posparto: cuestionario a 331 mujeres de Tokio', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10846762/'),
('Mirallas y Grimalt, 2016. Revisión crítica del efluvio posparto', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4908443/'),
('Efluvio telógeno: revisión de 2019', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6709511/'),
],
body="""
<p>Durante el embarazo muchas mujeres disfrutan de un pelo más abundante y brillante. Unos meses después del parto, de repente, empiezan a ver mechones en el cepillo y en la ducha. Asusta, pero es una situación muy común y, en la gran mayoría de los casos, temporal.</p>

<h2>Por qué el pelo cambia en el embarazo</h2>
<p>Los niveles altos de estrógenos durante el embarazo alargan la fase de crecimiento del pelo (anágena). Muchos pelos que deberían haber caído siguen en la cabeza, por eso la melena parece más densa.</p>

<h2>Qué pasa después del parto</h2>
<p>Tras el parto, las hormonas vuelven rápidamente a sus niveles habituales. Todos esos pelos que se habían "retrasado" pasan a la vez a la fase de reposo (telógena) y, unos tres meses después, se caen casi al mismo tiempo. Es un tipo de <a href="efluvio-telogeno-estres.html">efluvio telógeno</a> que se conoce como efluvio posparto.</p>
<p>Suele empezar entre el segundo y el cuarto mes después del parto y se nota sobre todo en las sienes y alrededor de la frente. No se pierde más pelo del que se tenía antes del embarazo: se pierde, de golpe, el que se había acumulado.</p>

<h2>Cuánto dura</h2>
<p>La caída intensa suele durar unos meses y la mayoría de las mujeres recuperan su volumen habitual hacia el primer año del bebé. Al principio aparecen pelitos cortos en la línea de la frente, señal de que los folículos ya están produciendo pelo nuevo.</p>
<p>Puede repetirse en embarazos posteriores.</p>

<h2>Factores que pueden empeorarla</h2>
<ul>
<li><strong>Déficit de hierro:</strong> es frecuente tras el embarazo y el parto, sobre todo si hubo pérdida de sangre. Puede prolongar la caída.</li>
<li><strong>Tiroides:</strong> la tiroiditis posparto afecta a una parte de las mujeres en el primer año y puede causar caída, cansancio y cambios de ánimo.</li>
<li><strong>Falta de sueño, estrés y alimentación irregular</strong>, muy habituales en los primeros meses de crianza.</li>
</ul>

<h2>Qué puedes hacer</h2>
<ol>
<li><strong>Tener paciencia:</strong> es un proceso que se corrige solo. Saberlo reduce mucho la angustia.</li>
<li><strong>Comer bien:</strong> proteína suficiente, alimentos ricos en hierro y, si tu médico lo indica, seguir con los suplementos del embarazo. Lee más en <a href="alimentacion-pelo-sano.html">alimentación para un pelo sano</a>.</li>
<li><strong>Tratar el pelo con suavidad:</strong> peinados sueltos, gomas sin metal, desenredar con cuidado y reducir el calor de planchas y secadores.</li>
<li><strong>Un buen corte:</strong> un corte con algo de capas o un largo algo menor disimula la pérdida de volumen en las sienes.</li>
<li><strong>Productos voluminizadores</strong> y champús suaves ayudan a que el pelo parezca más denso mientras se recupera.</li>
<li><strong>Seguir lavándolo con normalidad:</strong> lavar el pelo no aumenta la caída; los pelos que salen ya estaban sueltos.</li>
</ol>
<p>Si estás dando el pecho, consulta con tu médico o farmacéutico antes de usar cualquier tratamiento anticaída o suplemento.</p>

<h2>Lo que no merece la pena</h2>
<p>No hay pruebas de que los suplementos "para el pelo" acorten un efluvio posparto si no tienes ninguna carencia. Tampoco tiene sentido cortarse el pelo muy corto pensando que así se caerá menos: la caída ocurre en la raíz, no depende del largo.</p>

<h2>Un calendario orientativo</h2>
<p>En 2023 se publicó una encuesta a 331 mujeres que habían dado a luz en dos centros de Tokio. Nueve de cada diez habían notado al menos algo de caída. Estos fueron los tiempos medios:</p>
<div class="scroll"><table class="stack"><thead><tr><th>Momento</th><th>Media tras el parto</th></tr></thead><tbody><tr><td>Empieza a notarse</td><td>2,9 meses</td></tr><tr><td>Punto máximo</td><td>5,1 meses</td></tr><tr><td>Termina</td><td>8,1 meses</td></tr></tbody></table></div>
<p>Son medias de una encuesta en la que respondió una de cada cinco mujeres, y es posible que contestaran más las que tenían caída. Úsalas como referencia, no como plazo exacto.</p>
<h2>Lo que la ciencia todavía discute</h2>
<p>Aunque casi todas las guías lo dan por hecho, una revisión de 2016 señaló que solo dos estudios pequeños habían medido la caída posparto y que no demostraban con claridad que se pierda más pelo que en el embarazo. Sus autores no niegan lo que cuentan las mujeres: dicen que falta investigación de calidad.</p>
<p>Con la <strong>lactancia</strong> pasa algo parecido. En la encuesta japonesa, dar el pecho más de seis meses se asoció a notar más caída, pero un cuestionario no puede probar que sea la causa. No es motivo para dejar una lactancia que va bien.</p>
<h2>Cuándo consultar</h2>
<p>Comenta la caída con tu médico si dura más allá del primer año tras el parto, si notas zonas sin pelo, si la raya se ensancha de forma progresiva o si va acompañada de cansancio intenso, palpitaciones, cambios de peso o tristeza persistente. Un análisis de sangre con hierro, ferritina y tiroides suele aclarar mucho.</p>
"""),

dict(
slug="psoriasis-cuero-cabelludo",
title="Psoriasis en el cuero cabelludo: cómo reconocerla y cuidarla",
short="Psoriasis capilar",
desc="La psoriasis del cuero cabelludo se confunde a menudo con caspa. Te explicamos cómo diferenciarlas, qué cuidados ayudan y cuándo hace falta tratamiento médico.",
cat="Problemas",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Psoriasis del cuero cabelludo: revisión de tratamientos, 2021', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8163911/'),
('AAD: tratamientos de la psoriasis del cuero cabelludo', 'https://www.aad.org/public/diseases/psoriasis/treatment/genitals/scalp-shampoo'),
('AAD: ¿cuero cabelludo seco o algo más?', 'https://www.aad.org/public/everyday-care/hair-scalp-care/scalp/dry-scalp-conditions'),
],
body="""
<p>Escamas gruesas, picor y placas rojas que asoman por la frente o detrás de las orejas. Muchas personas creen que tienen una caspa muy rebelde cuando en realidad se trata de psoriasis. Distinguirlas es importante, porque el tratamiento no es el mismo.</p>

<h2>Qué es la psoriasis</h2>
<p>La psoriasis es una enfermedad inflamatoria crónica de la piel, de origen inmunitario, en la que las células de la piel se renuevan mucho más rápido de lo normal. Se acumulan formando placas engrosadas, rojas y cubiertas de escamas blanquecinas o plateadas.</p>
<p>No es contagiosa. Tiene un componente genético y evoluciona en brotes, con épocas mejores y peores. El cuero cabelludo es una de las zonas que se afectan con más frecuencia: según una revisión de 2021, está implicado en torno al 80 % de los casos.</p>

<h2>Psoriasis o caspa: cómo diferenciarlas</h2>
<ul>
<li><strong>Placas bien delimitadas:</strong> en la psoriasis, las zonas afectadas tienen un borde nítido; en la caspa, la descamación es más difusa.</li>
<li><strong>Escamas:</strong> gruesas, secas y plateadas en la psoriasis; más finas, a veces amarillentas y grasientas en la <a href="caspa-dermatitis-seborreica.html">dermatitis seborreica</a>.</li>
<li><strong>Más allá del pelo:</strong> la psoriasis suele sobrepasar la línea del cabello hacia la frente, la nuca o las orejas.</li>
<li><strong>Otras zonas:</strong> placas en codos, rodillas o zona lumbar, o uñas con hoyuelos o manchas amarillentas, orientan a psoriasis.</li>
</ul>
<p>A veces ambas se mezclan y se habla de "sebopsoriasis". El diagnóstico lo confirma el médico.</p>

<h2>Qué empeora los brotes</h2>
<ul>
<li>Estrés emocional.</li>
<li>Frío y aire seco.</li>
<li>Infecciones, como las de garganta.</li>
<li>Rascarse o arrancar las escamas, que puede provocar nuevas lesiones en la zona dañada.</li>
<li>Tabaco y alcohol.</li>
<li>Algunos medicamentos; coméntalo con tu médico si notas empeoramiento tras empezar uno nuevo.</li>
</ul>

<h2>Cuidados diarios que ayudan</h2>
<ol>
<li><strong>No arranques las escamas.</strong> Ablándalas primero con un aceite o una loción y retíralas con suavidad al lavar.</li>
<li><strong>Champús específicos:</strong> los que llevan ácido salicílico ayudan a despegar las escamas, y los de alquitrán de hulla (brea), menos usados hoy, pueden aliviar el picor. Pregunta en la farmacia cuál te conviene. Se aplican en el cuero cabelludo y se dejan actuar unos minutos.</li>
<li><strong>Peina con cuidado</strong>, con un peine de púas anchas y sin rascar la piel.</li>
<li><strong>Evita el calor excesivo</strong> del secador cerca de la piel.</li>
<li><strong>Lava con agua templada</strong> y seca bien la piel.</li>
</ol>

<h2>Tratamiento médico</h2>
<p>Cuando los cuidados no bastan, el dermatólogo dispone de tratamientos eficaces: lociones, espumas o champús con corticoides, derivados de la vitamina D y, en las formas extensas o con afectación de otras zonas, tratamientos sistémicos o biológicos. Es importante seguir la pauta indicada y no usar corticoides por tu cuenta durante largos periodos.</p>

<h2>¿La psoriasis hace caer el pelo?</h2>
<p>Durante un brote intenso puede caer algo de pelo en las placas, sobre todo si se rascan o se arrancan las escamas. Esta caída suele ser temporal y el pelo vuelve a crecer cuando la inflamación se controla.</p>

<h2>Por qué el tratamiento falla a veces en casa</h2>
<p>El cuero cabelludo es incómodo de tratar: el pelo se interpone, los productos manchan o engrasan y es fácil abandonar. Estos detalles ayudan:</p>
<ul>
<li><strong>Llega a la piel.</strong> Separa el pelo por rayas y aplica la loción sobre la placa, no sobre el cabello.</li>
<li><strong>Primero la escama.</strong> Si es gruesa, el medicamento no penetra. El ácido salicílico se usa para ablandarla.</li>
<li><strong>Pide otro formato.</strong> Hay champús, espumas, lociones y geles. Si uno te resulta imposible de usar, dilo: cambiar de formato es mejor que dejarlo.</li>
<li><strong>Cuidado con la brea.</strong> Puede teñir el pelo claro y aumenta la sensibilidad al sol.</li>
<li><strong>No frotes.</strong> Rascar o restregar la piel puede empeorar las placas.</li>
</ul>
<h2>Tres problemas que se confunden</h2>
<div class="scroll"><table class="stack"><thead><tr><th></th><th>Psoriasis</th><th>Caspa</th><th>Tiña</th></tr></thead><tbody><tr><td>Escama</td><td>Gruesa y plateada</td><td>Fina, blanca o amarillenta</td><td>Placas con descamación</td></tr><tr><td>Pelo</td><td>Puede caer de forma temporal</td><td>No suele caer</td><td>Pelos rotos o zonas sin pelo</td></tr><tr><td>¿Se contagia?</td><td>No</td><td>No</td><td>Sí</td></tr><tr><td>Más típico en</td><td>Adultos</td><td>Adultos</td><td>Niños de 5 a 14 años</td></tr></tbody></table></div>
<p>La tiña necesita antifúngicos con receta, así que una placa con pelos rotos en un niño debe verla el pediatra.</p>
<h2>Cuándo consultar</h2>
<p>Consulta si sospechas psoriasis, si la descamación no mejora con un champú anticaspa usado durante 4 semanas, si hay placas en otras partes del cuerpo, si te duelen o hinchan las articulaciones (la psoriasis puede afectarlas) o si el picor afecta a tu descanso o tu estado de ánimo.</p>
"""),

dict(
slug="piojos-como-eliminarlos",
title="Piojos: cómo detectarlos y eliminarlos sin agobios",
short="Piojos",
desc="Cómo se contagian los piojos, cómo revisar la cabeza correctamente y qué tratamientos de farmacia y métodos funcionan para eliminarlos.",
cat="Problemas",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Asociación Española de Pediatría (EnFamilia): piojos', 'https://enfamilia.aeped.es/printpdf/temas-salud/piojos'),
('Centros para el Control de Enfermedades de EE. UU. (CDC): piojos de la cabeza', 'https://www.cdc.gov/lice/about/head-lice.html'),
],
body="""
<p>La nota del colegio avisando de "un caso de piojos en clase" es casi un clásico. Los piojos son muy frecuentes, sobre todo entre niños de 3 a 12 años, y no tienen nada que ver con la higiene. Con un método ordenado se eliminan sin dramas.</p>

<h2>Qué son los piojos</h2>
<p>El piojo de la cabeza es un pequeño insecto sin alas, de unos 2 a 3 milímetros, que vive en el cuero cabelludo y se alimenta de sangre. Las hembras ponen huevos, las <strong>liendres</strong>, que pegan con mucha fuerza al pelo cerca de la raíz. Las liendres eclosionan en 6 a 10 días y las crías tardan entre una y dos semanas en hacerse adultas y poder poner huevos.</p>
<p>No transmiten enfermedades. Su principal molestia es el picor, causado por la reacción a su saliva.</p>

<h2>Cómo se contagian</h2>
<ul>
<li>Sobre todo por <strong>contacto directo cabeza con cabeza</strong>, al jugar, abrazarse o hacerse fotos juntos.</li>
<li>Con menos frecuencia, al compartir peines, gorros o almohadas.</li>
<li>Los piojos <strong>no saltan ni vuelan</strong>, y las mascotas no los transmiten.</li>
<li>Les da igual que el pelo esté limpio o sucio.</li>
</ul>

<h2>Cómo revisar la cabeza</h2>
<p>El método más fiable es la <strong>lendrera sobre el pelo mojado</strong>:</p>
<ol>
<li>Lava el pelo y aplica abundante acondicionador, que inmoviliza a los piojos.</li>
<li>Desenreda con un peine normal.</li>
<li>Pasa una lendrera de púas finas y metálicas desde la raíz hasta las puntas, mechón a mechón.</li>
<li>Limpia la lendrera en un papel blanco después de cada pasada para ver si hay piojos.</li>
</ol>
<p>Fíjate especialmente en la nuca y detrás de las orejas. Una liendre a más de medio centímetro de la raíz casi siempre está vacía o muerta; encontrar un <strong>piojo vivo</strong> es lo que confirma la infestación.</p>

<h2>Tratamientos que funcionan</h2>
<p>En la farmacia hay varias opciones sin receta. Las más usadas son:</p>
<ul>
<li><strong>Dimeticona y otras siliconas:</strong> recubren al piojo y lo asfixian. Actúan de forma física, por lo que los piojos no desarrollan resistencias, y son una alternativa si la permetrina no funciona.</li>
<li><strong>Permetrina:</strong> un insecticida clásico. En algunas zonas los piojos se han vuelto resistentes y funciona peor que antes.</li>
</ul>
<p>Sigue al pie de la letra las instrucciones del envase, sobre todo el tiempo de aplicación. La mayoría de tratamientos recomiendan <strong>repetir a los 7 a 10 días</strong> para eliminar los piojos que salgan de las liendres que hayan sobrevivido. En bebés, embarazadas o personas con problemas de piel, consulta antes con el pediatra o el farmacéutico.</p>
<p>Combinar el tratamiento con el peinado con lendrera cada 2 o 3 días durante dos semanas es la forma más segura de acabar con ellos.</p>

<h2>Lo que no hace falta (o no funciona)</h2>
<ul>
<li><strong>Tratar a toda la familia "por si acaso":</strong> solo hay que tratar a quien tenga piojos vivos, pero conviene revisar a todos.</li>
<li><strong>Usar tratamientos preventivos</strong> sin tener piojos: no evitan el contagio y favorecen las resistencias.</li>
<li><strong>Remedios como vinagre, mayonesa o aceites esenciales:</strong> no tienen evidencia suficiente, y algunos aceites pueden irritar.</li>
<li><strong>Productos para mascotas o insecticidas domésticos:</strong> son peligrosos. Nunca los uses en personas.</li>
<li><strong>Desinfectar toda la casa:</strong> los piojos sobreviven poco tiempo fuera de la cabeza. Basta con lavar a 60 °C la ropa de cama, peines y gorros usados en los dos días anteriores, o guardarlos en una bolsa cerrada durante dos semanas.</li>
</ul>

<h2>Cómo prevenir los contagios</h2>
<ul>
<li>Revisa la cabeza de los niños una vez por semana durante el curso.</li>
<li>Recoger el pelo largo en una trenza o coleta reduce el contacto.</li>
<li>Avisa al colegio si hay un caso, para que otras familias revisen.</li>
</ul>

<h2>Plan de dos semanas</h2>
<div class="scroll"><table class="stack"><thead><tr><th>Día</th><th>Qué hacer</th></tr></thead><tbody><tr><td>1</td><td>Confirma que hay un piojo vivo, aplica el tratamiento según el envase y pasa la lendrera. Lava con agua caliente la ropa de cama y las toallas usadas.</td></tr><tr><td>2 a 6</td><td>Revisa la cabeza a diario y retira a mano lo que encuentres.</td></tr><tr><td>7 a 10</td><td>Repite el tratamiento, tal como indique el producto. Las liendres tardan entre 6 y 10 días en abrirse, y esta segunda vez alcanza a las crías que han salido.</td></tr><tr><td>Hasta el 14</td><td>Sigue revisando. Si aún ves piojos vivos, consulta en la farmacia o al pediatra antes de repetir por tu cuenta.</td></tr></tbody></table></div>
<h2>¿Tiene que quedarse en casa?</h2>
<p>No. La Asociación Española de Pediatría indica que no se debe prohibir la asistencia al colegio y que el niño puede volver tras el tratamiento. Los CDC de Estados Unidos coinciden: puede terminar la jornada, tratarse en casa y regresar, aunque queden liendres.</p>
<h2>Por qué parece que "vuelven"</h2>
<ul>
<li>No se repitió el tratamiento y nacieron las crías.</li>
<li>Se aplicó poco producto o menos tiempo del indicado.</li>
<li>Hay otro contagio, porque nadie revisó a los hermanos o amigos cercanos.</li>
<li>Lo que se ve son liendres vacías, no piojos. A más de medio centímetro de la raíz casi siempre están vacías o muertas.</li>
</ul>
<h2>Cuándo consultar</h2>
<p>Consulta con el pediatra o el médico si después de dos tratamientos bien hechos sigue habiendo piojos vivos, si la piel tiene heridas, costras o supura por el rascado, o si se trata de un bebé menor de dos años.</p>
"""),

dict(
slug="cuidar-el-pelo-rizado",
title="Cómo cuidar el pelo rizado: rutina paso a paso",
short="Pelo rizado",
desc="El pelo rizado tiende a la sequedad y al frizz. Te explicamos por qué y cómo lavarlo, hidratarlo, definirlo y protegerlo para que luzca sano.",
cat="Cuidados",
date="2026-12-07",
updated="2026-12-26",
sources=[
('AAD: cuidados del pelo rizado', 'https://www.aad.org/public/everyday-care/hair-scalp-care/hair/curly-hair-care'),
('AAD: hábitos que dañan el pelo y cómo evitarlos', 'https://www.aad.org/public/diseases/hair-loss/insider/stop-damage'),
('Ventajas e inconvenientes de los acondicionadores limpiadores (revisión)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6489037/'),
],
body="""
<p>El pelo rizado tiene fama de difícil, pero en realidad solo necesita una rutina distinta a la del pelo liso. Muchos de los "problemas" del rizo, como el frizz o la falta de definición, se deben a usar los mismos productos y técnicas que en un pelo liso.</p>

<h2>Por qué el pelo rizado es diferente</h2>
<p>La forma del rizo depende de la forma del folículo: cuanto más curvado y ovalado es, más rizado sale el pelo. Esa forma tiene consecuencias:</p>
<ul>
<li><strong>Más sequedad:</strong> el sebo del cuero cabelludo baja con dificultad por un tallo lleno de curvas, así que medios y puntas reciben poca grasa protectora.</li>
<li><strong>Más fragilidad:</strong> en cada curva la fibra es algo más débil y se rompe con más facilidad al peinarla.</li>
<li><strong>Más frizz:</strong> cuando la cutícula está abierta o el pelo está seco, absorbe humedad del ambiente y se encrespa.</li>
</ul>

<h2>Lavado: menos frecuencia y más suavidad</h2>
<ul>
<li>Muchas personas con rizos lavan el pelo <strong>una o dos veces por semana</strong>. Encuentra tu frecuencia según tu cuero cabelludo; lo explicamos en <a href="cada-cuanto-lavar-el-pelo.html">cada cuánto lavar el pelo</a>.</li>
<li>Usa un <strong>champú suave</strong>, sin sulfatos fuertes, y aplícalo solo en el cuero cabelludo.</li>
<li>Entre lavados puedes hacer un <strong>co-wash</strong>: lavar con un acondicionador limpiador en lugar de champú.</li>
<li>Una o dos veces al mes, un champú algo más limpiador elimina restos de productos acumulados.</li>
</ul>

<h2>Acondicionar y desenredar</h2>
<p>El acondicionador es imprescindible en el pelo rizado. Aplícalo en abundancia sobre el pelo empapado y <strong>desenreda en la ducha</strong>, con los dedos o un peine de púas anchas, empezando por las puntas. Nunca desenredes el rizo en seco con un cepillo: rompe el pelo y deshace la forma.</p>
<p>Una vez por semana, sustituye el acondicionador por una mascarilla nutritiva durante 10 a 20 minutos.</p>

<h2>Definir el rizo</h2>
<ol>
<li>Con el pelo todavía muy mojado, aplica un acondicionador sin aclarado o una crema de rizos.</li>
<li>Si quieres más definición y duración, añade un gel o espuma por encima.</li>
<li>Reparte el producto con la técnica de "estrujar": coge mechones con las manos ahuecadas y apriétalos hacia la raíz.</li>
<li>No toques el pelo mientras se seca, o volverá el frizz.</li>
</ol>

<h2>Secado sin frizz</h2>
<ul>
<li>Sustituye la toalla de rizo por una <strong>camiseta de algodón o una toalla de microfibra</strong>, y presiona en lugar de frotar.</li>
<li>Seca al aire o con un <strong>difusor</strong> a temperatura media, sin mover el pelo.</li>
<li>Cuando esté seco, el gel deja una capa rígida: frota suavemente los mechones entre las manos para soltarla y dar movimiento.</li>
</ul>

<h2>Cuidados nocturnos y entre lavados</h2>
<ul>
<li>Duerme sobre una <strong>funda de satén o seda</strong>, o recoge el pelo en una coleta alta y floja ("piña").</li>
<li>Para refrescar el rizo al día siguiente, humedécelo con un pulverizador de agua y un poco de acondicionador.</li>
<li>Usa gomas de tela sin metal y evita recogidos tirantes.</li>
</ul>

<h2>Calor, tintes y otros cuidados</h2>
<p>El calor de planchas y tenacillas puede alterar el patrón del rizo de forma permanente si se usa a menudo. Si alisas el pelo de forma ocasional, usa siempre protector térmico. Los tintes y sobre todo las decoloraciones resecan más el rizo, así que necesitarás reforzar la hidratación. Lee más en <a href="puntas-abiertas-pelo-quebradizo.html">puntas abiertas y pelo quebradizo</a>.</p>

<h2>Co-wash: qué se sabe</h2>
<p>Lavar solo con acondicionador limpia de forma suave y ayuda a desenredar, así que puede encajar en rizos secos o muy procesados. Pero una revisión sobre estos productos advierte de dos límites: no arrastra bien la acumulación de siliconas o aceites, y no hay datos científicos sobre cada cuánto hacerlo ni sobre su efecto en la salud del cuero cabelludo. Su autora propone añadir un champú clarificante unas dos veces al mes.</p>
<p>Si tienes caspa, el co-wash no sustituye al champú de tratamiento. Aplícalo solo en el cuero cabelludo, respeta el tiempo del envase y usa tu champú hidratante o acondicionador en el resto.</p>
<h2>Tu rizo da pistas: qué cambiar primero</h2>
<div class="scroll"><table class="stack"><thead><tr><th>Si notas…</th><th>Prueba primero</th></tr></thead><tbody><tr><td>Rizo lacio y pesado, raíz apelmazada</td><td>Un lavado clarificante y menos producto en la raíz</td></tr><tr><td>Aspereza y frizz al poco de secar</td><td>Más acondicionador y aplicar la crema con el pelo más mojado</td></tr><tr><td>Pelos cortos rotos en la coronilla</td><td>Dejar de cepillar en seco y revisar gomas y recogidos</td></tr><tr><td>Escamas en la piel</td><td>Lavar más a menudo; espaciar demasiado también las favorece</td></tr></tbody></table></div>
<p>Cambia una sola cosa cada vez y dale dos o tres lavados. Si modificas champú, crema y secado a la vez, no sabrás qué ha funcionado.</p>
<h2>Cuándo consultar</h2>
<p>Si notas que el pelo se rompe mucho, que clarea en la línea de la frente o las sienes, o que el cuero cabelludo pica o se descama aunque cuides tu rutina, consulta con un dermatólogo. Los peinados muy tirantes durante años, como trenzas apretadas o extensiones, pueden causar alopecia por tracción.</p>
"""),

dict(
slug="como-elegir-champu",
title="Cómo elegir el champú adecuado para tu pelo",
short="Elegir champú",
desc="Qué significan los sulfatos, las siliconas o el pH en la etiqueta y cómo elegir champú según tu cuero cabelludo y tu tipo de pelo.",
cat="Cuidados",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Gavazzoni Dias, 2015. Revisión sobre cosmética capilar', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4387693/'),
('Carvalho y colaboradores, 2025. Revisión sobre las siliconas en el cuidado del pelo', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12240587/'),
('Academia Americana de Dermatología (AAD): consejos para un pelo sano', 'https://www.aad.org/public/everyday-care/hair-scalp-care/hair/healthy-hair-tips'),
('Reglamento (UE) 2021/1902, que prohíbe la piritiona de zinc en cosméticos (BOE/DOUE, en español)', 'https://www.boe.es/doue/2021/387/L00120-00125.pdf'),
('Punyani y colaboradores, 2021. Frecuencia de lavado y estado del cuero cabelludo (financiado por Procter & Gamble)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8138261'),
],
body="""
<p>Los lineales de champú pueden abrumar: "sin sulfatos", "con keratina", "detox", "volumen"... La buena noticia es que para elegir bien basta con entender para qué sirve un champú y fijarse en tu cuero cabelludo antes que en las promesas del envase.</p>

<h2>Para qué sirve realmente un champú</h2>
<p>La función principal del champú es <strong>limpiar el cuero cabelludo</strong>: retirar el exceso de sebo, el sudor, las células muertas y los restos de productos. Para eso usa tensioactivos, sustancias que atrapan la grasa y permiten arrastrarla con el agua. El resto de ingredientes sirven para que esa limpieza sea más o menos suave y para dejar el pelo agradable al tacto.</p>
<p>Por eso, el champú se elige pensando sobre todo en la <strong>piel de la cabeza</strong>, y el acondicionador o la mascarilla, en el <strong>largo del pelo</strong>.</p>

<h2>Sulfatos: qué son y cuándo evitarlos</h2>
<p>Los sulfatos más comunes son el lauril sulfato sódico (SLS) y el laureth sulfato sódico (SLES). Limpian con eficacia y hacen mucha espuma. No son "tóxicos", pero pueden resultar demasiado agresivos para algunas personas.</p>
<ul>
<li><strong>Te conviene un champú sin sulfatos</strong> si tienes el cuero cabelludo seco o sensible, el pelo rizado, teñido o muy dañado.</li>
<li><strong>Un champú con sulfatos puede ir bien</strong> si tienes el cuero cabelludo graso o usas muchos productos de peinado.</li>
</ul>
<p>Los champús sin sulfatos usan tensioactivos más suaves, como la cocamidopropil betaína o los glucósidos. Hacen menos espuma, pero limpian igualmente.</p>

<h2>Siliconas: ni buenas ni malas</h2>
<p>Las siliconas (ingredientes que suelen terminar en "-cona" o "-xano", como la dimeticona) recubren el pelo, reducen el frizz y facilitan el peinado. En el champú pueden apelmazar un pelo fino o graso; en el acondicionador o en un sérum para puntas suelen ser muy útiles. Si notas el pelo pesado, alterna de vez en cuando con un champú sin siliconas.</p>

<h2>Champú según tu cuero cabelludo</h2>
<ul>
<li><strong>Graso:</strong> champús equilibrantes o "para uso frecuente", ligeros y sin aceites pesados. Más consejos en <a href="cuero-cabelludo-graso.html">cuero cabelludo graso</a>.</li>
<li><strong>Seco o sensible:</strong> champús suaves, sin sulfatos fuertes ni perfumes intensos. Lee <a href="cuero-cabelludo-seco.html">cuero cabelludo seco</a>.</li>
<li><strong>Con caspa:</strong> champús con principios activos como ketoconazol, ciclopirox o sulfuro de selenio. Te lo explicamos en <a href="caspa-dermatitis-seborreica.html">caspa</a>.</li>
<li><strong>Normal:</strong> prácticamente cualquier champú suave te servirá.</li>
</ul>

<h2>Y según tu tipo de pelo</h2>
<ul>
<li><strong>Fino:</strong> fórmulas ligeras de "volumen", sin aceites ni siliconas pesadas.</li>
<li><strong>Grueso o rizado:</strong> fórmulas más nutritivas o hidratantes. Lee <a href="cuidar-el-pelo-rizado.html">cómo cuidar el pelo rizado</a>.</li>
<li><strong>Teñido:</strong> champús suaves "para color", que limpian sin arrastrar tanto pigmento.</li>
<li><strong>Canas o rubios fríos:</strong> champús violetas una o dos veces por semana para neutralizar tonos amarillos.</li>
</ul>

<h2>Lo que puedes ignorar del marketing</h2>
<ul>
<li><strong>Keratina, colágeno o proteínas:</strong> pueden mejorar el tacto, pero no "reconstruyen" el pelo de forma permanente.</li>
<li><strong>Vitaminas en el champú:</strong> el pelo es tejido muerto; las vitaminas se absorben por la dieta, no a través del tallo.</li>
<li><strong>Champús "anticaída" cosméticos:</strong> pueden ser agradables, pero no tratan una alopecia. Si pierdes mucho pelo, lee nuestra guía de <a href="caida-del-cabello-causas.html">caída del cabello</a>.</li>
<li><strong>Precio:</strong> un champú caro no limpia mejor que uno económico bien formulado.</li>
</ul>

<h2>Cómo saber si has acertado</h2>
<p>Un buen champú para ti deja el cuero cabelludo limpio y cómodo, sin tirantez ni picor, y el pelo aguanta limpio el tiempo habitual para tu tipo de piel. Si notas picor, rojez o más descamación al cambiar de champú, déjalo: puede que algún ingrediente, como un perfume o un conservante, te irrite.</p>

<h2>Cómo leer la etiqueta en un minuto</h2>
<p>Los ingredientes aparecen con su nombre internacional (INCI). No hace falta entenderlos todos; busca estos grupos:</p>
<div class="scroll"><table class="stack"><thead><tr><th>Qué buscas</th><th>Cómo aparece</th><th>Qué te dice</th></tr></thead><tbody><tr><td>Limpieza intensa</td><td>Sodium Laureth Sulfate, Ammonium Lauryl Sulfate</td><td>Quita bien la grasa; puede dejar el largo más áspero</td></tr><tr><td>Limpieza suave</td><td>Cocamidopropyl Betaine, Decyl Glucoside</td><td>Suele acompañar o sustituir a los sulfatos</td></tr><tr><td>Silicona que se acumula</td><td>Dimethicone, Amodimethicone</td><td>Suaviza; en pelo fino o graso puede pesar</td></tr><tr><td>Silicona fácil de aclarar</td><td>Dimethicone Copolyol</td><td>Deja menos residuo</td></tr><tr><td>Perfume</td><td>Parfum</td><td>Evítalo si tu piel reacciona con facilidad</td></tr></tbody></table></div>
<p>Un matiz sobre los champús sin sulfatos: una revisión de cosmética capilar de 2015 señalaba que no había análisis publicados sobre su capacidad de limpieza ni su efecto en el pelo. La recomendación de usarlos en pelo seco o teñido se apoya más en la lógica y la experiencia que en ensayos.</p>
<h2>¿Ves todavía "piritiona de zinc" en el envase?</h2>
<p>Fue el anticaspa más común del supermercado, pero la Unión Europea prohibió su uso en cosméticos desde el 1 de marzo de 2022. Si encuentras un champú cosmético que la lleve, probablemente sea un resto antiguo o un producto importado de fuera de la UE. Es mejor elegir otro.</p>
<h2>Cuándo consultar</h2>
<p>Si ningún champú te funciona, si el picor o la descamación persisten o si aparecen placas rojas o heridas, consulta con un dermatólogo. Puede haber una dermatitis seborreica, una psoriasis o una alergia de contacto que necesite tratamiento.</p>
"""),

dict(
slug="secar-el-pelo-sin-danarlo",
title="Cómo secar el pelo sin dañarlo: secador, toalla y aire libre",
short="Secar el pelo",
desc="¿Es mejor secar el pelo al aire o con secador? Cómo usar la toalla, la temperatura y la distancia correctas para evitar la rotura y el frizz.",
cat="Cuidados",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Lee y colaboradores, 2011. Daño del pelo según la temperatura y el tiempo de secado', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3229938'),
('Academia Americana de Dermatología (AAD): consejos para un pelo sano', 'https://www.aad.org/public/everyday-care/hair-scalp-care/hair/healthy-hair-tips'),
('AAD: hábitos que dañan el pelo y cómo evitarlos', 'https://www.aad.org/public/diseases/hair-loss/insider/stop-damage'),
('Gavazzoni Dias, 2015. Revisión sobre cosmética capilar', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4387693/'),
],
body="""
<p>Secar el pelo es algo que hacemos casi a diario sin pensarlo, pero es uno de los momentos en que más daño puede sufrir. El pelo mojado es más frágil, y la combinación de fricción y calor excesivo pasa factura con el tiempo.</p>

<h2>Por qué el pelo mojado es más delicado</h2>
<p>Cuando el pelo absorbe agua, la fibra se hincha y se vuelve más elástica. Se estira con facilidad y, si se tira de ella, se rompe antes que en seco. Además, la cutícula, la capa externa de escamas, se levanta ligeramente. Por eso frotar, cepillar con fuerza o aplicar calor muy alto sobre el pelo mojado causa más daño.</p>

<h2>Paso 1: la toalla, sin frotar</h2>
<ul>
<li>Escurre el pelo con las manos todavía en la ducha.</li>
<li>Envuélvelo o presiónalo con una <strong>toalla de microfibra</strong> o una camiseta de algodón, que absorben bien y enganchan menos que el rizo de toalla.</li>
<li><strong>No frotes</strong> la cabeza con energía: es una de las principales causas de frizz y puntas abiertas.</li>
<li>No mantengas el turbante durante horas; 10 a 15 minutos bastan.</li>
</ul>

<h2>Paso 2: desenredar con cuidado</h2>
<p>Usa un peine de púas anchas o un cepillo específico para pelo mojado. Empieza siempre por las puntas y sube poco a poco hacia la raíz. Un acondicionador sin aclarado o un spray desenredante reduce mucho la fricción.</p>

<h2>¿Aire libre o secador?</h2>
<p>Parece lógico pensar que secar al aire es siempre mejor, pero no es tan sencillo. Mantener el pelo mojado mucho tiempo también lo somete a hinchazón prolongada. Un estudio coreano de 2011 comparó el pelo secado al aire con el secado a distintas distancias y temperaturas, y encontró un resultado con matices: el secador marcaba más la superficie, sobre todo de cerca, pero solo el pelo secado al aire mostró cambios en la capa que une sus células. Sus autores concluyeron que secar a 15 centímetros y en movimiento continuo causaba, en conjunto, menos daño que dejarlo secar solo. Es un estudio de laboratorio con mechones de pelo, pero su conclusión práctica es razonable: lo importante es <strong>cómo</strong> usas el secador.</p>
<p>Una buena solución es dejar que el pelo se seque al aire unos minutos y terminar con el secador a temperatura media.</p>

<h2>Cómo usar bien el secador</h2>
<ol>
<li><strong>Aplica protector térmico</strong> antes de empezar.</li>
<li><strong>Temperatura media o baja</strong>, y aire frío al final para cerrar la cutícula y fijar el peinado.</li>
<li><strong>Distancia de unos 15 centímetros</strong> entre la boquilla y el pelo.</li>
<li><strong>Movimiento constante:</strong> no concentres el calor en el mismo mechón.</li>
<li><strong>Usa la boquilla</strong> concentradora apuntando de la raíz a las puntas para alisar la cutícula y reducir el frizz.</li>
<li><strong>Seca primero la raíz</strong>, que es la que más agua retiene, y deja las puntas para el final.</li>
<li>Si tienes rizos, usa un <strong>difusor</strong>.</li>
</ol>

<h2>Planchas y tenacillas</h2>
<p>Nunca uses la plancha sobre el pelo húmedo: el agua se convierte en vapor dentro de la fibra y puede dañarla seriamente. Espera a que esté completamente seco, usa protector térmico y no superes los 185 °C, menos aún en pelo fino o decolorado. Una sola pasada por mechón es mejor que varias. Encontrarás más consejos en <a href="puntas-abiertas-pelo-quebradizo.html">puntas abiertas y pelo quebradizo</a>.</p>

<h2>¿Y dormir con el pelo mojado?</h2>
<p>No causa resfriados ni caída, pero el roce con la almohada sobre el pelo mojado favorece la rotura y los enredos, y la humedad mantenida puede empeorar la caspa en algunas personas. Si no tienes más remedio, sécalo al menos parcialmente y usa una funda de satén.</p>

<h2>Señales de que te estás pasando con el calor</h2>
<ul>
<li>El pelo huele a quemado o desprende vapor al pasar la plancha.</li>
<li>Notas más puntas abiertas y pelos rotos a media melena.</li>
<li>El color se apaga o cambia de tono, sobre todo en pelo teñido.</li>
<li>El pelo se siente áspero aunque uses mascarillas.</li>
</ul>

<h2>Lo que midió el estudio del secador</h2>
<p>Los investigadores lavaron y secaron mechones una vez al día durante 30 días. Así quedaron según la forma de secarlos:</p>
<div class="scroll"><table class="stack"><thead><tr><th>Secado</th><th>Temperatura en el pelo</th><th>Qué vieron</th></tr></thead><tbody><tr><td>Al aire</td><td>20 °C, más de 2 horas</td><td>Poca marca en la superficie, pero abultamientos en la capa que une las células</td></tr><tr><td>Secador a 15 cm</td><td>47 °C, 60 segundos</td><td>Algunas grietas en la superficie</td></tr><tr><td>Secador a 10 cm</td><td>61 °C, 30 segundos</td><td>Más daño en la superficie</td></tr><tr><td>Secador a 5 cm</td><td>95 °C, 15 segundos</td><td>Agujeros y bordes de la cutícula borrados</td></tr></tbody></table></div>
<p>En ninguno se dañó la corteza, la parte interna que da resistencia. La lectura práctica: pasar de 15 a 5 centímetros duplica la temperatura que recibe el pelo.</p>
<h2>¿Y si puedo elegir?</h2>
<p>La Academia Americana de Dermatología sigue aconsejando secar al aire cuando sea posible y limitar los aparatos de calor. No es una contradicción completa con el estudio, que solo probó un secador y un tipo de pelo. Si tu melena se seca en media hora, el aire es una buena opción. Si tarda toda la tarde, un secado templado y a distancia es razonable.</p>
<h2>Cuándo consultar</h2>
<p>Si notas que se te cae pelo desde la raíz, y no solo trozos rotos, o si el cuero cabelludo está irritado o con heridas, consulta con un dermatólogo para descartar otros problemas.</p>
"""),

dict(
slug="cuidar-el-pelo-en-invierno",
title="Cómo cuidar el pelo y el cuero cabelludo en invierno",
short="Pelo en invierno",
desc="El frío, la calefacción y los gorros afectan al pelo. Te contamos cómo evitar la sequedad, la electricidad estática y los brotes de caspa en invierno.",
cat="Cuidados",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Borda y Wikramanayake, 2015. Revisión sobre dermatitis seborreica y caspa', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4852869/'),
('AAD: ¿cuero cabelludo seco o algo más?', 'https://www.aad.org/public/everyday-care/hair-scalp-care/scalp/dry-scalp-conditions'),
('Academia Americana de Dermatología (AAD): consejos para un pelo sano', 'https://www.aad.org/public/everyday-care/hair-scalp-care/hair/healthy-hair-tips'),
('Kunz y colaboradores, 2009. Estacionalidad de la caída del pelo en mujeres', 'https://pubmed.ncbi.nlm.nih.gov/19407435/'),
],
body="""
<p>En invierno muchas personas notan el pelo más seco, con electricidad estática y el cuero cabelludo tirante o con más caspa. No es casualidad: el frío de la calle y la calefacción de casa forman una combinación complicada para el pelo.</p>

<h2>Qué le pasa al pelo con el frío</h2>
<ul>
<li><strong>Aire seco:</strong> el aire frío contiene poca humedad, y la calefacción la reduce todavía más. El pelo y la piel pierden agua.</li>
<li><strong>Cambios bruscos de temperatura:</strong> pasar del frío de la calle al calor del interior varias veces al día castiga la piel del cuero cabelludo.</li>
<li><strong>Duchas más calientes:</strong> apetecen en invierno, pero el agua muy caliente arrastra los lípidos protectores.</li>
<li><strong>Más caspa:</strong> la dermatitis seborreica, responsable de la caspa, suele empeorar en los meses fríos.</li>
</ul>

<h2>Rutina de lavado para el invierno</h2>
<ol>
<li><strong>Agua templada</strong>, nunca muy caliente.</li>
<li><strong>Champú suave</strong> si notas tirantez; si tienes caspa, mantén tu champú anticaspa 2 o 3 veces por semana.</li>
<li><strong>Acondicionador en cada lavado</strong> y mascarilla una vez por semana.</li>
<li><strong>Sécalo bien antes de salir:</strong> salir con el pelo mojado no causa resfriados, pero el pelo mojado y helado es más frágil y se encrespa más.</li>
</ol>

<h2>Electricidad estática: cómo evitarla</h2>
<p>La electricidad estática aparece cuando el pelo seco se carga al rozar con gorros, bufandas o el cepillo. Para reducirla:</p>
<ul>
<li>Mantén el pelo hidratado con acondicionador y un sérum o crema ligera en las puntas.</li>
<li>Usa cepillos de cerdas naturales o peines de madera o carbono en lugar de plástico.</li>
<li>Elige gorros con forro de satén o de algodón; la lana y los tejidos sintéticos cargan más el pelo.</li>
<li>Un humidificador en casa ayuda tanto al pelo como a la piel.</li>
</ul>

<h2>¿Los gorros hacen caer el pelo?</h2>
<p>No. Llevar gorro no causa calvicie ni debilita el folículo. Solo puede causar rotura si es muy apretado y roza siempre en el mismo punto, o si el pelo se queda húmedo debajo mucho tiempo. Lávalos con regularidad, sobre todo si tienes caspa o el cuero cabelludo graso.</p>

<h2>Cuidar el cuero cabelludo seco</h2>
<p>Si notas tirantez, picor o escamas finas, puede que tengas el cuero cabelludo seco. Un prelavado con unas gotas de aceite ligero, reducir la frecuencia de lavado y evitar productos con alcohol suelen aliviarlo. Lo explicamos a fondo en <a href="cuero-cabelludo-seco.html">cuero cabelludo seco</a>. Si las escamas son más grandes o grasientas, probablemente sea caspa: lee nuestra guía sobre la <a href="caspa-dermatitis-seborreica.html">caspa</a>.</p>

<h2>Calor de secadores y planchas</h2>
<p>En invierno se usa más el secador. Recuerda aplicar protector térmico, mantener la temperatura media y acabar con aire frío. Tienes más trucos en <a href="secar-el-pelo-sin-danarlo.html">cómo secar el pelo sin dañarlo</a>.</p>

<h2>Alimentación y caída otoñal</h2>
<p>Muchas personas notan más caída a finales de verano y en otoño. Suele ser una caída estacional temporal que se normaliza en invierno. Una dieta variada con suficiente proteína, hierro y vitamina D, que en invierno puede bajar por la menor exposición al sol, ayuda a que el pelo crezca en buenas condiciones. Más información en <a href="alimentacion-pelo-sano.html">alimentación para un pelo sano</a>.</p>

<h2>¿Sequedad o caspa de invierno?</h2>
<p>En los meses fríos aparecen las dos, y el error más común es tratar una como si fuera la otra.</p>
<div class="scroll"><table class="stack"><thead><tr><th></th><th>Piel seca</th><th>Caspa</th></tr></thead><tbody><tr><td>Escama</td><td>Pequeña y fina</td><td>Mayor, a veces grasienta</td></tr><tr><td>Sensación</td><td>Tirantez</td><td>Picor, raíz grasa</td></tr><tr><td>Qué hacer</td><td>Champú suave sin medicar y agua templada</td><td>Champú anticaspa, sin espaciar los lavados</td></tr><tr><td>Qué lo empeora</td><td>Agua caliente y productos agresivos</td><td>Lavar poco y poner aceites en la raíz</td></tr></tbody></table></div>
<p>Una prueba sencilla: usa dos semanas un champú suave. Si las escamas no mejoran, es más probable que sea caspa.</p>
<h2>Lista rápida para un día de frío</h2>
<ul>
<li><strong>Por la mañana:</strong> si te lavas el pelo, reserva tiempo para secar al menos la raíz.</li>
<li><strong>Al salir:</strong> gorro limpio, sin apretar, con el pelo ya seco.</li>
<li><strong>En el trabajo:</strong> quítate el gorro bajo techo para que la piel no sude.</li>
<li><strong>En casa:</strong> aleja la cama o el sofá del radiador y ventila cada día.</li>
<li><strong>Una vez por semana:</strong> lava el gorro y los cepillos.</li>
</ul>
<h2>Si vas a la nieve</h2>
<p>El sol de montaña también quema la raya y las zonas con poco pelo. Lleva la cabeza cubierta y, si te quitas el casco o el gorro, usa protector solar en la piel expuesta.</p>
<h2>Cuándo consultar</h2>
<p>Consulta con un dermatólogo si la descamación es intensa o forma placas, si el picor no te deja descansar, si hay heridas o costras, o si la caída de pelo dura más de tres meses.</p>
"""),

dict(
slug="pelo-en-verano-sol-cloro-mar",
title="El pelo en verano: cómo protegerlo del sol, el cloro y el mar",
short="Pelo en verano",
desc="La radiación solar, el cloro y la sal dañan el pelo y el color. Te explicamos cómo proteger el pelo y el cuero cabelludo en verano.",
cat="Cuidados",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Fotodaño del pelo: revisión de 2009', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2938585/'),
('Pelo verde por cobre en una nadadora: caso clínico y revisión', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11627536/'),
('AAD: hábitos que dañan el pelo y cómo evitarlos', 'https://www.aad.org/public/diseases/hair-loss/insider/stop-damage'),
('Kunz y colaboradores, 2009. Estacionalidad de la caída del pelo en mujeres', 'https://pubmed.ncbi.nlm.nih.gov/19407435/'),
],
body="""
<p>Al final del verano es habitual notar el pelo más áspero, sin brillo y con el color apagado. El sol, el agua de la piscina y la del mar forman un trío que reseca el pelo. Con unos hábitos sencillos se puede disfrutar del verano sin pagarlo en septiembre.</p>

<h2>Cómo afecta el sol al pelo</h2>
<p>La radiación ultravioleta degrada la queratina y los lípidos de la superficie del pelo. El resultado es un cabello más poroso, áspero y frágil. Además, el sol destruye la melanina del pelo, por eso los cabellos se aclaran, y hace que los tintes pierdan intensidad antes. Los pelos claros, canosos y decolorados son los más vulnerables porque tienen menos pigmento protector.</p>

<h2>No te olvides del cuero cabelludo</h2>
<p>La piel de la cabeza también se quema, sobre todo en la raya, en las entradas y en personas con poco pelo. Las quemaduras repetidas aumentan el riesgo de cáncer de piel en esa zona. Protégela con:</p>
<ul>
<li>Sombrero o gorra, la medida más eficaz.</li>
<li>Protectores solares en spray o bruma específicos para el cuero cabelludo.</li>
<li>Cambiar la raya de sitio de vez en cuando.</li>
</ul>

<h2>Cloro de la piscina</h2>
<p>El cloro reseca el pelo, y el cobre que contienen algunas piscinas puede dar un tono verdoso a los pelos claros. Para evitarlo:</p>
<ol>
<li><strong>Moja el pelo con agua dulce antes de bañarte:</strong> el pelo empapado absorbe menos agua clorada.</li>
<li>Aplica un poco de acondicionador o aceite en medios y puntas como barrera.</li>
<li>Usa gorro de baño si nadas a menudo.</li>
<li><strong>Aclara siempre el pelo con agua dulce</strong> al salir.</li>
<li>Si nadas a diario, usa una vez por semana un champú clarificante o "para nadadores".</li>
</ol>

<h2>Agua de mar y arena</h2>
<p>La sal deshidrata el pelo y, al secarse, deja cristales que lo vuelven áspero. La arena y el viento aumentan los enredos y la rotura. Aclara el pelo con agua dulce después de cada baño, desenrédalo con cuidado y evita recogidos muy tirantes con el pelo lleno de sal.</p>

<h2>Rutina de verano paso a paso</h2>
<ul>
<li><strong>Antes de salir:</strong> protector capilar con filtro solar o un aceite ligero en medios y puntas; sombrero.</li>
<li><strong>En la playa o piscina:</strong> mojar el pelo con agua dulce antes del baño, aclarar después.</li>
<li><strong>Al volver a casa:</strong> champú suave, acondicionador y, dos veces por semana, mascarilla nutritiva.</li>
<li><strong>Menos calor extra:</strong> aprovecha para secar al aire y dar descanso a planchas y tenacillas.</li>
</ul>

<h2>Pelo teñido en verano</h2>
<p>Si te tiñes, intenta hacerlo un par de semanas antes de las vacaciones y no justo después de volver, para que el pelo no acumule tanto estrés. Usa champús para cabello teñido y productos con filtro. Las decoloraciones en pleno verano conviene espaciarlas aún más; lee nuestras recomendaciones en <a href="puntas-abiertas-pelo-quebradizo.html">puntas abiertas y pelo quebradizo</a>.</p>

<h2>Grasa y sudor</h2>
<p>Con el calor, el cuero cabelludo graso empeora. Es normal necesitar lavar el pelo más a menudo en verano; usa un champú suave de uso frecuente. Lo explicamos en <a href="cuero-cabelludo-graso.html">cuero cabelludo graso</a>.</p>

<h2>Pelo verde: la culpa es del cobre</h2>
<p>Se suele acusar al cloro, pero lo que tiñe es el <strong>cobre</strong>. Llega al agua con algunos productos contra las algas o desde tuberías de ese metal, y se fija sobre todo en pelos claros ya dañados por tintes, calor o sol. Un caso clínico publicado en 2024 describe a una nadadora de 16 años cuyo color volvió a la normalidad en unas ocho semanas con un champú con EDTA, un ingrediente que atrapa metales.</p>
<p>Si te ocurre, busca un champú para nadadores que indique EDTA entre sus ingredientes. Decolorar para tapar el verde es mala idea: deja el pelo más poroso y, por tanto, más expuesto a que vuelva a pasar.</p>
<h2>Qué hace cada tipo de radiación</h2>
<ul>
<li><strong>UVB:</strong> apenas entra unas milésimas de milímetro. Castiga la cutícula, la capa externa.</li>
<li><strong>UVA:</strong> penetra más, hasta la corteza, y altera las proteínas del interior.</li>
<li><strong>Luz visible:</strong> también aclara el color, por eso el pelo cambia aunque no te quemes.</li>
</ul>
<p>El pigmento oscuro (eumelanina) resiste mejor la luz que el rojizo (feomelanina). Por eso los pelos pelirrojos, rubios y canosos necesitan más sombra y sombrero.</p>
<h2>Bolsa de playa para el pelo</h2>
<ul>
<li>Sombrero de ala ancha, que protege a la vez orejas y nuca.</li>
<li>Una botella de agua dulce para mojar el pelo antes y después del baño.</li>
<li>Acondicionador sin aclarado en envase pequeño.</li>
<li>Peine de púas anchas y una goma de tela.</li>
</ul>
<h2>Cuándo consultar</h2>
<p>Consulta con el dermatólogo si tienes una quemadura solar con ampollas en el cuero cabelludo, si aparece una lesión o mancha nueva en la cabeza que cambia o no cura, o si notas una caída importante de pelo después del verano que dura más de tres meses.</p>
"""),

dict(
slug="aceite-de-coco-para-el-pelo",
title="Aceite de coco para el pelo: beneficios reales y cómo usarlo",
short="Aceite de coco",
desc="El aceite de coco es de los pocos aceites que penetran en el pelo. Te contamos qué dice la ciencia, cómo aplicarlo y cuándo es mejor no usarlo.",
cat="Remedios",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Rele y Mohile, 2003. Aceites mineral, de girasol y de coco frente al daño capilar', 'https://pubmed.ncbi.nlm.nih.gov/12715094/'),
('Penetración de los aceites de coco y mineral en el pelo, 2001', 'https://pubmed.ncbi.nlm.nih.gov/11413497/'),
('Tratamientos sin receta para el crecimiento del pelo: revisión de 2021', 'https://pubmed.ncbi.nlm.nih.gov/34231986/'),
('Borda y Wikramanayake, 2015. Revisión sobre dermatitis seborreica y caspa', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4852869/'),
],
body="""
<p>El aceite de coco es uno de los remedios capilares más populares del mundo, y en este caso hay algo de ciencia detrás. Eso sí, no sirve para todo ni para todos los tipos de pelo. Te contamos qué puede hacer y qué no.</p>

<h2>Qué tiene de especial</h2>
<p>La mayoría de aceites se quedan en la superficie del pelo. El aceite de coco, en cambio, está compuesto en gran parte por <strong>ácido láurico</strong>, un ácido graso de cadena media con afinidad por las proteínas del cabello. Su pequeño tamaño y su estructura le permiten penetrar en el interior de la fibra.</p>
<p>Un estudio de laboratorio publicado en 2003 por Rele y Mohile comparó el aceite de coco con el aceite mineral y el de girasol, y observó que solo el de coco reducía la pérdida de proteína del pelo, tanto en cabellos sanos como dañados, cuando se aplicaba antes del lavado.</p>
<p>En nuestra escala es una evidencia <strong>limitada</strong>: el resultado es claro en el laboratorio, pero se obtuvo con mechones de pelo y no con ensayos en personas.</p>

<h2>Para qué puede servir</h2>
<ul>
<li><strong>Reducir la rotura:</strong> al limitar la pérdida de proteína y la hinchazón del pelo al mojarse, puede ayudar a que se rompa menos.</li>
<li><strong>Suavidad y brillo:</strong> como emoliente, deja el pelo más suave y manejable.</li>
<li><strong>Proteger antes del lavado:</strong> es su uso con más respaldo, sobre todo en pelos largos, rizados o dañados.</li>
</ul>

<h2>Lo que no hace</h2>
<ul>
<li>No hace crecer el pelo más rápido ni frena la caída de origen hormonal o genético.</li>
<li>No repara de forma permanente las puntas abiertas.</li>
<li>No es un tratamiento para la caspa; de hecho, puede empeorarla.</li>
</ul>

<h2>Cómo aplicarlo</h2>
<ol>
<li>Usa aceite de coco virgen. A temperatura ambiente fría es sólido; caliéntalo entre las manos.</li>
<li>Aplica una cantidad pequeña, del tamaño de una avellana o una nuez según el largo, en <strong>medios y puntas</strong>, con el pelo seco o ligeramente húmedo.</li>
<li>Déjalo actuar entre 20 minutos y una hora antes de lavar. También puedes dejarlo toda la noche con una toalla en la almohada.</li>
<li>Lava con champú; si el pelo es fino, quizá necesites dos aplicaciones.</li>
<li>Repite una o dos veces por semana.</li>
</ol>
<p>Una cantidad mínima en las puntas secas también sirve como acabado para controlar el frizz, pero con moderación para no apelmazar.</p>

<h2>Cuándo es mejor evitarlo</h2>
<ul>
<li><strong>Caspa o dermatitis seborreica:</strong> los aceites pueden alimentar a la levadura <em>Malassezia</em>, implicada en la caspa. No lo pongas en el cuero cabelludo. Más en <a href="caspa-dermatitis-seborreica.html">caspa</a>.</li>
<li><strong>Cuero cabelludo graso o con tendencia al acné:</strong> puede obstruir y engrasar aún más.</li>
<li><strong>Pelo muy fino:</strong> puede dejarlo sin volumen; usa muy poca cantidad y solo en puntas.</li>
<li><strong>Algunos pelos de porosidad baja</strong> notan el aceite de coco rígido o áspero tras el uso. Si te pasa, prueba con aceites más ligeros como el de argán o el de jojoba.</li>
</ul>
<p>Como con cualquier producto, haz una prueba en una pequeña zona de piel si tienes tendencia a alergias.</p>

<h2>Otros remedios con aceites</h2>
<p>El aceite de romero, muy popular contra la caída, funciona de otra forma y también tiene una evidencia limitada. Lo analizamos en <a href="aceite-de-romero-para-el-pelo.html">aceite de romero para el pelo</a>. Y en nuestra guía de <a href="remedios-caseros-para-el-pelo.html">remedios caseros</a> encontrarás más opciones clasificadas por evidencia.</p>

<h2>Coco, argán, jojoba u oliva: para qué usar cada uno</h2>
<div class="scroll"><table class="stack"><thead><tr><th>Aceite</th><th>Uso con más sentido</th><th>Lo que no debes esperar</th></tr></thead><tbody><tr><td>Coco</td><td>Antes del lavado, en medios y puntas</td><td>Que frene la caída</td></tr><tr><td>Argán</td><td>Unas gotas de acabado para dar suavidad</td><td>Que repare puntas abiertas</td></tr><tr><td>Jojoba</td><td>Acabado ligero en pelo fino</td><td>Que regule la grasa de la raíz</td></tr><tr><td>Oliva</td><td>Prelavado en pelo grueso y seco</td><td>Que nutra el folículo</td></tr></tbody></table></div>
<p>Solo el uso del coco antes del lavado cuenta con un estudio de laboratorio que lo compare con otros aceites. El resto de la tabla se basa en su textura y en la experiencia cosmética, no en ensayos.</p>
<h2>Haz la prueba en media cabeza</h2>
<p>Puedes comprobar si te compensa sin fiarte de nadie. Durante un mes, aplica el aceite antes del lavado solo en un lado, y mantén el resto de la rutina igual en ambos. Compara cada semana cuánto cuesta desenredar, cuántos trocitos cortos quedan en el peine y el tacto de las puntas. Si al final no notas diferencia, puedes ahorrarte el paso.</p>
<h2>Cuándo consultar</h2>
<p>Si el pelo se rompe mucho a pesar de los cuidados, si se cae desde la raíz o si el cuero cabelludo pica o se descama, el problema no se resolverá con aceites. Consulta con un dermatólogo.</p>
"""),

dict(
slug="hierro-ferritina-caida-del-pelo",
title="Hierro, ferritina y caída del pelo: lo que debes saber",
short="Hierro y caída",
desc="La falta de hierro es una causa frecuente de caída difusa. Te explicamos qué es la ferritina, quién tiene más riesgo y por qué no conviene suplementarse por tu cuenta.",
cat="Alimentación",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Almohanna y colaboradores, 2019. Vitaminas y minerales en la caída del pelo (revisión)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6380979/'),
('Chang y colaboradores, 2023. Hierro y alopecia femenina (155 mujeres)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10683524/'),
('Dieta y salud capilar: revisión sistemática de 17 estudios', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13338483/'),
],
body="""
<p>Cuando alguien consulta por caída de pelo, uno de los primeros análisis que suele pedir el médico es el del hierro. No es casualidad: la falta de hierro se asocia a la caída difusa, sobre todo en mujeres, y se detecta con un análisis sencillo. Aun así, la relación no es tan simple como suele contarse.</p>

<h2>Por qué el folículo necesita hierro</h2>
<p>El folículo piloso es uno de los tejidos que más rápido se dividen en el cuerpo. El hierro participa en la producción de energía de las células y en la fabricación del ADN, así que cuando escasea, el organismo lo reserva para funciones vitales y el pelo pasa a un segundo plano. Muchos folículos entran antes en fase de reposo y, meses después, el pelo se cae de forma difusa.</p>

<h2>Qué es la ferritina</h2>
<p>La <strong>ferritina</strong> es la proteína que almacena el hierro en el cuerpo, y su valor en sangre refleja cuánto hierro tienes "en la despensa". Es posible tener la hemoglobina normal, es decir, no tener anemia, y aun así tener las reservas bajas. Esa situación, llamada ferropenia sin anemia, también se ha asociado a caída de pelo.</p>
<p>No existe un valor de ferritina de consenso a partir del cual el pelo deje de caer. Algunos especialistas buscan cifras algo más altas que el mínimo del laboratorio en personas con caída, pero es una decisión que corresponde al médico según cada caso.</p>

<h2>Quién tiene más riesgo de déficit</h2>
<ul>
<li>Mujeres con reglas abundantes.</li>
<li>Embarazo, parto y posparto. Lee más en <a href="caida-del-pelo-posparto.html">caída del pelo después del parto</a>.</li>
<li>Dietas vegetarianas o veganas mal planificadas.</li>
<li>Personas que donan sangre con frecuencia o hacen deporte de resistencia intenso.</li>
<li>Enfermedades digestivas que dificultan la absorción, como la celiaquía.</li>
<li>Pérdidas de sangre digestivas, que siempre deben estudiarse.</li>
</ul>

<h2>Síntomas que acompañan a la falta de hierro</h2>
<ul>
<li>Cansancio y falta de energía.</li>
<li>Palidez.</li>
<li>Uñas frágiles o en forma de cuchara.</li>
<li>Dificultad para concentrarse.</li>
<li>Sensación de falta de aire con el esfuerzo.</li>
<li>Caída de pelo difusa, sin calvas.</li>
</ul>

<h2>Dónde encontrar hierro en la dieta</h2>
<p>Hay dos tipos de hierro en los alimentos:</p>
<ul>
<li><strong>Hierro hemo</strong>, de origen animal, que se absorbe mejor: carnes rojas, hígado, mejillones, almejas, berberechos, sardinas.</li>
<li><strong>Hierro no hemo</strong>, de origen vegetal: lentejas, garbanzos, alubias, tofu, espinacas, frutos secos, semillas y cereales enriquecidos.</li>
</ul>
<p>Para absorber mejor el hierro vegetal:</p>
<ul>
<li>Acompáñalo de vitamina C: pimiento, tomate, cítricos, fresas o kiwi.</li>
<li>Evita tomar café o té justo con las comidas ricas en hierro, porque reducen su absorción.</li>
<li>Remojar y cocinar bien las legumbres también ayuda.</li>
</ul>

<h2>¿Y los suplementos?</h2>
<p>Los suplementos de hierro son eficaces cuando hay un déficit, pero <strong>no conviene tomarlos sin un análisis previo</strong>. El exceso de hierro se acumula en el cuerpo y puede ser perjudicial, y en algunas personas existe una predisposición genética a acumularlo. Además, si hay déficit, es importante averiguar su causa. La dosis, la forma de tomarlo y la duración las decide el médico, y se suele comprobar la respuesta con un nuevo análisis al cabo de unos meses.</p>
<p>Ten en cuenta que, aunque se corrija el hierro, el pelo tarda en notarlo: el ciclo capilar es lento y la mejoría suele verse a partir de los 3 a 6 meses.</p>

<h2>Otros nutrientes relacionados</h2>
<p>El hierro no es el único: la proteína, el zinc, la vitamina D y la B12 también influyen en la salud del pelo. Te lo contamos en <a href="alimentacion-pelo-sano.html">alimentación para un pelo sano</a>.</p>

<h2>Por qué no hay una cifra mágica de ferritina</h2>
<p>En foros se repite que "por debajo de 70 se cae el pelo". Los estudios no lo sostienen con esa claridad. Una revisión de 2019 explica que muchos especialistas tratan cuando la ferritina baja de 40, pero reconoce que no hay acuerdo sobre qué valor es normal. Un estudio taiwanés con 155 mujeres usó 60 como límite, y con ese criterio el 70 % tenía déficit: cuanto más alto pones el listón, más gente queda por debajo.</p>
<p>Ese estudio también observó mejor respuesta en quienes llevaban menos de seis meses de caída. Era retrospectivo, sin medir el pelo de forma objetiva, así que apunta una idea y no la demuestra.</p>
<h2>Cómo interpretar tu análisis con el médico</h2>
<ul>
<li><strong>La ferritina sube con la inflamación.</strong> Una infección reciente puede hacer que parezca normal aunque falte hierro. Cuenta si has estado enfermo.</li>
<li><strong>Mira el conjunto.</strong> Hemoglobina, ferritina y otros parámetros se leen juntos.</li>
<li><strong>Pregunta por la causa.</strong> Reponer hierro sin saber por qué falta deja el problema a medias.</li>
<li><strong>Avisa si tomas biotina.</strong> Puede alterar otros análisis que se piden a la vez, como los de tiroides.</li>
</ul>
<h2>Tres combinaciones con hierro vegetal</h2>
<ul>
<li>Lentejas con pimiento y tomate, y una naranja de postre.</li>
<li>Garbanzos con espinacas y un chorro de limón.</li>
<li>Tofu salteado con brócoli, y kiwi al terminar.</li>
</ul>
<h2>Cuándo consultar</h2>
<p>Pide cita con tu médico si tienes caída de pelo que dura más de tres meses, sobre todo si se acompaña de cansancio, reglas abundantes o cualquiera de los síntomas anteriores. Un análisis con hemograma, ferritina y tiroides es sencillo y aporta mucha información. Repasa otras causas en nuestra guía sobre la <a href="caida-del-cabello-causas.html">caída del cabello</a>.</p>
"""),

dict(
slug="mitos-sobre-el-pelo",
title="12 mitos sobre el pelo que conviene dejar de creer",
short="Mitos del pelo",
desc="Cortar el pelo para que crezca, cepillarlo 100 veces, las gorras y la calvicie... Repasamos los mitos capilares más extendidos y lo que dice la ciencia.",
cat="Cuidados",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Vreeman y Carroll, 2007. Mitos médicos, incluido el del afeitado (BMJ)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2151163/'),
('Hagenaars y colaboradores, 2017. Predicción genética de la calvicie masculina', 'https://pubmed.ncbi.nlm.nih.gov/28196072/'),
('Ideas preconcebidas sobre el cuidado del pelo, 2025', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12094410/'),
('AAD: hábitos que dañan el pelo y cómo evitarlos', 'https://www.aad.org/public/diseases/hair-loss/insider/stop-damage'),
('Rosenberg y colaboradores, 2021. Canas, reversión y estrés en humanos (eLife)', 'https://elifesciences.org/articles/67437'),
],
body="""
<p>Pocos temas acumulan tantos consejos heredados como el pelo. Algunos tienen parte de verdad, otros son pura leyenda y unos cuantos pueden incluso perjudicarte. Estos son los más repetidos y lo que sabemos sobre ellos.</p>

<h2>Mitos sobre el crecimiento</h2>
<h3>1. Cortar el pelo lo hace crecer más rápido</h3>
<p><strong>Falso.</strong> El pelo crece desde el folículo, bajo la piel, a un ritmo aproximado de 1 centímetro al mes. Las tijeras actúan sobre las puntas, que son tejido muerto. Lo que sí hace un corte regular es eliminar puntas abiertas que, si no se cortan, siguen abriéndose y obligan a cortar más después.</p>
<h3>2. Cortarlo según la fase de la luna lo fortalece</h3>
<p><strong>Falso.</strong> No hay ninguna prueba de que la luna influya en el crecimiento del pelo.</p>
<h3>3. Afeitarse hace que el pelo salga más grueso</h3>
<p><strong>Falso.</strong> Al cortar el pelo a ras, su extremo queda romo en lugar de afilado, y al crecer se nota más áspero. Pero ni el grosor ni la cantidad cambian.</p>

<h2>Mitos sobre la caída</h2>
<h3>4. Lavarse el pelo a diario hace que se caiga</h3>
<p><strong>Falso.</strong> Los pelos que salen en la ducha ya estaban en fase de reposo y se habrían caído igualmente. Si lavas el pelo cada pocos días, simplemente se acumulan y caen juntos. Más en <a href="cada-cuanto-lavar-el-pelo.html">cada cuánto lavar el pelo</a>.</p>
<h3>5. Las gorras y los gorros producen calvicie</h3>
<p><strong>Falso.</strong> La calvicie común depende de la genética y las hormonas. Un gorro solo podría dañar el pelo si aprieta mucho y roza siempre en el mismo sitio.</p>
<h3>6. La calvicie viene solo de la familia de la madre</h3>
<p><strong>Falso.</strong> Uno de los genes implicados está en el cromosoma X, heredado de la madre, pero hay muchos otros genes en juego, heredados de ambos progenitores.</p>
<h3>7. El estrés puede hacer caer el pelo</h3>
<p><strong>Verdadero.</strong> Un estrés intenso puede provocar un efluvio telógeno, una caída difusa que aparece 2 o 3 meses después. Lo explicamos en <a href="efluvio-telogeno-estres.html">efluvio telógeno</a>.</p>

<h2>Mitos sobre los cuidados</h2>
<h3>8. Hay que cepillar el pelo 100 veces al día</h3>
<p><strong>Falso.</strong> El cepillado excesivo daña la cutícula, provoca rotura y reparte el sebo hacia las puntas. Basta con desenredar con suavidad.</p>
<h3>9. Si cambias de champú, el pelo "se acostumbra"</h3>
<p><strong>Sin pruebas.</strong> El pelo no desarrolla tolerancia a un champú. Lo que sí ocurre es que algunos productos, como las siliconas, se acumulan y el pelo parece pesado; un lavado clarificante de vez en cuando lo soluciona.</p>
<h3>10. El agua fría al final da brillo</h3>
<p><strong>Parcialmente cierto.</strong> El agua muy caliente reseca, y un último aclarado más fresco es agradable, pero el efecto del agua fría sobre el brillo es pequeño comparado con un buen acondicionador.</p>

<h2>Mitos sobre las canas y el color</h2>
<h3>11. Si te arrancas una cana, salen siete</h3>
<p><strong>Falso.</strong> De cada folículo sale un solo pelo. Eso sí, arrancarlos repetidamente puede dañar el folículo. Lee más en <a href="canas-por-que-salen.html">canas: por qué salen</a>.</p>
<h3>12. Un susto puede dejarte el pelo blanco de la noche a la mañana</h3>
<p><strong>Muy improbable.</strong> El pelo ya crecido no pierde su pigmento de golpe. Los casos descritos se explican probablemente por una alopecia areata que hace caer los pelos con color y deja los canosos, dando la impresión de un encanecimiento repentino. Lo que sí se ha observado, en un estudio con 14 personas, es que algún pelo suelto cambie de color mientras crece. Puedes leer más en <a href="alopecia-areata.html">alopecia areata</a>.</p>

<h2>Por qué creemos estos mitos</h2>
<p>La mayoría nacen de una observación real mal interpretada:</p>
<div class="scroll"><table class="stack"><thead><tr><th>Lo que vemos</th><th>Lo que deducimos</th><th>Lo que ocurre</th></tr></thead><tbody><tr><td>El vello raspa tras afeitarse</td><td>Sale más grueso</td><td>La cuchilla deja la punta plana en vez de afilada</td></tr><tr><td>Hay muchos pelos en el desagüe</td><td>Lavar hace que se caiga</td><td>Ya estaban sueltos y se acumulaban</td></tr><tr><td>El pelo luce mejor tras cortarlo</td><td>Crece más deprisa</td><td>Ha desaparecido la parte dañada</td></tr><tr><td>El abuelo materno era calvo</td><td>La calvicie viene de la madre</td><td>Influyen muchos genes de ambas familias</td></tr></tbody></table></div>
<p>El del afeitado se puso a prueba hace casi un siglo: un ensayo de 1928 ya comprobó que no cambia el crecimiento, y estudios posteriores lo han confirmado. Que siga vivo dice mucho de la fuerza de una impresión frente a un dato.</p>
<h2>Cómo detectar un mito capilar</h2>
<ul>
<li>Promete resultados rápidos y espectaculares.</li>
<li>Se basa en testimonios y no en estudios.</li>
<li>Ofrece una sola solución para todos los problemas y tipos de pelo.</li>
<li>Sugiere que no hace falta ir al médico aunque haya caída importante o calvas.</li>
</ul>
<p>En CapilarTalk clasificamos los remedios según su nivel de evidencia. Puedes consultarlos en nuestra guía de <a href="remedios-caseros-para-el-pelo.html">remedios caseros para el pelo</a>.</p>

<h2>Cuándo consultar</h2>
<p>Ante cualquier caída que dure más de tres meses, calvas, picor intenso o cambios en la piel del cuero cabelludo, consulta con un dermatólogo en lugar de buscar soluciones en mitos o remedios sin pruebas.</p>
"""),

dict(
slug="champu-en-seco",
title="Champú en seco: cómo usarlo bien y cuándo evitarlo",
short="Champú en seco",
desc="El champú en seco salva el día, pero abusar de él tiene inconvenientes. Te explicamos cómo funciona, cómo aplicarlo y qué precauciones tomar.",
cat="Cuidados",
date="2026-12-07",
updated="2026-12-26",
sources=[
('AAD: cómo usar el champú en seco', 'https://www.aad.org/public/everyday-care/hair-scalp-care/hair/dry-shampoo-best-results'),
('FDA: retirada de champús en seco de Unilever por posible benceno, 2022', 'https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts/unilever-issues-voluntary-us-recall-select-dry-shampoos-due-potential-presence-benzene'),
('Academia Americana de Dermatología (AAD): consejos para un pelo sano', 'https://www.aad.org/public/everyday-care/hair-scalp-care/hair/healthy-hair-tips'),
],
body="""
<p>El champú en seco se ha convertido en un básico para estirar un día más entre lavados, sobre todo en personas con cuero cabelludo graso o con poco tiempo. Bien usado es muy práctico, pero no sustituye al lavado y conviene conocer sus límites.</p>

<h2>Cómo funciona</h2>
<p>El champú en seco no limpia como un champú normal. Contiene polvos absorbentes, como almidones de arroz, maíz o tapioca, o arcillas, que <strong>absorben el sebo</strong> de la raíz y le quitan el aspecto brillante. Muchos llevan además alcohol, que ayuda a que el producto se seque rápido, y perfume. El resultado es un pelo con aspecto más limpio y con más volumen, pero la grasa y los restos siguen en el cuero cabelludo hasta el siguiente lavado.</p>

<h2>Cómo aplicarlo correctamente</h2>
<ol>
<li><strong>Agita bien el envase</strong> si es en spray.</li>
<li>Separa el pelo en secciones y aplica el producto <strong>solo en la raíz</strong>, a unos 20 o 30 centímetros de distancia.</li>
<li>Deja actuar uno o dos minutos para que absorba la grasa.</li>
<li><strong>Masajea con las yemas</strong> para repartirlo.</li>
<li>Cepilla o peina para retirar el exceso de polvo. Si tienes el pelo oscuro, busca versiones con tinte para evitar que quede blanquecino.</li>
</ol>
<p>Un truco útil es aplicarlo por la noche: el producto tiene horas para absorber el sebo y por la mañana el pelo se ve más natural.</p>

<h2>Inconvenientes de abusar de él</h2>
<ul>
<li><strong>Acumulación:</strong> los polvos y la grasa se acumulan en el cuero cabelludo y pueden obstruir los folículos, favorecer el picor y la descamación o empeorar la caspa.</li>
<li><strong>Sequedad:</strong> el alcohol puede resecar el cuero cabelludo y el pelo.</li>
<li><strong>Rotura:</strong> el pelo cargado de polvo tiene más fricción y se enreda más.</li>
<li><strong>Irritación:</strong> los perfumes y algunos componentes pueden causar irritación o alergia de contacto en pieles sensibles.</li>
</ul>
<p>Como norma, úsalo <strong>uno o dos días seguidos como máximo</strong> y después lava el pelo con champú, insistiendo bien en la raíz.</p>

<h2>¿Y el benceno en los champús en seco?</h2>
<p>En 2022, varias marcas retiraron del mercado lotes de champú en seco en aerosol en Estados Unidos tras detectar benceno, una sustancia cancerígena que puede aparecer como contaminante de los propelentes. No es un ingrediente que se añada a propósito, y los organismos reguladores vigilan estos casos. Si te preocupa, puedes optar por champús en seco en polvo, sin aerosol, y estar atento a las alertas de retirada de productos.</p>

<h2>Para quién es útil (y para quién no)</h2>
<ul>
<li><strong>Útil:</strong> cuero cabelludo graso, días de viaje o deporte, o para dar volumen a la raíz en pelos finos.</li>
<li><strong>Con precaución:</strong> cuero cabelludo seco o sensible, caspa, dermatitis seborreica o psoriasis.</li>
</ul>
<p>Si tienes el cuero cabelludo graso, lavarlo a diario con un champú suave no es perjudicial y puede ser mejor opción que recurrir a menudo al champú en seco. Lo explicamos en <a href="cuero-cabelludo-graso.html">cuero cabelludo graso</a>.</p>

<h2>Alternativas caseras</h2>
<p>Hay quien usa almidón de maíz o polvos de talco como champú en seco casero. El almidón puede funcionar de forma puntual, pero cuesta repartirlo y es fácil que deje restos blancos. El talco no se recomienda por la posibilidad de inhalarlo. La Academia Americana de Dermatología aconseja comprarlo hecho, porque las mezclas caseras pueden formar grumos y taponar los poros. En general, un producto formulado y usado con moderación es más práctico.</p>

<h2>Polvo o aerosol: cuál elegir</h2>
<div class="scroll"><table class="stack"><thead><tr><th></th><th>Aerosol</th><th>Polvo suelto</th></tr></thead><tbody><tr><td>Aplicación</td><td>Rápida y uniforme</td><td>Más lenta, hay que repartirlo</td></tr><tr><td>Piel sensible</td><td>Suele llevar alcohol y perfume</td><td>Hay fórmulas más simples</td></tr><tr><td>Pelo oscuro</td><td>Menos restos; existen con color</td><td>Deja más rastro blanco</td></tr><tr><td>Precaución</td><td>Úsalo en un sitio ventilado, lejos de llamas</td><td>Evita respirar el polvo</td></tr></tbody></table></div>
<h2>Errores que hacen que parezca que no funciona</h2>
<ul>
<li><strong>Aplicarlo sobre raíz mojada o sudada:</strong> el polvo se apelmaza. Seca antes la raíz.</li>
<li><strong>Rociar muy cerca:</strong> deja una mancha blanca en un solo punto.</li>
<li><strong>Cepillar enseguida:</strong> retiras el producto antes de que absorba la grasa.</li>
<li><strong>Añadir más al día siguiente:</strong> la Academia Americana de Dermatología aconseja volver al champú normal después de una o dos aplicaciones.</li>
</ul>
<h2>¿Puede hacer que se caiga el pelo?</h2>
<p>No hay pruebas de que un uso puntual cause alopecia. Lo que sí puede pasar es que la acumulación irrite la piel, o que al cepillar tras varios días sin lavar salgan de golpe los pelos que ya estaban sueltos. Si la irritación no mejora en unas semanas tras dejarlo, conviene consultarlo.</p>
<h2>Cuándo consultar</h2>
<p>Si después de usar champú en seco notas picor intenso, rojez, granitos o más caspa, deja de usarlo. Si los síntomas no desaparecen al volver a lavar con normalidad, consulta con un dermatólogo.</p>
"""),

dict(
slug="caida-del-cabello-causas",
title="Caída del cabello: causas, tipos y cuándo preocuparse",
short="Caída del cabello",
desc="Cuánto pelo es normal perder, los tipos de caída más frecuentes (efluvio, alopecia androgenética y areata) y las señales para ir al dermatólogo.",
cat="Problemas",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Efluvio telógeno: revisión de 2019', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6709511/'),
('Comparación de las guías internacionales sobre alopecia areata, 2025', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12429261/'),
('Almohanna y colaboradores, 2019. Vitaminas y minerales en la caída del pelo (revisión)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6380979/'),
('Hagenaars y colaboradores, 2017. Predicción genética de la calvicie masculina', 'https://pubmed.ncbi.nlm.nih.gov/28196072/'),
('Khumalo y colaboradores, 2007. Peinados y enfermedades del cuero cabelludo en escolares', 'https://pubmed.ncbi.nlm.nih.gov/17553035/'),
],
body="""
<p>Ver pelos en el cepillo o en el desagüe de la ducha asusta, pero perder cabello es parte del funcionamiento normal del cuero cabelludo. Cada folículo pasa por un ciclo de crecimiento, transición y reposo, y al final de ese reposo el pelo se desprende para dejar sitio a uno nuevo. La clave está en distinguir la caída normal de la que indica un problema.</p>

<h2>¿Cuánto pelo es normal perder al día?</h2>
<p>Las referencias dermatológicas sitúan la caída normal entre <strong>50 y 100 pelos al día</strong>. Puede parecer mucho, pero un cuero cabelludo adulto tiene alrededor de 100.000 folículos, y entre un 10 y un 15 % de ellos está en fase de reposo (telógena) en cualquier momento.</p>
<p>Esa cifra varía: el día que te lavas el pelo después de varios días sin hacerlo verás más, porque se desprenden de golpe los pelos que ya estaban sueltos. Las personas con pelo largo o rizado también suelen notar más, ya que los pelos caídos se quedan enredados y salen todos juntos al peinarse.</p>

<h2>El ciclo del pelo en tres fases</h2>
<ul>
<li><strong>Anágena (crecimiento):</strong> dura de 2 a 7 años y en ella está entre el 85 y el 90 % del pelo. El cabello crece alrededor de 1 cm al mes.</li>
<li><strong>Catágena (transición):</strong> unas 2 o 3 semanas en las que el folículo se encoge y se separa de la papila dérmica, la estructura que lo nutre.</li>
<li><strong>Telógena (reposo):</strong> unos 3 meses. Al terminar, el pelo cae y el folículo empieza un nuevo ciclo.</li>
</ul>
<p>Casi todos los tipos de caída consisten en una alteración de este ciclo: o muchos pelos pasan a la vez a reposo, o la fase de crecimiento se acorta y el pelo nace cada vez más fino.</p>

<h2>Los tipos de caída más frecuentes</h2>
<h3>Efluvio telógeno</h3>
<p>Es una caída difusa, repartida por toda la cabeza, que aparece de 2 a 3 meses después de un desencadenante: fiebre alta, una cirugía, un parto, un estrés intenso, una dieta muy restrictiva o algunos medicamentos. Suele ser llamativa, pero en la mayoría de casos se recupera sola en 6 a 12 meses cuando desaparece la causa. Le dedicamos un <a href="efluvio-telogeno-estres.html">artículo completo al efluvio telógeno</a>.</p>
<h3>Alopecia androgenética</h3>
<p>Es la causa más frecuente de pérdida de densidad a largo plazo, tanto en hombres como en mujeres. Depende de la genética y de la sensibilidad del folículo a los andrógenos. En hombres se ven entradas y clareo en la coronilla; en mujeres, lo típico es que la raya central se ensanche. No se cae más pelo de golpe: el pelo nace cada vez más fino y corto (miniaturización).</p>
<h3>Alopecia areata</h3>
<p>Aparecen una o varias calvas redondas y lisas, a veces de forma repentina. Es de origen autoinmune: el sistema inmunitario ataca el folículo, aunque no lo destruye. Muchas placas se repueblan solas, pero conviene que la valore un dermatólogo porque existen tratamientos eficaces.</p>
<h3>Alopecia por tracción</h3>
<p>Coletas, trenzas o moños muy tirantes mantenidos durante años pueden dañar los folículos de la frente y las sienes. Al principio es reversible si se dejan de usar esos peinados.</p>

<h2>Otras causas que conviene descartar</h2>
<ul>
<li><strong>Déficit de hierro:</strong> incluso sin llegar a anemia, unas reservas bajas (ferritina) se asocian a caída difusa, sobre todo en mujeres con reglas abundantes.</li>
<li><strong>Problemas de tiroides:</strong> tanto el hipotiroidismo como el hipertiroidismo pueden afectar al pelo.</li>
<li><strong>Medicamentos:</strong> algunos anticoagulantes, retinoides, antidepresivos o cambios en anticonceptivos hormonales.</li>
<li><strong>Infecciones del cuero cabelludo</strong> como la tiña, más frecuente en niños, que produce placas con descamación.</li>
</ul>

<h2>Orientarte según lo que ves</h2>
<p>Esta tabla no diagnostica, pero ayuda a explicar mejor el problema en la consulta:</p>
<div class="scroll"><table class="stack"><thead><tr><th>Lo que notas</th><th>Lo que suele sugerir</th><th>Qué hacer</th></tr></thead><tbody><tr><td>Caída repentina por toda la cabeza</td><td>Efluvio telógeno</td><td>Repasa lo ocurrido 2 o 3 meses antes</td></tr><tr><td>Raya ancha o coronilla clara, sin gran caída</td><td>Alopecia androgenética</td><td>Pide cita sin esperar: se frena mejor pronto</td></tr><tr><td>Calva redonda y lisa</td><td>Alopecia areata</td><td>Dermatólogo</td></tr><tr><td>Clareo en sienes con peinados tirantes</td><td>Alopecia por tracción</td><td>Suelta el peinado ya</td></tr><tr><td>Placa con escamas y pelos rotos</td><td>Tiña</td><td>Médico o pediatra: es contagiosa</td></tr><tr><td>Trozos cortos, sin bulbo</td><td>Rotura del tallo</td><td>Revisa calor, tintes y cepillado</td></tr></tbody></table></div>
<h2>Cómo contar la caída sin obsesionarte</h2>
<p>Contar pelos cada día genera ansiedad y sirve de poco, porque la cifra cambia con el lavado. Hay formas mejores de seguirla:</p>
<ol>
<li>Haz una foto al mes de la raya y la coronilla, con la misma luz y el pelo seco.</li>
<li>Apunta cuándo empezó y qué pasó en los cuatro meses anteriores: fiebre, cirugía, dieta, parto, medicamentos.</li>
<li>Mira si lo que cae es un pelo entero, con un bultito claro en un extremo, o un trozo roto.</li>
</ol>
<p>Existe una prueba de lavado que usan los especialistas: tras cinco días sin champú, se recogen y cuentan los pelos que salen al lavar. Más de cien orienta a efluvio, y la proporción de pelos muy finos y cortos, a alopecia androgenética. Interprétala con un profesional.</p>
<h2>Qué puedes hacer en casa</h2>
<p>Ningún champú ni remedio casero sustituye el tratamiento de una alopecia, pero sí puedes cuidar el terreno:</p>
<ul>
<li>Sigue una dieta con suficiente proteína, hierro y zinc (lo explicamos en <a href="alimentacion-pelo-sano.html">alimentación para un pelo sano</a>).</li>
<li>Evita peinados tirantes y el calor excesivo de planchas y secadores.</li>
<li>Lava el pelo con la frecuencia que necesites: lavarlo no provoca caída, los pelos que salen ya estaban sueltos.</li>
<li>Si quieres probar remedios como el <a href="aceite-de-romero-para-el-pelo.html">aceite de romero</a> o el masaje, hazlo sabiendo que su evidencia es limitada.</li>
</ul>

<h2>Cuándo ir al médico</h2>
<p>Pide cita con tu médico de familia o un dermatólogo si:</p>
<ul>
<li>La caída abundante dura más de 3 meses.</li>
<li>Aparecen calvas, zonas con la piel lisa o con descamación.</li>
<li>Notas que la raya se ensancha o que clarean la coronilla o las entradas.</li>
<li>Hay picor intenso, dolor, rojez o costras.</li>
<li>La caída va acompañada de cansancio, cambios de peso o alteraciones de la regla.</li>
</ul>
<p>Un análisis de sangre con hierro, ferritina, tiroides y vitamina D suele ser el primer paso. Para la alopecia androgenética existen tratamientos con buena evidencia, como el minoxidil, que siempre deben valorarse con un profesional.</p>
"""),

dict(
slug="caspa-dermatitis-seborreica",
title="Caspa: por qué aparece y cómo eliminarla",
short="Caspa",
desc="La caspa es una forma leve de dermatitis seborreica. Te explicamos sus causas, qué champús anticaspa funcionan y cómo usarlos correctamente.",
cat="Problemas",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Borda y Wikramanayake, 2015. Revisión sobre dermatitis seborreica y caspa', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4852869/'),
('AAD: cómo tratar la caspa', 'https://www.aad.org/public/diseases/hair-and-scalp-problems/dandruff-how-to-treat'),
('Satchell y colaboradores, 2002. Ensayo con champú de árbol de té al 5 % en 126 personas', 'https://pubmed.ncbi.nlm.nih.gov/12451368/'),
('Comité científico europeo (SCCS), 2025. Dictamen final sobre el aceite de árbol de té', 'https://health.ec.europa.eu/latest-updates/sccs-final-opinion-tea-tree-oil-2025-11-14_en'),
('Reglamento (UE) 2021/1902, que prohíbe la piritiona de zinc en cosméticos (BOE/DOUE, en español)', 'https://www.boe.es/doue/2021/387/L00120-00125.pdf'),
],
body="""
<p>La caspa afecta a casi la mitad de los adultos en algún momento de su vida. No es contagiosa ni se debe a falta de higiene, aunque lavar poco el pelo puede hacerla más visible. Entender por qué aparece ayuda a elegir el tratamiento correcto.</p>

<h2>Qué es la caspa</h2>
<p>La piel del cuero cabelludo se renueva continuamente y las células muertas se desprenden de forma invisible. En la caspa, esa renovación se acelera y las células se desprenden en grupos, formando las escamas blancas o amarillentas que vemos en el pelo y en la ropa oscura.</p>
<p>La caspa se considera la forma más leve de la <strong>dermatitis seborreica</strong>, una inflamación de las zonas de la piel con más glándulas sebáceas: cuero cabelludo, cejas, alas de la nariz y detrás de las orejas.</p>

<h2>Por qué aparece</h2>
<p>Intervienen tres factores a la vez:</p>
<ul>
<li><strong>Grasa:</strong> el sebo de la piel es el alimento de una levadura llamada <em>Malassezia</em>, que todos tenemos.</li>
<li><strong>La levadura <em>Malassezia</em>:</strong> al descomponer el sebo produce ácidos grasos que irritan la piel.</li>
<li><strong>Sensibilidad individual:</strong> en algunas personas esa irritación provoca inflamación y descamación, y en otras no.</li>
</ul>
<p>Por eso la caspa suele empeorar en invierno, con el estrés, el cansancio y en épocas de lavados poco frecuentes, y mejora en verano con el sol.</p>

<h2>Caspa o cuero cabelludo seco</h2>
<p>Se confunden a menudo, pero se tratan de forma diferente:</p>
<ul>
<li><strong>Caspa:</strong> escamas más grandes, a veces amarillentas y grasientas, con picor y en ocasiones rojez.</li>
<li><strong>Piel seca:</strong> escamas pequeñas, finas y blancas, sensación de tirantez, sin grasa. Mejora con hidratación y empeora con lavados agresivos.</li>
</ul>
<p>Si dudas, lee nuestra guía sobre el <a href="cuero-cabelludo-seco.html">cuero cabelludo seco</a>.</p>

<h2>Los champús anticaspa que funcionan</h2>
<p>La base del tratamiento son los champús con principios activos antifúngicos o que frenan la descamación. Los más estudiados son:</p>
<ul>
<li><strong>Ketoconazol (1–2 %):</strong> antifúngico, muy eficaz en dermatitis seborreica.</li>
<li><strong>Sulfuro de selenio:</strong> reduce la renovación celular y la levadura. Puede decolorar el pelo teñido o canoso.</li>
<li><strong>Ciclopirox:</strong> antifúngico de farmacia.</li>
<li><strong>Ácido salicílico:</strong> ayuda a despegar escamas gruesas, aunque puede resecar.</li>
</ul>

<h2>Cómo usar el champú anticaspa</h2>
<ol>
<li>Aplica el champú sobre el cuero cabelludo, no sobre las puntas.</li>
<li>Masajea con las yemas de los dedos y déjalo actuar de <strong>3 a 5 minutos</strong>: el principio activo necesita tiempo.</li>
<li>Aclara bien y aplica acondicionador solo de medios a puntas si lo necesitas.</li>
<li>Úsalo de 2 a 3 veces por semana durante 2 a 4 semanas y después una vez por semana como mantenimiento.</li>
<li>Si deja de funcionar, alterna entre dos champús con principios activos distintos.</li>
</ol>

<h2>Remedios caseros: qué esperar</h2>
<p>El aceite de árbol de té es el remedio natural con mejor respaldo: un ensayo con 126 personas encontró mejoría con un champú al 5 % frente a placebo (Satchell y colaboradores, 2002). La mejoría fue del 41 % con el árbol de té y del 11 % con el placebo. Ese 5 % supera el máximo del 2 % que el comité científico europeo consideró seguro para champús en 2025, así que no intentes imitarlo en casa. Nunca debe aplicarse puro, porque irrita y puede causar alergia de contacto. El aloe vera puede calmar el picor, pero su evidencia es escasa. Evita los aceites espesos en la raíz: alimentan a la <em>Malassezia</em> y pueden empeorar la caspa.</p>

<h2>La piritiona de zinc ya no está permitida en cosméticos</h2>
<p>Muchas guías, sobre todo traducidas de Estados Unidos, siguen recomendando la piritiona de zinc. En la Unión Europea está prohibida en los cosméticos desde el 1 de marzo de 2022. La razón es legal y preventiva: se clasificó como tóxica para la reproducción y no se demostró que faltaran alternativas, aunque el comité científico europeo la había considerado segura en champús hasta el 1 %. Si la usaste en el pasado, no hay motivo para alarmarse; si compras fuera de la UE, revisa la etiqueta.</p>
<h2>Si el champú no te funciona, revisa esto</h2>
<div class="scroll"><table class="stack"><thead><tr><th>Fallo habitual</th><th>Cómo corregirlo</th></tr></thead><tbody><tr><td>Aclarar enseguida</td><td>Respeta el tiempo del envase: algunos piden de 5 a 10 minutos</td></tr><tr><td>Aplicarlo en el largo</td><td>Reparte el pelo por rayas y ponlo sobre la piel</td></tr><tr><td>Dejarlo al mejorar</td><td>Pasa a la frecuencia de mantenimiento, no a cero</td></tr><tr><td>Usar siempre el mismo sin resultado</td><td>Cambia a otro principio activo</td></tr><tr><td>Echar aceite para la descamación</td><td>Evítalo en la raíz; la levadura se alimenta de grasa</td></tr></tbody></table></div>
<h2>Pelo rizado y caspa</h2>
<p>En pelo rizado o muy seco no hace falta lavar a diario. La Academia Americana de Dermatología propone usar el champú anticaspa una vez por semana, solo en la piel, y cuidar el largo con otro producto. Con pelo liso o graso aconseja unas dos veces por semana, y champú normal el resto de los días.</p>
<h2>Cuándo consultar</h2>
<ul>
<li>Si no mejora tras 4 semanas de champú anticaspa usado correctamente.</li>
<li>Si aparecen placas rojas gruesas con escamas plateadas, que pueden indicar psoriasis.</li>
<li>Si hay costras, supuración, dolor o caída de pelo en la zona.</li>
<li>Si la descamación se extiende a cara, pecho o cejas con mucha rojez.</li>
</ul>
"""),

dict(
slug="cuero-cabelludo-graso",
title="Cuero cabelludo graso: guía para controlarlo",
short="Cuero cabelludo graso",
desc="Por qué se engrasa el pelo tan rápido, hábitos que lo empeoran, cada cuánto lavarlo y qué champús y rutinas ayudan a controlar el sebo.",
cat="Cuidados",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Punyani y colaboradores, 2021. Frecuencia de lavado y estado del cuero cabelludo (financiado por Procter & Gamble)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8138261'),
('Academia Americana de Dermatología (AAD): consejos para un pelo sano', 'https://www.aad.org/public/everyday-care/hair-scalp-care/hair/healthy-hair-tips'),
('Borda y Wikramanayake, 2015. Revisión sobre dermatitis seborreica y caspa', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4852869/'),
('Gavazzoni Dias, 2015. Revisión sobre cosmética capilar', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4387693/'),
],
body="""
<p>Lavar el pelo por la mañana y tenerlo apelmazado por la tarde es frustrante. El cuero cabelludo graso es muy común y, aunque no se puede cambiar la naturaleza de la piel, sí se puede controlar bastante con buenos hábitos.</p>

<h2>Por qué se engrasa el pelo</h2>
<p>Cada folículo tiene una glándula sebácea que produce sebo, una mezcla de lípidos que protege la piel y el pelo. La cantidad que produces depende sobre todo de:</p>
<ul>
<li><strong>Genética:</strong> es el factor principal.</li>
<li><strong>Hormonas:</strong> los andrógenos estimulan las glándulas. Por eso la grasa aumenta en la adolescencia y puede variar con el ciclo menstrual.</li>
<li><strong>Clima:</strong> el calor y la humedad aumentan la sensación de grasa.</li>
<li><strong>Tipo de pelo:</strong> el pelo fino y liso deja que el sebo baje más rápido por el tallo y se nota antes.</li>
</ul>

<h2>Hábitos que lo empeoran</h2>
<ul>
<li>Tocarse el pelo constantemente con las manos.</li>
<li>Aplicar acondicionador o mascarilla en la raíz.</li>
<li>Usar agua muy caliente en el lavado.</li>
<li>Cepillar en exceso, que reparte el sebo desde la raíz a todo el pelo.</li>
<li>No lavar cepillos, gorros y fundas de almohada.</li>
<li>Abusar del champú en seco durante días, que se acumula en el cuero cabelludo.</li>
</ul>

<h2>¿Lavarlo a menudo produce más grasa?</h2>
<p>Es una de las creencias más extendidas y no hay pruebas sólidas de que lavar el pelo con frecuencia haga que produzca más sebo. La producción de grasa se regula por hormonas, no por lo que pase en la superficie. Si tu cuero cabelludo es graso, <strong>lavarlo cada día o cada dos días con un champú suave no es perjudicial</strong>. Lo que sí puede ocurrir es que un champú demasiado agresivo irrite la piel y aumente la sensación de incomodidad.</p>

<h2>Cómo lavar un cuero cabelludo graso</h2>
<ol>
<li>Usa agua templada, no caliente.</li>
<li>Aplica el champú solo en el cuero cabelludo y masajea con las yemas, sin uñas.</li>
<li>Si el pelo sigue graso al aclarar, haz una segunda aplicación más corta.</li>
<li>Aplica el acondicionador únicamente de medios a puntas y aclara a fondo.</li>
<li>Seca la raíz primero, con el secador a temperatura media.</li>
</ol>

<h2>Qué champú elegir</h2>
<p>Busca champús suaves o "equilibrantes" para uso frecuente. Algunos ingredientes pueden ayudar a sentir el pelo limpio más tiempo, como la arcilla o el ácido salicílico. Si además tienes caspa, un champú anticaspa, como los de ketoconazol, dos veces por semana tratará los dos problemas. Las fórmulas muy ricas, con siliconas pesadas o aceites, tienden a apelmazar.</p>

<h2>Trucos entre lavados</h2>
<ul>
<li>Peinados recogidos con volumen en la raíz disimulan el segundo día.</li>
<li>El champú en seco es útil de forma ocasional; cepíllalo bien y no lo uses varios días seguidos.</li>
<li>Lava cepillos y peines cada semana y cambia la funda de la almohada con frecuencia.</li>
<li>Un aclarado final con vinagre de manzana muy diluido es popular, aunque su evidencia es escasa y sin diluir puede irritar.</li>
</ul>

<h2>Lo que ocurre al lavar más: un estudio</h2>
<p>Un trabajo publicado en 2021 preguntó y examinó a 1.500 personas en China, y después pidió a otras 60, que se lavaban como mucho dos veces por semana, que lo hicieran a diario durante cuatro semanas. Con el lavado diario bajaron la grasa y la descamación, y no se encontró daño medible en el pelo.</p>
<p>Tiene dos límites importantes. Lo pagó por completo Procter &amp; Gamble, que fabrica champús, y los participantes tenían el pelo liso, así que no sirve para pelo rizado o afro. Aun así, encaja con lo que aconsejan los dermatólogos: si tu raíz es grasa, puedes lavarla a diario.</p>
<h2>Plan de prueba de tres semanas</h2>
<ol>
<li><strong>Semana 1.</strong> Lava cada vez que lo notes graso, con un champú suave y acondicionador solo en las puntas. Apunta cuántas horas aguanta limpio.</li>
<li><strong>Semana 2.</strong> Mantén el ritmo y quita los productos de peinado con aceites o siliconas pesadas. Lava cepillos y funda de almohada.</li>
<li><strong>Semana 3.</strong> Si no hay cambio, prueba un champú con más poder limpiador en uno de cada dos lavados.</li>
</ol>
<p>Compara tus notas. Si aguanta más en la segunda semana, el problema era el producto y no tu piel.</p>
<h2>Grasa, caspa o acumulación</h2>
<div class="scroll"><table class="stack"><thead><tr><th>Pista</th><th>Lo más probable</th></tr></thead><tbody><tr><td>Brillo uniforme, sin escamas</td><td>Cuero cabelludo graso</td></tr><tr><td>Grasa con escamas amarillentas y picor</td><td>Dermatitis seborreica</td></tr><tr><td>Tacto ceroso incluso recién lavado</td><td>Restos de producto o agua con mucha cal</td></tr></tbody></table></div>
<h2>Cuándo consultar</h2>
<p>Si la grasa va acompañada de descamación amarillenta, rojez o picor, puede tratarse de <a href="caspa-dermatitis-seborreica.html">dermatitis seborreica</a>. Si aparece de forma brusca junto con acné, aumento de vello o alteraciones de la regla, conviene comentarlo con el médico para descartar causas hormonales.</p>
"""),

dict(
slug="cuero-cabelludo-seco",
title="Cuero cabelludo seco: causas y cómo cuidarlo",
short="Cuero cabelludo seco",
desc="Tirantez, picor y escamas finas: cómo distinguir el cuero cabelludo seco de la caspa y qué cambios en tu rutina lo alivian.",
cat="Cuidados",
date="2026-12-07",
updated="2026-12-26",
sources=[
('AAD: ¿cuero cabelludo seco o algo más?', 'https://www.aad.org/public/everyday-care/hair-scalp-care/scalp/dry-scalp-conditions'),
('Academia Americana de Dermatología (AAD): consejos para un pelo sano', 'https://www.aad.org/public/everyday-care/hair-scalp-care/hair/healthy-hair-tips'),
('Borda y Wikramanayake, 2015. Revisión sobre dermatitis seborreica y caspa', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4852869/'),
],
body="""
<p>Si notas tirantez después de lavar el pelo, picor leve y unas escamas muy finas y blancas, es probable que tengas el cuero cabelludo seco. Es especialmente frecuente en invierno y en personas con piel seca en el resto del cuerpo.</p>

<h2>Síntomas típicos</h2>
<ul>
<li>Sensación de tirantez, sobre todo después del lavado.</li>
<li>Picor leve o moderado.</li>
<li>Escamas pequeñas, finas y blancas, sin aspecto grasiento.</li>
<li>Pelo que también tiende a estar seco, áspero o con electricidad estática.</li>
</ul>

<h2>Diferencia con la caspa</h2>
<p>La caspa se relaciona con un exceso de grasa y con la levadura <em>Malassezia</em>; sus escamas son más grandes y a veces amarillentas. El cuero cabelludo seco, en cambio, tiene poca grasa y una barrera cutánea debilitada. Tratarlo con champús anticaspa fuertes puede empeorarlo. Si tienes dudas, consulta nuestra guía sobre la <a href="caspa-dermatitis-seborreica.html">caspa</a>.</p>

<h2>Causas frecuentes</h2>
<ul>
<li><strong>Clima frío y seco</strong> y la calefacción, que reducen la humedad ambiental.</li>
<li><strong>Agua muy caliente</strong> en la ducha, que arrastra los lípidos protectores.</li>
<li><strong>Champús agresivos</strong> o lavados excesivos para tu tipo de piel.</li>
<li><strong>Dermatitis atópica</strong> o tendencia a eccema.</li>
<li><strong>Reacción a productos</strong> como tintes, perfumes o conservantes, que puede causar dermatitis de contacto.</li>
<li><strong>Edad:</strong> la producción de sebo disminuye con los años.</li>
</ul>

<h2>Rutina para el cuero cabelludo seco</h2>
<ol>
<li><strong>Reduce la frecuencia de lavado</strong> a una o dos veces por semana si tu pelo lo permite.</li>
<li><strong>Usa agua templada</strong> y termina con un aclarado algo más fresco.</li>
<li><strong>Elige un champú suave</strong>, sin sulfatos fuertes y sin perfume, o una crema limpiadora.</li>
<li><strong>Prelavado con aceite:</strong> unas gotas de aceite ligero (jojoba, almendras) en el cuero cabelludo 20 minutos antes de lavar.</li>
<li><strong>Acondicionador siempre</strong> en medios y puntas, y mascarilla semanal si el pelo también está seco.</li>
<li><strong>Seca con suavidad</strong>, sin frotar, y evita el secador muy caliente cerca de la piel.</li>
</ol>

<h2>Remedios caseros que pueden ayudar</h2>
<p>El gel de aloe vera puro puede calmar el picor aplicado 20 minutos antes del lavado. Los aceites vegetales ligeros funcionan como emolientes. La evidencia científica de estos remedios es limitada, y siempre conviene hacer antes una prueba en una pequeña zona de piel. Tienes más opciones en nuestra guía de <a href="remedios-caseros-para-el-pelo.html">remedios caseros para el pelo</a>.</p>

<h2>Cuatro problemas que parecen sequedad</h2>
<div class="scroll"><table class="stack"><thead><tr><th>Problema</th><th>Qué lo distingue</th><th>A quién acudir</th></tr></thead><tbody><tr><td>Caspa</td><td>Escamas que van y vienen, piel más grasa</td><td>Farmacia; dermatólogo si no mejora</td></tr><tr><td>Psoriasis</td><td>Placas con escama gruesa plateada</td><td>Dermatólogo</td></tr><tr><td>Tiña</td><td>Zonas sin pelo o con pelos rotos, más en niños. Se contagia</td><td>Pediatra o médico</td></tr><tr><td>Queratosis actínica</td><td>Zona áspera, como papel de lija, en piel muy expuesta al sol</td><td>Dermatólogo sin demora: puede evolucionar a cáncer de piel</td></tr></tbody></table></div>
<p>La última pasa desapercibida a menudo en personas mayores o calvas, porque no suele picar.</p>
<h2>Encuentra al culpable en cuatro semanas</h2>
<p>Muchas veces la causa está en la ducha. En lugar de comprar algo nuevo, empieza por quitar:</p>
<ol>
<li><strong>Semana 1:</strong> baja la temperatura del agua. Es gratis y suele ser lo que más se nota.</li>
<li><strong>Semana 2:</strong> retira lacas, champú en seco y cualquier producto perfumado que toque la piel.</li>
<li><strong>Semana 3:</strong> cambia a un champú suave sin medicar.</li>
<li><strong>Semana 4:</strong> ajusta la frecuencia. Espaciar ayuda si hay sequedad, pero si aumentan las escamas probablemente sea caspa y necesites lo contrario.</li>
</ol>
<h2>El aceite, con una condición</h2>
<p>Un aceite ligero antes del lavado puede aliviar la tirantez de una piel seca. Si lo que tienes es caspa, puede empeorarla, porque la levadura implicada se alimenta de grasa. Por eso conviene tener claro el problema antes de aplicarlo en la raíz.</p>
<h2>Cuándo ir al dermatólogo</h2>
<ul>
<li>Si el picor no te deja dormir o aparecen heridas por rascarte.</li>
<li>Si hay placas rojas, grietas o supuración.</li>
<li>Si el picor y la rojez aparecen después de usar un tinte, sobre todo con hinchazón de cara o párpados: es una urgencia.</li>
<li>Si no mejora en unas semanas con estos cambios.</li>
</ul>
"""),

dict(
slug="aceite-de-romero-para-el-pelo",
title="Aceite de romero para el pelo: qué dice la ciencia y cómo usarlo",
short="Aceite de romero",
desc="El aceite de romero se ha hecho viral contra la caída. Analizamos el estudio en que se basa, cómo aplicarlo de forma segura y qué resultados esperar.",
cat="Remedios",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Panahi y colaboradores, 2015. Aceite de romero frente a minoxidil al 2 %', 'https://pubmed.ncbi.nlm.nih.gov/25842469/'),
('Koyama y colaboradores, 2016. Masaje del cuero cabelludo en nueve hombres', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4740347'),
('Aceites alternativos en la alopecia androgenética y areata: revisión', 'https://pubmed.ncbi.nlm.nih.gov/43040807/'),
],
body="""
<p>El aceite de romero se ha convertido en uno de los remedios capilares más populares en redes sociales, con promesas de pelo más denso y largo. Te contamos qué hay detrás de esa fama y cómo usarlo si quieres probarlo.</p>

<h2>El estudio que lo hizo famoso</h2>
<p>La mayor parte de la popularidad del romero procede de un ensayo publicado en 2015 por Panahi y colaboradores. En él, unos 100 hombres con alopecia androgenética usaron durante seis meses aceite de romero o minoxidil al 2 %. Al final, ambos grupos mostraron un aumento similar del número de pelos, y el picor fue más frecuente con minoxidil.</p>
<p>Es un resultado interesante, pero tiene limitaciones importantes:</p>
<ul>
<li>Es un único estudio, con pocos participantes y solo hombres.</li>
<li>Se comparó con minoxidil al 2 %, la concentración más baja; en hombres se suele usar al 5 %.</li>
<li>No hubo grupo placebo, así que no sabemos cuánto habría mejorado sin tratamiento.</li>
<li>No se ha replicado en ensayos grandes e independientes.</li>
</ul>
<p>Por eso, en CapilarTalk clasificamos su evidencia como <strong>limitada</strong>: prometedora, pero insuficiente para recomendarlo como tratamiento de la alopecia.</p>

<h2>Cómo podría actuar</h2>
<p>Se ha propuesto que algunos componentes del romero, como el ácido carnósico, podrían mejorar la circulación local y tener efecto antiinflamatorio. También es posible que parte del beneficio se deba al masaje diario que implica aplicarlo, aunque las pruebas a favor del masaje también son muy flojas.</p>

<h2>Cómo usarlo de forma segura</h2>
<ol>
<li><strong>Dilúyelo siempre.</strong> El aceite esencial puro irrita. Mezcla de 2 a 3 gotas por cada cucharada de un aceite portador como jojoba, almendras o coco fraccionado.</li>
<li><strong>Haz una prueba</strong> en la piel del antebrazo y espera 24 horas.</li>
<li>Aplica la mezcla en el cuero cabelludo con las yemas de los dedos y masajea de 3 a 5 minutos.</li>
<li>Déjalo actuar unas horas o toda la noche y lávalo después con champú.</li>
<li>Repítelo de 2 a 3 veces por semana. Si quieres valorar resultados, necesitas al menos 3 a 6 meses.</li>
</ol>
<p>También puedes usar champús o lociones que ya incluyan extracto de romero, que son más cómodos y suelen estar bien formulados.</p>

<h2>El dato que casi nadie cuenta</h2>
<p>A los <strong>tres meses</strong>, ninguno de los dos grupos había mejorado de forma significativa. El aumento apareció a los seis. Los vídeos con resultados espectaculares en cuatro semanas no encajan con el único ensayo que se cita para respaldarlos.</p>
<p>Otro matiz: el picor aumentó en los dos grupos respecto al inicio. Fue más frecuente con minoxidil, pero el romero tampoco estuvo libre de él.</p>
<h2>¿Y si el mérito es del masaje?</h2>
<p>El estudio japonés sobre masaje se hizo con nueve hombres sin calvicie, durante 24 semanas. El pelo de la zona tratada pasó de 0,085 a 0,092 milímetros de grosor. No aumentó el número de pelos ni la velocidad de crecimiento, no hubo diferencias claras frente al lado sin masaje y lo financió en parte una empresa de productos capilares. Es una pista muy débil.</p>
<h2>Romero o minoxidil: comparación honesta</h2>
<div class="scroll"><table class="stack"><thead><tr><th></th><th>Aceite de romero</th><th>Minoxidil tópico</th></tr></thead><tbody><tr><td>Estudios en personas</td><td>Un ensayo con 100 hombres</td><td>Muchos ensayos, en hombres y mujeres</td></tr><tr><td>Control de calidad</td><td>Cosmético; la composición varía entre marcas</td><td>Medicamento con dosis conocida</td></tr><tr><td>Molestias</td><td>Irritación, alergia, grasa</td><td>Irritación, caída inicial pasajera, vello en otras zonas</td></tr><tr><td>Quién lo supervisa</td><td>Nadie, salvo que preguntes</td><td>Farmacéutico o dermatólogo</td></tr></tbody></table></div>
<h2>Agua de romero: ¿sirve lo mismo?</h2>
<p>La infusión casera no es lo que se probó. Contiene otras sustancias y en cantidades desconocidas, y no hay ensayos que midan su efecto en la caída. Si te gusta usarla como aclarado, prepárala el mismo día y deséchala después, porque no lleva conservantes.</p>
<h2>Precauciones</h2>
<ul>
<li>No lo apliques sobre heridas ni piel irritada.</li>
<li>Evita el contacto con los ojos.</li>
<li>Si tienes el cuero cabelludo graso o con caspa, los aceites portadores espesos pueden empeorarlo.</li>
<li>En embarazo, lactancia, epilepsia o si tomas medicación, consulta antes con un profesional.</li>
</ul>

<h2>¿Merece la pena?</h2>
<p>Si tienes una caída leve y te apetece probar algo natural, el aceite de romero bien diluido es una opción razonable y de bajo riesgo. Pero si notas que pierdes densidad de forma progresiva, no esperes meses con remedios caseros: los tratamientos médicos actuales funcionan mejor cuanto antes se empiezan. Repasa las causas en nuestra guía sobre la <a href="caida-del-cabello-causas.html">caída del cabello</a>.</p>
"""),

dict(
slug="remedios-caseros-para-el-pelo",
title="Remedios caseros para el pelo: cuáles funcionan y cuáles no",
short="Remedios caseros",
desc="Aceite de coco, aloe vera, cebolla, vinagre de manzana, huevo… Revisamos los remedios caseros más populares para el pelo según la evidencia disponible.",
cat="Remedios",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Rele y Mohile, 2003. Aceites mineral, de girasol y de coco frente al daño capilar', 'https://pubmed.ncbi.nlm.nih.gov/12715094/'),
('Satchell y colaboradores, 2002. Ensayo con champú de árbol de té al 5 % en 126 personas', 'https://pubmed.ncbi.nlm.nih.gov/12451368/'),
('Comité científico europeo (SCCS), 2025. Dictamen final sobre el aceite de árbol de té', 'https://health.ec.europa.eu/latest-updates/sccs-final-opinion-tea-tree-oil-2025-11-14_en'),
('Panahi y colaboradores, 2015. Aceite de romero frente a minoxidil al 2 %', 'https://pubmed.ncbi.nlm.nih.gov/25842469/'),
('Koyama y colaboradores, 2016. Masaje del cuero cabelludo en nueve hombres', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4740347'),
('Sharquie y Al-Obaidi, 2002. Zumo de cebolla en la alopecia areata', 'https://pubmed.ncbi.nlm.nih.gov/12126069/'),
],
body="""
<p>Los remedios caseros para el pelo se transmiten de generación en generación y ahora también se viralizan en redes. Algunos tienen cierto respaldo científico, otros son inofensivos pero inútiles y unos pocos pueden irritar. Esta es nuestra revisión honesta.</p>

<h2>Cómo valoramos la evidencia</h2>
<ul>
<li><strong>Buena:</strong> varios ensayos clínicos o uso médico establecido.</li>
<li><strong>Moderada:</strong> algún ensayo controlado con resultados positivos.</li>
<li><strong>Limitada:</strong> estudios muy pequeños, de laboratorio o solo experiencia popular.</li>
</ul>

<h2>Aceite de coco: evidencia limitada contra la rotura</h2>
<p>Es de los pocos aceites que penetran en el interior del pelo. Un estudio de laboratorio (Rele y Mohile, 2003) mostró que aplicado antes del lavado reduce la pérdida de proteína del cabello. Úsalo en medios y puntas 20 o 30 minutos antes de lavar. Evítalo en la raíz si tienes caspa o el cuero cabelludo graso.</p>

<h2>Aceite de árbol de té: evidencia moderada contra la caspa</h2>
<p>Un ensayo con 126 personas mostró mejoría de la caspa con un champú al 5 %. En 2025, el comité científico europeo consideró seguro un máximo del 2 % en champús, menos que en aquel ensayo. Compra uno formulado en vez de mezclarlo en casa, y nunca lo uses puro: puede producir alergia de contacto.</p>

<h2>Aceite de romero: evidencia limitada contra la caída</h2>
<p>Un ensayo pequeño de 2015 lo comparó con minoxidil al 2 % con resultados similares. Lo analizamos a fondo en nuestro artículo sobre el <a href="aceite-de-romero-para-el-pelo.html">aceite de romero</a>.</p>

<h2>Masaje del cuero cabelludo: evidencia limitada</h2>
<p>Un estudio japonés de 2016 con solo 9 hombres encontró pelo algo más grueso tras 24 semanas de masaje diario de 4 minutos, pero no más cantidad de pelo ni diferencias claras frente a la zona sin masaje. Es gratis y relajante; hazlo con las yemas y sin fuerza.</p>

<h2>Aloe vera: evidencia limitada para el picor</h2>
<p>Se ha estudiado muy poco en el cuero cabelludo. El gel puro puede calmar un cuero cabelludo seco o irritado. Comprueba que no lleve alcohol ni perfume.</p>

<h2>Zumo de cebolla: evidencia limitada para la alopecia areata</h2>
<p>Un estudio de 2002 con 38 personas con alopecia areata parcheada encontró más repoblación con zumo de cebolla que con agua. Es un estudio muy pequeño, el olor es intenso y la irritación frecuente. La alopecia areata necesita valoración médica.</p>

<h2>Vinagre de manzana: evidencia escasa</h2>
<p>Se usa diluido como último aclarado para dar brillo, ya que baja el pH del pelo y alisa la cutícula. No hay estudios clínicos que demuestren beneficios para el cuero cabelludo, y sin diluir puede provocar quemaduras químicas. Si lo pruebas: una cucharada en un vaso de agua, una vez por semana.</p>

<h2>Mascarillas de huevo, aguacate o plátano</h2>
<p>Tienen un efecto cosmético emoliente: pueden dejar el pelo más suave temporalmente, igual que un acondicionador. No aportan "proteína" que repare el pelo de forma duradera, porque el tallo es tejido muerto. Aclara el huevo con agua tibia, no caliente, para que no cuaje.</p>

<h2>Resumen: qué esperar de cada remedio</h2>
<div class="scroll"><table class="stack"><thead><tr><th>Remedio</th><th>Para qué</th><th>Evidencia</th><th>Principal riesgo</th></tr></thead><tbody><tr><td>Champú con árbol de té</td><td>Caspa</td><td>Moderada</td><td>Alergia de contacto</td></tr><tr><td>Aceite de coco</td><td>Rotura</td><td>Limitada (laboratorio)</td><td>Empeorar la caspa</td></tr><tr><td>Aceite de romero</td><td>Caída</td><td>Limitada</td><td>Irritación</td></tr><tr><td>Masaje</td><td>Caída</td><td>Limitada</td><td>Ninguno relevante si es suave</td></tr><tr><td>Zumo de cebolla</td><td>Alopecia areata</td><td>Limitada</td><td>Irritación y retrasar la consulta</td></tr><tr><td>Aloe vera</td><td>Picor</td><td>Limitada</td><td>Alergia, poco frecuente</td></tr><tr><td>Vinagre diluido</td><td>Brillo</td><td>Sin ensayos</td><td>Quemadura si no se diluye</td></tr></tbody></table></div>
<h2>Tres preguntas antes de probar un remedio viral</h2>
<ol>
<li><strong>¿Con quién se comparó?</strong> Si no hay un grupo que usara otra cosa, no se sabe si la mejoría habría llegado sola. En la alopecia areata, por ejemplo, entre un 34 y un 50 % se recupera durante el primer año sin tratamiento.</li>
<li><strong>¿Cuántas personas eran?</strong> Con nueve o cuarenta participantes, el azar pesa mucho.</li>
<li><strong>¿Se midió en personas o en mechones?</strong> El laboratorio sirve para entender el pelo, pero no demuestra que vayas a notarlo.</li>
</ol>
<h2>Lo que no recomendamos</h2>
<ul>
<li><strong>Aceites esenciales puros</strong> de cualquier tipo sobre la piel.</li>
<li><strong>Ajo crudo</strong> sobre el cuero cabelludo: puede causar quemaduras.</li>
<li><strong>Zumo de limón con sol</strong> para aclarar: reseca y puede causar reacciones en la piel.</li>
<li><strong>Bicarbonato como champú:</strong> su pH alcalino daña la cutícula.</li>
</ul>

<h2>Regla de oro</h2>
<p>Prueba cualquier mezcla nueva en una pequeña zona de piel 24 horas antes. Y si el problema es una caída importante, calvas o picor intenso, los remedios caseros no deben retrasar la consulta con un dermatólogo.</p>
"""),

dict(
slug="alimentacion-pelo-sano",
title="Vitaminas y alimentos para un pelo sano",
short="Alimentación y pelo",
desc="Qué nutrientes necesita el folículo, qué carencias se relacionan con la caída y cuándo tiene sentido tomar suplementos para el pelo.",
cat="Alimentación",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Almohanna y colaboradores, 2019. Vitaminas y minerales en la caída del pelo (revisión)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6380979/'),
('Dieta y salud capilar: revisión sistemática de 17 estudios', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13338483/'),
('Chang y colaboradores, 2023. Hierro y alopecia femenina (155 mujeres)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10683524/'),
],
body="""
<p>El folículo piloso es uno de los tejidos del cuerpo que más rápido se divide. Por eso es sensible a lo que comemos: cuando faltan nutrientes, el cuerpo prioriza órganos vitales y el pelo es de lo primero en resentirse.</p>

<h2>Proteína: la materia prima</h2>
<p>El pelo está formado casi por completo por queratina, una proteína. Las dietas muy bajas en proteína o con pérdida de peso rápida pueden provocar <a href="efluvio-telogeno-estres.html">efluvio telógeno</a> meses después. Fuentes: huevos, lácteos, legumbres, pescado, carne, tofu y frutos secos.</p>

<h2>Hierro</h2>
<p>Es la carencia nutricional más estudiada en relación con la caída. Unas reservas bajas de hierro (ferritina), incluso sin anemia, se asocian a caída difusa, sobre todo en mujeres en edad fértil. Fuentes: carnes rojas, mejillones, legumbres, espinacas y frutos secos. La vitamina C de frutas y verduras mejora la absorción del hierro de origen vegetal.</p>
<p>No tomes suplementos de hierro sin un análisis: el exceso también es perjudicial.</p>

<h2>Zinc</h2>
<p>Participa en la división celular del folículo. Su déficit se relaciona con caída y pelo frágil. Fuentes: marisco, carne, semillas de calabaza, legumbres y cereales integrales.</p>

<h2>Vitamina D</h2>
<p>Se han encontrado niveles bajos en personas con varios tipos de alopecia, aunque no está claro si es causa o consecuencia. Se obtiene sobre todo con exposición solar moderada, y en menor medida con pescado azul y huevo.</p>

<h2>Biotina: la más vendida, la menos necesaria</h2>
<p>La biotina (vitamina B7) aparece en casi todos los suplementos para el pelo. Su déficit sí causa caída, pero es poco frecuente en personas con una dieta normal. No hay pruebas de que tomarla ayude si tus niveles son normales. Además, en dosis altas puede <strong>alterar análisis de sangre</strong>, como los de tiroides o los marcadores cardiacos, así que avisa siempre a tu médico si la tomas.</p>

<h2>Omega-3 y otros nutrientes</h2>
<ul>
<li><strong>Omega-3:</strong> contribuyen a la salud de la piel. Pescado azul, nueces, chía y lino.</li>
<li><strong>Vitamina B12 y ácido fólico:</strong> su carencia puede acompañar a la caída, sobre todo en dietas veganas sin suplementar B12.</li>
<li><strong>Selenio y vitamina A:</strong> necesarios, pero su exceso por suplementos <em>provoca</em> caída. Más no es mejor.</li>
</ul>

<h2>¿Funcionan los suplementos para el pelo?</h2>
<p>Solo cuando corrigen una carencia real. Si tu dieta es variada y tus análisis están bien, es poco probable que un suplemento cambie tu pelo. Si notas una caída persistente, tu médico decidirá qué análisis pedir. Suelen incluir hemograma, ferritina y tiroides; medir zinc o B12 a todo el mundo no está justificado con los datos actuales.</p>

<h2>Lo que dicen los estudios sobre la dieta</h2>
<p>Una revisión sistemática reciente reunió 17 estudios sobre alimentación y pelo. Sus conclusiones son más modestas que los titulares:</p>
<div class="scroll"><table class="stack"><thead><tr><th>Factor</th><th>Qué se ha visto</th><th>Cuánto fiarse</th></tr></thead><tbody><tr><td>Vitamina D</td><td>Tres de los estudios la relacionan con alopecias más intensas; otro no</td><td>No aclara qué es causa y qué efecto</td></tr><tr><td>Hierro</td><td>Un estudio notó mejoría con suplementos en mujeres con alopecia</td><td>Un solo estudio</td></tr><tr><td>Proteína</td><td>Su falta redujo el grosor del bulbo</td><td>Ensayo de 1971 con seis personas</td></tr><tr><td>Bebidas azucaradas</td><td>Asociadas a más caída en hombres jóvenes</td><td>Una encuesta; no prueba la causa</td></tr><tr><td>Alcohol</td><td>Resultados contradictorios</td><td>Sin conclusión clara</td></tr></tbody></table></div>
<h2>Dietas para adelgazar sin perder pelo</h2>
<p>La caída tras una dieta suele llegar dos o tres meses después, cuando ya casi no la relacionas con ella. Para reducir el riesgo:</p>
<ul>
<li>Evita los planes muy restrictivos y las pérdidas rápidas sin control profesional.</li>
<li>Incluye una fuente de proteína en cada comida principal.</li>
<li>No elimines grupos enteros de alimentos sin un sustituto.</li>
<li>Si te han operado para perder peso, sigue la suplementación pautada y acude a las revisiones.</li>
</ul>
<h2>Cuándo consultar</h2>
<p>Pide cita si la caída dura más de tres meses, si sigues una dieta vegana sin suplemento de B12, si tienes reglas abundantes o si has perdido peso sin buscarlo. Lleva apuntados todos los suplementos que tomas, con su composición: algunos repiten vitamina A o selenio, que en exceso también hacen caer el pelo.</p>
<h2>Un menú amigo del pelo</h2>
<ul>
<li><strong>Desayuno:</strong> yogur con nueces, semillas y fruta.</li>
<li><strong>Comida:</strong> lentejas con verduras y un cítrico de postre.</li>
<li><strong>Cena:</strong> salmón o sardinas con ensalada y pan integral.</li>
</ul>
"""),

dict(
slug="efluvio-telogeno-estres",
title="Efluvio telógeno: la caída por estrés y cómo se recupera",
short="Efluvio telógeno",
desc="Qué es el efluvio telógeno, por qué aparece meses después del desencadenante, cuánto dura y qué puedes hacer mientras el pelo se recupera.",
cat="Problemas",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Efluvio telógeno: revisión de 2019', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6709511/'),
('Inicio y duración del efluvio telógeno tras la COVID-19 (30 pacientes)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8294706/'),
('Caída posparto: cuestionario a 331 mujeres de Tokio', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10846762/'),
('Almohanna y colaboradores, 2019. Vitaminas y minerales en la caída del pelo (revisión)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6380979/'),
],
body="""
<p>De repente se te cae el pelo a puñados en la ducha y no sabes por qué. Si unos meses antes pasaste por una enfermedad, un parto o una época de mucho estrés, es probable que se trate de un efluvio telógeno, la causa más frecuente de caída aguda.</p>

<h2>Qué ocurre en el folículo</h2>
<p>Normalmente solo un 10 a 15 % del pelo está en fase de reposo (telógena). Ante una agresión importante para el organismo, muchos folículos en crecimiento pasan a la vez a esa fase de reposo. Como el reposo dura unos tres meses, la caída no aparece cuando ocurre el problema, sino <strong>unos 2 o 3 meses después</strong> (antes, si hubo fiebre alta), lo que hace que mucha gente no relacione una cosa con la otra.</p>

<h2>Desencadenantes habituales</h2>
<ul>
<li>Fiebre alta o infecciones, incluida la COVID-19.</li>
<li>Parto (efluvio posparto, muy frecuente hacia el tercer o cuarto mes).</li>
<li>Cirugías y anestesias generales.</li>
<li>Estrés emocional intenso: un duelo, una ruptura, problemas laborales graves.</li>
<li>Dietas estrictas, pérdida de peso rápida o trastornos alimentarios.</li>
<li>Déficit de hierro o alteraciones de tiroides.</li>
<li>Inicio o retirada de algunos medicamentos, incluidos anticonceptivos hormonales.</li>
</ul>

<h2>Calculadora: ¿qué pudo provocarlo?</h2>
<p>Indica cuándo empezaste a notar más caída y te diremos en qué fechas buscar el desencadenante.</p>
<div class="panel tool" id="efcalc"><div class="field"><label for="efdate">Empecé a notar la caída hacia el…</label><input type="date" id="efdate"></div><p id="efout" aria-live="polite">Elige una fecha para ver el resultado.</p><noscript><p>Sin JavaScript: resta entre 2 y 4 meses a la fecha en que empezó la caída.</p></noscript></div>
<p class="small">Es una orientación basada en los plazos publicados, no un diagnóstico. La fecha no sale de tu dispositivo.</p>
<h2>Los plazos cambian según la causa</h2>
<div class="scroll"><table class="stack"><thead><tr><th>Desencadenante</th><th>Cuándo suele empezar la caída</th></tr></thead><tbody><tr><td>Cirugía, dieta estricta o estrés intenso</td><td>Unos 3 meses después</td></tr><tr><td>Parto</td><td>Entre 2 y 4 meses después</td></tr><tr><td>Fiebre alta</td><td>Entre 2 y 6 semanas después</td></tr><tr><td>COVID-19</td><td>Unos 45 días después, en un estudio con 30 personas</td></tr><tr><td>Dejar minoxidil o finasterida</td><td>Entre 3 y 4 meses después</td></tr></tbody></table></div>
<h2>¿Merece la pena tomar algo?</h2>
<p>En un efluvio agudo, el tratamiento principal es corregir la causa y esperar. Como la mayoría se recupera, es fácil atribuir la mejoría a las cápsulas o ampollas que coincidieron con ella. Si hay un déficit demostrado, tiene sentido corregirlo; sin él, no hay pruebas sólidas de que un suplemento acelere la recuperación.</p>
<h2>Cómo se reconoce</h2>
<ul>
<li>Caída difusa por toda la cabeza, sin calvas.</li>
<li>Pelos con una pequeña bolita blanca en la raíz (el bulbo en reposo).</li>
<li>Al tirar suavemente de un mechón salen varios pelos con facilidad.</li>
<li>Puede notarse menos volumen, sobre todo en las sienes.</li>
</ul>

<h2>Cuánto dura</h2>
<p>En el efluvio agudo, la caída intensa suele durar de 3 a 6 meses y el pelo se recupera en 6 a 12 meses una vez eliminado el desencadenante. Los pelos nuevos se ven como pelitos cortos en la línea de la frente. Cuando la caída dura más de 6 meses se habla de efluvio crónico, que requiere estudio médico.</p>

<h2>Qué puedes hacer</h2>
<ol>
<li><strong>Identificar la causa</strong> mirando atrás 2 o 3 meses.</li>
<li><strong>Pedir un análisis</strong> para descartar falta de hierro, tiroides o vitamina D.</li>
<li><strong>Comer bien</strong>, con suficiente proteína. Lo explicamos en <a href="alimentacion-pelo-sano.html">alimentación para un pelo sano</a>.</li>
<li><strong>Tratar el pelo con suavidad:</strong> peinados sueltos, menos calor y nada de decoloraciones durante unos meses.</li>
<li><strong>Seguir lavándolo con normalidad:</strong> los pelos que caen al lavar ya estaban desprendidos.</li>
<li><strong>Cuidar el estrés</strong>, porque la ansiedad por la caída puede prolongarla.</li>
</ol>

<h2>Cuándo consultar</h2>
<p>Consulta si la caída dura más de 3 meses, si aparecen calvas, si notas que la raya se ensancha (puede ser una alopecia androgenética que se ha hecho visible) o si va acompañada de otros síntomas como cansancio o cambios de peso. Más información en nuestra guía general sobre la <a href="caida-del-cabello-causas.html">caída del cabello</a>.</p>
"""),

dict(
slug="puntas-abiertas-pelo-quebradizo",
title="Puntas abiertas y pelo quebradizo: cómo prevenirlos",
short="Puntas abiertas",
desc="Por qué se abren las puntas y se parte el pelo, qué hábitos lo dañan y cómo protegerlo del calor, los tintes y el sol.",
cat="Cuidados",
date="2026-12-07",
updated="2026-12-26",
sources=[
('AAD: hábitos que dañan el pelo y cómo evitarlos', 'https://www.aad.org/public/diseases/hair-loss/insider/stop-damage'),
('Gavazzoni Dias, 2015. Revisión sobre cosmética capilar', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4387693/'),
('Rele y Mohile, 2003. Aceites mineral, de girasol y de coco frente al daño capilar', 'https://pubmed.ncbi.nlm.nih.gov/12715094/'),
('Ideas preconcebidas sobre el cuidado del pelo, 2025', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12094410/'),
],
body="""
<p>El pelo que ves fuera del cuero cabelludo es tejido muerto: no puede repararse a sí mismo. Por eso, cuidar el tallo consiste sobre todo en prevenir el daño. Una melena de 30 centímetros tiene unos dos años y medio de historia de lavados, cepillados, sol y calor.</p>

<h2>Cómo es un pelo por dentro</h2>
<p>Cada pelo tiene una capa externa de escamas superpuestas, la <strong>cutícula</strong>, que protege la <strong>corteza</strong>, donde están las fibras de queratina que dan resistencia. Cuando la cutícula se levanta o se pierde, la corteza queda expuesta, el pelo pierde brillo, se enreda y acaba partiéndose o abriéndose en las puntas.</p>

<h2>Qué daña el pelo</h2>
<ul>
<li><strong>Calor:</strong> planchas y tenacillas a alta temperatura, y el secador muy cerca.</li>
<li><strong>Química:</strong> decoloraciones, tintes permanentes, alisados y permanentes.</li>
<li><strong>Fricción:</strong> cepillar con fuerza, sobre todo en mojado, frotar con la toalla o dormir sobre fundas ásperas.</li>
<li><strong>Ambiente:</strong> sol, cloro de piscinas y agua salada.</li>
<li><strong>Tensión:</strong> gomas con metal y recogidos muy apretados.</li>
</ul>

<h2>¿Se pueden reparar las puntas abiertas?</h2>
<p>No de forma definitiva. Algunos sérums y acondicionadores "sellan" temporalmente las puntas, pegando las fibras abiertas hasta el siguiente lavado. Es un efecto cosmético útil, pero la única solución real es <strong>cortar</strong> la parte dañada. Un saneado de 1 a 2 centímetros cada 8 a 12 semanas evita que la abertura suba por el tallo.</p>

<h2>Rutina de prevención</h2>
<ol>
<li><strong>Acondicionador en cada lavado</strong>, de medios a puntas.</li>
<li><strong>Desenreda en mojado con peine de púas anchas</strong>, empezando por las puntas y subiendo poco a poco.</li>
<li><strong>Seca presionando</strong> con toalla de microfibra o una camiseta de algodón, sin frotar.</li>
<li><strong>Protector térmico siempre</strong> antes de secador, plancha o tenacillas.</li>
<li><strong>Temperatura moderada:</strong> en planchas, no superes los 185 °C, y menos aún en pelo fino o decolorado.</li>
<li><strong>Prelavado con aceite de coco</strong> en las puntas, que reduce la pérdida de proteína según estudios de laboratorio.</li>
<li><strong>Mascarilla semanal</strong> si tu pelo está teñido o es rizado.</li>
<li><strong>Funda de satén o seda</strong> y gomas sin metal.</li>
</ol>

<h2>Pelo teñido o decolorado</h2>
<p>La decoloración abre la cutícula y rompe enlaces internos del pelo. Deja al menos 6 a 8 semanas entre decoloraciones, retoca solo la raíz y valora tratamientos con tecnología de reconstrucción de enlaces, que reducen la rotura. En verano, protege el pelo del sol con gorro o productos con filtro.</p>

<h2>¿Se rompe o se cae? Compruébalo</h2>
<div class="scroll"><table class="stack"><thead><tr><th></th><th>Rotura</th><th>Caída desde la raíz</th></tr></thead><tbody><tr><td>Longitud</td><td>Trozos cortos y desiguales</td><td>Pelos del largo de tu melena</td></tr><tr><td>Extremo</td><td>Sin bulbo</td><td>Con un bultito claro</td></tr><tr><td>Dónde se nota</td><td>Frizz, puntas ralas, mechones cortos</td><td>Menos densidad en raíz y raya</td></tr><tr><td>Qué hacer</td><td>Revisar calor, química y fricción</td><td>Buscar la causa con un médico</td></tr></tbody></table></div>
<h2>Por qué la plancha en húmedo es lo peor</h2>
<p>Con el pelo mojado, el agua del interior puede hervir y formar burbujas dentro de la fibra. Se conoce como <em>bubble hair</em> y deja puntos huecos por los que el pelo se parte. El protector térmico reparte el calor y reduce ese riesgo, pero no lo elimina: el pelo debe estar seco del todo.</p>
<h2>Tintes y decoloración: cómo espaciar el daño</h2>
<ul>
<li>Alarga los retoques. La Academia Americana de Dermatología propone 8 a 10 semanas, y más en invierno.</li>
<li>Haz un solo proceso cada vez. Si vas a alisar o permanentar y también teñir, deja al menos dos semanas entre ambos.</li>
<li>Elige un tono cercano al tuyo: aclarar mucho castiga más que oscurecer.</li>
</ul>
<h2>Orden de prioridades si solo cambias una cosa</h2>
<p>Empieza por lo que haces más a menudo. Un secado brusco diario suma más que un tinte cada tres meses. Para la mayoría, el orden razonable es: desenredar mejor, dejar de frotar con la toalla, bajar la temperatura y, por último, cambiar de productos. Es un criterio práctico, no el resultado de un estudio.</p>
<h2>Cuándo consultar</h2>
<p>Si lo que cae son pelos enteros con bulbo, si la rotura aparece sin que hayas usado calor ni química, o si notas zonas con menos densidad, consulta con un dermatólogo. Lee nuestra guía sobre la <a href="caida-del-cabello-causas.html">caída del cabello</a>.</p>
"""),

dict(
slug="cada-cuanto-lavar-el-pelo",
title="¿Cada cuánto hay que lavarse el pelo?",
short="Frecuencia de lavado",
desc="No hay una frecuencia única: depende de tu cuero cabelludo, tu tipo de pelo y tu actividad. Te ayudamos a encontrar la tuya y a lavarlo bien.",
cat="Cuidados",
date="2026-12-07",
updated="2026-12-26",
sources=[
('Academia Americana de Dermatología (AAD): consejos para un pelo sano', 'https://www.aad.org/public/everyday-care/hair-scalp-care/hair/healthy-hair-tips'),
('AAD: cuidados del pelo rizado', 'https://www.aad.org/public/everyday-care/hair-scalp-care/hair/curly-hair-care'),
('Punyani y colaboradores, 2021. Frecuencia de lavado y estado del cuero cabelludo (financiado por Procter & Gamble)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8138261'),
('Borda y Wikramanayake, 2015. Revisión sobre dermatitis seborreica y caspa', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4852869/'),
],
body="""
<p>Es una de las preguntas más repetidas y la respuesta corta es: depende. La frecuencia ideal la marca tu cuero cabelludo, no una regla general. Estas pautas te ayudarán a encontrar la tuya.</p>

<h2>Lavarse a diario no es malo</h2>
<p>Lavar el pelo cada día con un champú suave no provoca caída ni, según la evidencia disponible, aumenta la producción de grasa. Los pelos que salen en la ducha ya estaban en fase de reposo y se habrían caído igualmente. Lo que sí puede pasar es que un champú inadecuado reseque el pelo o irrite la piel.</p>

<h2>Frecuencia orientativa según tu cuero cabelludo</h2>
<ul>
<li><strong>Graso:</strong> cada día o cada dos días.</li>
<li><strong>Normal:</strong> de 2 a 3 veces por semana.</li>
<li><strong>Seco:</strong> 1 o 2 veces por semana.</li>
</ul>

<h2>Y según tu tipo de pelo</h2>
<ul>
<li><strong>Liso y fino:</strong> se engrasa visualmente antes; suele necesitar lavados más frecuentes.</li>
<li><strong>Ondulado:</strong> punto intermedio, cada 2 o 3 días.</li>
<li><strong>Rizado o afro:</strong> el sebo baja con dificultad por el tallo y el pelo tiende a la sequedad. Muchas personas lo lavan una vez por semana y usan co-wash (lavado con acondicionador) entre medias.</li>
</ul>

<h2>Otros factores</h2>
<ul>
<li><strong>Deporte y sudor:</strong> si sudas mucho, puedes aclarar con agua o hacer un lavado suave sin necesidad de dos aplicaciones de champú.</li>
<li><strong>Caspa:</strong> lavar con poca frecuencia la empeora. El champú anticaspa debe usarse 2 o 3 veces por semana. Más en nuestro artículo sobre la <a href="caspa-dermatitis-seborreica.html">caspa</a>.</li>
<li><strong>Productos de peinado:</strong> ceras, lacas y champú en seco se acumulan y piden un lavado.</li>
<li><strong>Clima:</strong> en verano, con calor y humedad, solemos necesitar lavar más.</li>
</ul>

<h2>Lo que dicen los datos</h2>
<p>El estudio más amplio sobre esta duda se publicó en 2021. Comparó a 1.500 adultos chinos según las veces que se lavaban el pelo y vio menos descamación en quienes lo hacían más. En una segunda parte, 60 personas pasaron a lavarse a diario durante cuatro semanas: bajó la grasa y no se detectó daño en la fibra.</p>
<p>Antes de sacar conclusiones, ten en cuenta que lo financió un fabricante de champús, Procter &amp; Gamble, y que solo incluyó pelo liso o poco ondulado. No demuestra que todo el mundo deba lavarse a diario, pero sí contradice la idea de que hacerlo estropea el pelo.</p>
<h2>Señales de que debes cambiar la frecuencia</h2>
<div class="scroll"><table class="stack"><thead><tr><th>Señal</th><th>Ajuste</th></tr></thead><tbody><tr><td>Raíz brillante o con olor antes del lavado</td><td>Lava más a menudo</td></tr><tr><td>Escamas grasientas y picor</td><td>Lava más y usa un champú anticaspa</td></tr><tr><td>Tirantez justo después de lavar</td><td>Agua más templada, champú más suave o un día más de margen</td></tr><tr><td>Raíz bien, puntas ásperas</td><td>No cambies la frecuencia: aplica el champú solo en la raíz y más acondicionador</td></tr></tbody></table></div>
<h2>Casos especiales</h2>
<ul>
<li><strong>Pelo rizado o afro:</strong> la Academia Americana de Dermatología aconseja lavar cuando haga falta, con un mínimo de una vez cada dos o tres semanas.</li>
<li><strong>Deporte diario:</strong> si sudas mucho, aclara con agua o usa muy poco champú. Dejar que el sudor se seque puede dar picor.</li>
<li><strong>Tras un tinte:</strong> sigue los tiempos que indique el envase o tu peluquero.</li>
<li><strong>Personas mayores:</strong> la piel produce menos grasa, así que suele bastar con menos lavados.</li>
</ul>
<h2>Cómo lavar bien el pelo</h2>
<ol>
<li>Moja bien el pelo con agua templada.</li>
<li>Pon una cantidad de champú del tamaño de una moneda, emulsiónala en las manos y aplícala en el cuero cabelludo.</li>
<li>Masajea con las yemas de los dedos, sin uñas, durante un minuto.</li>
<li>Aclara: la espuma que baja limpia los largos sin frotarlos.</li>
<li>Aplica acondicionador de medios a puntas, espera 2 minutos y aclara a fondo.</li>
<li>Seca presionando con la toalla.</li>
</ol>

<h2>¿Se puede "acostumbrar" el pelo a lavarse menos?</h2>
<p>Hay quien espacia los lavados poco a poco y nota que aguanta más. Puede deberse a que se acostumbra a la sensación o a que cambia de productos. No hay estudios que demuestren que el cuero cabelludo reduzca su producción de sebo con este método. Si te resulta cómodo, adelante; si te pica o aparece caspa, vuelve a lavar con más frecuencia.</p>

<h2>Encuentra tu rutina</h2>
<p>En la portada de CapilarTalk tienes un <a href="index.html#rutina">generador de rutina capilar</a> que combina tu tipo de cuero cabelludo, de pelo y tus hábitos para proponerte una pauta de partida.</p>
"""),
]
