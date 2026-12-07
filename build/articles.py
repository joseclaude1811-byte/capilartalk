"""Artículos de CapilarTalk. Cada cuerpo es HTML; los <h2> generan el índice automáticamente.
Para añadir un artículo: copia un bloque, cambia slug, título, descripción, fecha y cuerpo, y ejecuta build.py."""

ARTICLES = [
dict(
slug="caida-del-cabello-causas",
title="Caída del cabello: causas, tipos y cuándo preocuparse",
short="Caída del cabello",
desc="Cuánto pelo es normal perder, los tipos de caída más frecuentes (efluvio, alopecia androgenética y areata) y las señales para ir al dermatólogo.",
cat="Problemas",
date="2026-12-07",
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
<p>Es una caída difusa, repartida por toda la cabeza, que aparece de 2 a 3 meses después de un desencadenante: fiebre alta, una cirugía, un parto, un estrés intenso, una dieta muy restrictiva o algunos medicamentos. Suele ser llamativa, pero en la mayoría de casos se recupera sola en 6 a 9 meses cuando desaparece la causa. Le dedicamos un <a href="efluvio-telogeno-estres.html">artículo completo al efluvio telógeno</a>.</p>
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
<li><strong>Piritiona de zinc:</strong> antifúngica y antibacteriana, presente en muchos champús de supermercado.</li>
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
<p>El aceite de árbol de té es el remedio natural con mejor respaldo: un ensayo con 126 personas encontró mejoría con un champú al 5 % frente a placebo (Satchell y colaboradores, 2002). Nunca debe aplicarse puro, porque irrita y puede causar alergia de contacto. El aloe vera puede calmar el picor, pero su evidencia es escasa. Evita los aceites espesos en la raíz: alimentan a la <em>Malassezia</em> y pueden empeorar la caspa.</p>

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
<p>Busca champús suaves o "equilibrantes" para uso frecuente. Algunos ingredientes pueden ayudar a sentir el pelo limpio más tiempo, como la arcilla, el ácido salicílico o el zinc. Si además tienes caspa, un champú con piritiona de zinc o ketoconazol dos veces por semana tratará los dos problemas. Las fórmulas muy ricas, con siliconas pesadas o aceites, tienden a apelmazar.</p>

<h2>Trucos entre lavados</h2>
<ul>
<li>Peinados recogidos con volumen en la raíz disimulan el segundo día.</li>
<li>El champú en seco es útil de forma ocasional; cepíllalo bien y no lo uses varios días seguidos.</li>
<li>Lava cepillos y peines cada semana y cambia la funda de la almohada con frecuencia.</li>
<li>Un aclarado final con vinagre de manzana muy diluido es popular, aunque su evidencia es escasa y sin diluir puede irritar.</li>
</ul>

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
<p>El gel de aloe vera puro puede calmar el picor aplicado 20 minutos antes del lavado. Los aceites vegetales ligeros funcionan como emolientes. La evidencia científica de estos remedios es limitada, pero son seguros si haces antes una prueba en una pequeña zona de piel. Tienes más opciones en nuestra guía de <a href="remedios-caseros-para-el-pelo.html">remedios caseros para el pelo</a>.</p>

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
body="""
<p>El aceite de romero se ha convertido en uno de los remedios capilares más populares en redes sociales, con promesas de pelo más denso y largo. Te contamos qué hay detrás de esa fama y cómo usarlo si quieres probarlo.</p>

<h2>El estudio que lo hizo famoso</h2>
<p>La mayor parte de la popularidad del romero procede de un ensayo publicado en 2015 por Panahi y colaboradores. En él, unos 100 hombres con alopecia androgenética usaron durante seis meses aceite de romero o minoxidil al 2 %. Al final, ambos grupos mostraron un aumento similar del número de pelos, y el grupo del romero refirió menos picor.</p>
<p>Es un resultado interesante, pero tiene limitaciones importantes:</p>
<ul>
<li>Es un único estudio, con pocos participantes y solo hombres.</li>
<li>Se comparó con minoxidil al 2 %, la concentración más baja; en hombres se suele usar al 5 %.</li>
<li>No hubo grupo placebo, así que no sabemos cuánto habría mejorado sin tratamiento.</li>
<li>No se ha replicado en ensayos grandes e independientes.</li>
</ul>
<p>Por eso, en CapilarTalk clasificamos su evidencia como <strong>limitada</strong>: prometedora, pero insuficiente para recomendarlo como tratamiento de la alopecia.</p>

<h2>Cómo podría actuar</h2>
<p>Se ha propuesto que algunos componentes del romero, como el ácido carnósico, podrían mejorar la circulación local y tener efecto antiinflamatorio. También es posible que parte del beneficio se deba al masaje diario que implica aplicarlo, que en otro estudio pequeño se asoció a mayor grosor del pelo.</p>

<h2>Cómo usarlo de forma segura</h2>
<ol>
<li><strong>Dilúyelo siempre.</strong> El aceite esencial puro irrita. Mezcla de 2 a 3 gotas por cada cucharada de un aceite portador como jojoba, almendras o coco fraccionado.</li>
<li><strong>Haz una prueba</strong> en la piel del antebrazo y espera 24 horas.</li>
<li>Aplica la mezcla en el cuero cabelludo con las yemas de los dedos y masajea de 3 a 5 minutos.</li>
<li>Déjalo actuar unas horas o toda la noche y lávalo después con champú.</li>
<li>Repítelo de 2 a 3 veces por semana. Si quieres valorar resultados, necesitas al menos 3 a 6 meses.</li>
</ol>
<p>También puedes usar champús o lociones que ya incluyan extracto de romero, que son más cómodos y suelen estar bien formulados.</p>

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
body="""
<p>Los remedios caseros para el pelo se transmiten de generación en generación y ahora también se viralizan en redes. Algunos tienen cierto respaldo científico, otros son inofensivos pero inútiles y unos pocos pueden irritar. Esta es nuestra revisión honesta.</p>

<h2>Cómo valoramos la evidencia</h2>
<ul>
<li><strong>Buena:</strong> varios ensayos clínicos o uso médico establecido.</li>
<li><strong>Moderada:</strong> algún ensayo controlado con resultados positivos.</li>
<li><strong>Limitada:</strong> estudios muy pequeños, de laboratorio o solo experiencia popular.</li>
</ul>

<h2>Aceite de coco: evidencia moderada contra la rotura</h2>
<p>Es de los pocos aceites que penetran en el interior del pelo. Un estudio de laboratorio (Rele y Mohile, 2003) mostró que aplicado antes del lavado reduce la pérdida de proteína del cabello. Úsalo en medios y puntas 20 o 30 minutos antes de lavar. Evítalo en la raíz si tienes caspa o el cuero cabelludo graso.</p>

<h2>Aceite de árbol de té: evidencia moderada contra la caspa</h2>
<p>Un ensayo con 126 personas mostró mejoría de la caspa con un champú al 5 %. Nunca lo uses puro: añade unas gotas a tu champú o compra uno formulado. Puede producir alergia de contacto.</p>

<h2>Aceite de romero: evidencia limitada contra la caída</h2>
<p>Un ensayo pequeño de 2015 lo comparó con minoxidil al 2 % con resultados similares. Lo analizamos a fondo en nuestro artículo sobre el <a href="aceite-de-romero-para-el-pelo.html">aceite de romero</a>.</p>

<h2>Masaje del cuero cabelludo: evidencia limitada</h2>
<p>Un estudio japonés de 2016 con solo 9 hombres encontró pelo más grueso tras 24 semanas de masaje diario de 4 minutos. Es gratis, relajante y sin riesgos si lo haces con las yemas y sin fuerza.</p>

<h2>Aloe vera: evidencia limitada para el picor</h2>
<p>Un estudio pequeño de 1999 observó menos descamación en dermatitis seborreica con una crema de aloe. El gel puro puede calmar un cuero cabelludo seco o irritado. Comprueba que no lleve alcohol ni perfume.</p>

<h2>Zumo de cebolla: evidencia limitada para la alopecia areata</h2>
<p>Un estudio de 2002 con 38 personas con alopecia areata parcheada encontró más repoblación con zumo de cebolla que con agua. Es un estudio muy pequeño, el olor es intenso y la irritación frecuente. La alopecia areata necesita valoración médica.</p>

<h2>Vinagre de manzana: evidencia escasa</h2>
<p>Se usa diluido como último aclarado para dar brillo, ya que baja el pH del pelo y alisa la cutícula. No hay estudios clínicos que demuestren beneficios para el cuero cabelludo, y sin diluir puede provocar quemaduras químicas. Si lo pruebas: una cucharada en un vaso de agua, una vez por semana.</p>

<h2>Mascarillas de huevo, aguacate o plátano</h2>
<p>Tienen un efecto cosmético emoliente: pueden dejar el pelo más suave temporalmente, igual que un acondicionador. No aportan "proteína" que repare el pelo de forma duradera, porque el tallo es tejido muerto. Aclara el huevo con agua tibia, no caliente, para que no cuaje.</p>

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
<p>Solo cuando corrigen una carencia real. Si tu dieta es variada y tus análisis están bien, es poco probable que un suplemento cambie tu pelo. Lo más útil es pedir a tu médico un análisis con hemograma, ferritina, vitamina D, B12 y tiroides si notas caída persistente.</p>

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
body="""
<p>De repente se te cae el pelo a puñados en la ducha y no sabes por qué. Si unos meses antes pasaste por una enfermedad, un parto o una época de mucho estrés, es probable que se trate de un efluvio telógeno, la causa más frecuente de caída aguda.</p>

<h2>Qué ocurre en el folículo</h2>
<p>Normalmente solo un 10 a 15 % del pelo está en fase de reposo (telógena). Ante una agresión importante para el organismo, muchos folículos en crecimiento pasan a la vez a esa fase de reposo. Como el reposo dura unos tres meses, la caída no aparece cuando ocurre el problema, sino <strong>de 2 a 3 meses después</strong>, lo que hace que mucha gente no relacione una cosa con la otra.</p>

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

<h2>Rotura o caída</h2>
<p>Si los pelos que encuentras son trozos cortos sin bulbo, es rotura. Si tienen una pequeña bolita blanca en un extremo, han caído desde la raíz. Esa diferencia importa: la rotura se previene con cuidados, mientras que la caída puede requerir valoración. Lee nuestra guía sobre la <a href="caida-del-cabello-causas.html">caída del cabello</a>.</p>
"""),

dict(
slug="cada-cuanto-lavar-el-pelo",
title="¿Cada cuánto hay que lavarse el pelo?",
short="Frecuencia de lavado",
desc="No hay una frecuencia única: depende de tu cuero cabelludo, tu tipo de pelo y tu actividad. Te ayudamos a encontrar la tuya y a lavarlo bien.",
cat="Cuidados",
date="2026-12-07",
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
