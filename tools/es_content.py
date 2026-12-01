C = {}

C["blackjack-rules.html"] = ("Reglas del blackjack para principiantes", "Guía para principiantes sobre las reglas del blackjack: valor de las cartas, cómo se juega una ronda y qué significan pedir, plantarse, doblar, separar y rendirse.", """
<p class="lead">El blackjack es un juego de cartas sencillo: acerca el total de tu mano a 21 todo lo que puedas. Esta página explica las reglas y los términos que necesitas antes de aprender la estrategia básica.</p>

<h2>El objetivo</h2>
<p>Juegas uno contra uno contra el crupier. Ganas si terminas más cerca de 21 que el crupier sin pasarte. Superar 21 se llama <strong>pasarse</strong>, y una mano que se pasa pierde de inmediato.</p>

<h2>Valor de las cartas</h2>
<div class="table-wrap"><table>
<tr><th>Carta</th><th>Valor</th></tr>
<tr><td>2–9</td><td>Su número</td></tr>
<tr><td>10, J, Q, K</td><td>10</td></tr>
<tr><td>A (As)</td><td>1 u 11, lo que más convenga</td></tr>
</table></div>
<p>Una mano en la que el As puede contar como 11 sin pasarse es una <strong>mano blanda</strong> (por ejemplo, A+6 = 17 blando). Una mano sin As, o en la que el As solo puede contar como 1, es una <strong>mano dura</strong> (por ejemplo, 10+7 = 17 duro). Esta diferencia es muy importante en la estrategia básica.</p>

<h2>Cómo se juega una ronda</h2>
<ol>
<li>Haces tu apuesta.</li>
<li>Recibes dos cartas y el crupier recibe dos. Una carta del crupier está boca arriba (la <strong>carta visible</strong>) y la otra boca abajo.</li>
<li>Eliges una de las acciones de abajo para completar tu mano.</li>
<li>El crupier descubre la carta oculta y pide cartas según reglas fijas (normalmente hasta llegar a 17 o más).</li>
<li>Se comparan los totales. Un As más una carta de valor 10 como tus dos primeras cartas es un <strong>blackjack</strong>, que normalmente paga 3 a 2.</li>
</ol>

<h2>Acciones del jugador</h2>
<h3>Pedir</h3>
<p>Toma otra carta. Puedes seguir pidiendo mientras no te pases.</p>
<h3>Plantarse</h3>
<p>No tomas más cartas y juegas con el total que tienes.</p>
<h3>Doblar</h3>
<p>Duplicas tu apuesta y recibes <strong>exactamente una</strong> carta más. Es la forma de aprovechar al máximo las situaciones favorables. Algunos casinos solo permiten doblar con totales de 9, 10 y 11.</p>
<h3>Separar</h3>
<p>Cuando tus dos primeras cartas forman una pareja, puedes separarlas en dos manos independientes. La nueva mano necesita una apuesta igual a la original. Poder doblar después de separar se llama <strong>DAS</strong> (Double After Split).</p>
<h3>Rendirse</h3>
<p>Abandonas la mano tras ver tus dos primeras cartas y recuperas la mitad de tu apuesta. Cuando solo puedes rendirte después de que el crupier compruebe si tiene blackjack, se llama <strong>rendición tardía (LS)</strong>. No todos los casinos la ofrecen.</p>

<h2>Cómo juega el crupier</h2>
<p>El crupier no toma decisiones: pide con 16 o menos y se planta con 17 o más. Que el crupier se plante con 17 blando (A+6, etc.), llamado <strong>S17</strong>, o que pida, llamado <strong>H17</strong>, depende del casino. Esta diferencia también afecta a la estrategia básica. Consulta <a href="./house-rules.html">cómo cambian la estrategia básica las reglas de la casa</a> para más detalles.</p>

<div class="note">Cuando conozcas las reglas, lee <a href="./guide.html">qué es la estrategia básica</a>.</div>
""")

C["guide.html"] = ("¿Qué es la estrategia básica del blackjack?", "Qué es la estrategia básica del blackjack, por qué funciona, la idea central de la fuerza del crupier y consejos para memorizarla.", """

<p class="lead">La estrategia básica es una lista con la acción matemáticamente mejor para cada combinación de «tu mano» y «la carta visible del crupier».</p>

<h2>De dónde viene la estrategia básica</h2>
<p>El blackjack es uno de los pocos juegos de casino en los que el jugador toma decisiones reales. Cuándo pides o te plantas cambia tu resultado esperado. Al simular enormes cantidades de manos por ordenador, cada combinación tiene exactamente una acción que da el mejor resultado a largo plazo. Si pones esas acciones en una tabla, obtienes la estrategia básica.</p>
<p>Se dice que jugar con la estrategia básica reduce la ventaja de la casa a menos de un 1 % aproximadamente, frente a jugar por intuición. Minimiza las pérdidas; no garantiza ganar.</p>

<h2>Las tres partes de la estrategia básica</h2>
<p>La estrategia básica se divide en tres tablas según el tipo de mano.</p>
<ul>
<li><a href="./hard-hands.html">Manos duras</a>: manos sin As, o en las que el As solo puede contar como 1 (por ejemplo, 10+6)</li>
<li><a href="./soft-hands.html">Manos blandas</a>: manos en las que un As cuenta como 11 (por ejemplo, A+7)</li>
<li><a href="./pairs.html">Parejas</a>: dos cartas del mismo valor (por ejemplo, 8+8), donde decides si separar</li>
</ul>
<p>El orden habitual es: comprobar primero si es una pareja, luego si es una mano blanda y, por último, tratarla como mano dura.</p>

<h2>La idea central: ¿qué tan fuerte está el crupier?</h2>
<p>Memorizar la estrategia básica de memoria es difícil, pero resulta más fácil cuando entiendes la idea que hay debajo. El factor más importante es si la carta visible del crupier es débil o fuerte.</p>
<div class="table-wrap"><table>
<tr><th>Carta visible</th><th>Situación del crupier</th><th>Tu enfoque general</th></tr>
<tr><td>2–6</td><td>Probable que se pase (débil)</td><td>No pidas sin necesidad; dobla o separa cuando puedas</td></tr>
<tr><td>7–A</td><td>Probable que llegue a 17+ (fuerte)</td><td>Pide para formar tú también una mano fuerte</td></tr>
</table></div>
<p>Un crupier que muestra 5 o 6 se pasa con especial frecuencia, así que ahí es donde la estrategia básica más dobla y separa. Cuando muestra un 10 o un As, es probable que forme una mano fuerte, así que juegas con más cuidado.</p>

<h2>Consejos para memorizarla</h2>
<ol>
<li><strong>Empieza por las manos duras</strong>: son las más frecuentes y sus reglas son sencillas. Aprende primero la base: «plántate con 12–16 contra 2–6 (el 12 solo contra 4–6)».</li>
<li><strong>Aprende primero las parejas imprescindibles</strong>: «separa siempre A-A y 8-8» y «nunca separes 10-10 ni 5-5». Solo estas cuatro ya marcan una gran diferencia.</li>
<li><strong>En las manos blandas, céntrate en A+7</strong>: el 18 blando tiene tres respuestas distintas (plantarse, doblar, pedir), así que es fácil equivocarse.</li>
<li><strong>Responde preguntas en lugar de mirar la tabla</strong>: responder una y otra vez en situaciones parecidas a las reales ayuda a fijarla.</li>
</ol>

<div class="note">Este sitio es para aprendizaje y entretenimiento. Las leyes sobre el juego varían según el país y la región; respeta las leyes de donde vivas. Este sitio no fomenta las apuestas con dinero real.</div>

""")

C["hard-hands.html"] = ("Estrategia básica para manos duras", "Estrategia básica del blackjack para manos duras (sin As), total por total: cómo jugar 12–16, cuándo doblar con 9, 10 y 11, y cuándo rendirse.", """
<p class="lead">Una mano dura es una mano sin As, o una en la que el As solo puede contar como 1. Las manos duras son las más frecuentes, así que apréndelas primero.</p>
<p>Las tablas de abajo suponen unas reglas habituales: varias barajas, el crupier se planta con 17 blando (S17) y sin rendición. Las diferencias por reglas se explican en <a href="./house-rules.html">cómo cambian la estrategia básica las reglas de la casa</a>.</p>

<h2>Tabla de manos duras (S17)</h2>
<div class="table-wrap"><table>
<tr><th>Tu total</th><th>Acción correcta según la carta del crupier</th></tr>
<tr><td>8 o menos</td><td>Pedir siempre</td></tr>
<tr><td>9</td><td>Doblar contra 3–6; en otro caso, pedir</td></tr>
<tr><td>10</td><td>Doblar contra 2–9; pedir contra 10 y A</td></tr>
<tr><td>11</td><td>Doblar contra 2–10; pedir contra A (con H17, doblar también contra A)</td></tr>
<tr><td>12</td><td>Plantarse contra 4–6; en otro caso, pedir</td></tr>
<tr><td>13–16</td><td>Plantarse contra 2–6; pedir contra 7–A</td></tr>
<tr><td>17 o más</td><td>Plantarse siempre</td></tr>
</table></div>

<h2>8 o menos: pide siempre</h2>
<p>Con 8 o menos, ninguna carta puede hacer que te pases. No hay razón para no pedir, así que pide siempre.</p>

<h2>9, 10 y 11: ocasiones para doblar</h2>
<p>Con 9, 10 u 11, sacar una carta de valor 10 (10, J, Q, K) te da un 19–21 fuerte. Las cartas de valor 10 son las más abundantes de la baraja, así que doblar la apuesta contra un crupier débil es rentable.</p>
<ul>
<li><strong>11</strong>: la mejor mano para doblar. Con S17, solo pide cuando el crupier muestra un As.</li>
<li><strong>10</strong>: pide contra un 10 o un As (el crupier también es fuerte); dobla contra todo lo demás.</li>
<li><strong>9</strong>: algo más débil, así que dobla solo cuando el crupier muestra un 3–6 con tendencia a pasarse.</li>
</ul>

<h2>12–16: las «manos débiles» más difíciles</h2>
<p>Con 12–16, pedir arriesga pasarte y plantarte rara vez gana. La carta visible del crupier decide.</p>
<ul>
<li>El crupier muestra <strong>2–6</strong>: es probable que se pase, así que plántate y espera.</li>
<li>El crupier muestra <strong>7–A</strong>: es probable que llegue a 17+, así que acepta el riesgo y pide para mejorar.</li>
</ul>
<p>La excepción es el <strong>12</strong>. Pedir con 12 solo te pasa con una carta de valor 10, así que pides contra un 2 o un 3 del crupier. Plántate solo contra 4–6.</p>

<h2>17 o más: plántate</h2>
<p>Pedir con 17 o más hace que te pases demasiado a menudo, así que plántate siempre.</p>

<h2>Cuando se permite rendirse</h2>
<p>Cuando se permite la rendición tardía, abandonar estas manos con pocas opciones y conservar la mitad de la apuesta es la mejor jugada.</p>
<ul>
<li>16 duro contra 9, 10, A del crupier</li>
<li>15 duro contra 10 del crupier</li>
<li>Con H17, además 15 duro contra A y 17 duro contra A</li>
</ul>

<h2>Errores frecuentes</h2>
<ul>
<li><strong>Plantarse con 16 contra 7</strong>: da miedo, pero un 7 del crupier llega a 17 a menudo, así que pedir pierde menos.</li>
<li><strong>Plantarse con 12 contra 2 o 3</strong>: el 12 es la excepción; pide contra 2 y 3.</li>
<li><strong>No doblar 11 contra 10</strong>: doblar es lo correcto incluso contra un 10 del crupier.</li>
</ul>
""")

C["soft-hands.html"] = ("Estrategia básica para manos blandas", "Estrategia básica del blackjack para manos blandas (un As que cuenta como 11), de A+2 a A+9: cuándo doblar y cómo jugar el difícil 18 blando.", """
<p class="lead">Una mano blanda es una mano en la que un As puede contar como 11 sin pasarse (por ejemplo, A+6 = 17 blando). Como una carta más nunca la hace pasarse, las manos blandas se juegan de forma distinta a las duras.</p>
<p>Las tablas de abajo suponen unas reglas habituales: varias barajas, S17 y sin restricción para doblar.</p>

<h2>Tabla de manos blandas (S17)</h2>
<div class="table-wrap"><table>
<tr><th>Tu mano</th><th>Acción correcta según la carta del crupier</th></tr>
<tr><td>A+2, A+3 (13–14 blando)</td><td>Doblar contra 5–6; en otro caso, pedir</td></tr>
<tr><td>A+4, A+5 (15–16 blando)</td><td>Doblar contra 4–6; en otro caso, pedir</td></tr>
<tr><td>A+6 (17 blando)</td><td>Doblar contra 3–6; en otro caso, pedir</td></tr>
<tr><td>A+7 (18 blando)</td><td>Doblar contra 3–6, plantarse contra 2, 7, 8, pedir contra 9, 10, A</td></tr>
<tr><td>A+8 (19 blando)</td><td>Plantarse siempre (con H17, doblar contra 6)</td></tr>
<tr><td>A+9 (20 blando)</td><td>Plantarse siempre</td></tr>
</table></div>

<h2>Cómo pensar las manos blandas</h2>
<p>Una mano blanda no puede pasarse con la siguiente carta (si sacas una carta alta, el As vuelve a contar como 1). Eso te permite pedir y doblar con más agresividad que con las manos duras.</p>
<p>Sobre todo contra un 4–6 del crupier, este se pasa a menudo mientras tú puedes mejorar sin riesgo, así que doblar la apuesta es la jugada rentable.</p>

<h2>El 17 blando (A+6) es una mano débil</h2>
<p>17 parece fuerte, pero el crupier siempre pide hasta al menos 17, así que el 17 rara vez gana. Con 17 blando puedes pedir sin pasarte, así que no te plantes: pide (o dobla contra 3–6).</p>

<h2>El 18 blando (A+7) es el más fácil de fallar</h2>
<p>El 18 blando es la única mano blanda con tres respuestas según la carta visible.</p>
<ul>
<li><strong>3–6</strong>: el crupier está débil, así que dobla.</li>
<li><strong>2, 7, 8</strong>: 18 basta para plantarse. (Con H17, dobla también contra un 2.)</li>
<li><strong>9, 10, A</strong>: el crupier llega a menudo a 19 o más y el 18 suele perder, así que pide.</li>
</ul>
<p>Pedir con 18 puede sorprender, pero tiene sentido precisamente porque una mano blanda no puede pasarse.</p>

<h2>Cuando solo se puede doblar con 9, 10 y 11</h2>
<p>Algunos casinos solo permiten doblar con totales de 9, 10 y 11. En ese caso, sustituye los casos de «doblar» así:</p>
<ul>
<li>13–17 blando: pedir</li>
<li>18–19 blando: plantarse</li>
</ul>
<p>Elige «Solo 9, 10, 11» en las reglas de la casa del entrenador para practicar con estas sustituciones.</p>
""")

C["pairs.html"] = ("Estrategia básica para parejas (cuándo separar)", "Cuándo separar parejas en el blackjack: por qué siempre se separan A-A y 8-8, por qué nunca se separan 10-10 ni 5-5, y cómo cambia el DAS las parejas bajas.", """
<p class="lead">Cuando tus dos primeras cartas tienen el mismo valor, puedes separarlas en dos manos o jugarlas como una sola. Separar bien convierte una mano débil en dos fuertes, o añade dinero a una situación favorable.</p>
<p>Las tablas de abajo suponen unas reglas habituales: varias barajas y se permite doblar tras separar (DAS).</p>

<h2>Tabla de parejas (con DAS)</h2>
<div class="table-wrap"><table>
<tr><th>Pareja</th><th>Acción correcta según la carta del crupier</th></tr>
<tr><td>A-A</td><td>Separar siempre</td></tr>
<tr><td>10-10</td><td>Nunca separar (plantarse)</td></tr>
<tr><td>9-9</td><td>Separar contra 2–6, 8, 9; plantarse contra 7, 10, A</td></tr>
<tr><td>8-8</td><td>Separar siempre</td></tr>
<tr><td>7-7</td><td>Separar contra 2–7; en otro caso, pedir</td></tr>
<tr><td>6-6</td><td>Separar contra 2–6; en otro caso, pedir</td></tr>
<tr><td>5-5</td><td>Nunca separar (jugar como 10: doblar contra 2–9)</td></tr>
<tr><td>4-4</td><td>Separar contra 5 y 6; en otro caso, pedir</td></tr>
<tr><td>3-3, 2-2</td><td>Separar contra 2–7; en otro caso, pedir</td></tr>
</table></div>

<h2>Separa siempre: A-A y 8-8</h2>
<p><strong>A-A</strong> jugado como una sola mano es un débil 12 blando, pero al separar cada mano empieza desde 11. Una carta de valor 10 da 21, así que separar es mejor en cualquier situación.</p>
<p><strong>8-8</strong> jugado como una sola mano es 16, la mano más difícil de ganar. Dos manos que empiezan en 8 pierden menos, incluso contra un crupier fuerte. (Con H17 y rendición permitida, rendirse es lo mejor solo contra un As del crupier.)</p>

<h2>Nunca separes: 10-10 y 5-5</h2>
<p><strong>10-10</strong> es 20, una mano muy fuerte. Separar significa desperdiciar un 20, así que plántate aunque el crupier parezca débil.</p>
<p>Juega el <strong>5-5</strong> como un total de 10. Dos manos que empiezan en 5 son débiles, pero 10 es una gran mano para doblar. Igual que con 10 duro, dobla contra un 2–9 del crupier.</p>

<h2>9-9: plántate contra un 7</h2>
<p>9-9 es 18. Cuando el crupier muestra un 7, suele terminar en 17, así que plantarse con 18 gana más. Contra un 10 o un As, plantarse también pierde menos que formar dos manos débiles.</p>

<h2>Parejas bajas y DAS</h2>
<p>Con 2-2, 3-3, 4-4 y 6-6, la respuesta depende de si puedes doblar tras separar (DAS). Con DAS, una buena carta tras separar puede doblarse para ganar más, así que separas más a menudo.</p>
<div class="table-wrap"><table>
<tr><th>Pareja</th><th>Con DAS</th><th>Sin DAS</th></tr>
<tr><td>2-2, 3-3</td><td>Separar contra 2–7</td><td>Separar contra 4–7</td></tr>
<tr><td>4-4</td><td>Separar contra 5 y 6</td><td>Nunca separar (pedir)</td></tr>
<tr><td>6-6</td><td>Separar contra 2–6</td><td>Separar contra 3–6</td></tr>
</table></div>
""")

C["house-rules.html"] = ("Cómo cambian la estrategia básica las reglas de la casa", "Cómo cambian la estrategia básica del blackjack las reglas de la casa (S17/H17, DAS, restricciones para doblar, rendición), con ejemplos concretos.", """
<p class="lead">Las reglas del blackjack varían un poco según el casino y la mesa, y la estrategia básica cambia algunas jugadas para adaptarse. El entrenador te permite cambiar estas reglas y practicar.</p>

<h2>S17 y H17 (17 blando del crupier)</h2>
<p>Cuando el crupier tiene 17 blando (A+6, etc.), la regla en la que se planta se llama <strong>S17</strong> y la regla en la que vuelve a pedir se llama <strong>H17</strong>. Con H17 el crupier forma manos más fuertes, así que es algo peor para el jugador.</p>
<p>Las principales jugadas que cambian con H17:</p>
<div class="table-wrap"><table>
<tr><th>Mano</th><th>S17</th><th>H17</th></tr>
<tr><td>11 duro contra A</td><td>Pedir</td><td>Doblar</td></tr>
<tr><td>18 blando (A+7) contra 2</td><td>Plantarse</td><td>Doblar</td></tr>
<tr><td>19 blando (A+8) contra 6</td><td>Plantarse</td><td>Doblar</td></tr>
<tr><td>15 duro contra A (con rendición)</td><td>Pedir</td><td>Rendirse</td></tr>
<tr><td>17 duro contra A (con rendición)</td><td>Plantarse</td><td>Rendirse</td></tr>
<tr><td>8-8 contra A (con rendición)</td><td>Separar</td><td>Rendirse</td></tr>
</table></div>

<h2>DAS (doblar tras separar)</h2>
<p>Esta regla te permite doblar en una mano después de separar. Con DAS, separar las parejas bajas vale más.</p>
<ul>
<li>2-2, 3-3: separar contra 2–7 con DAS, contra 4–7 sin DAS</li>
<li>4-4: separar contra 5 y 6 con DAS, pedir sin DAS</li>
<li>6-6: separar contra 2–6 con DAS, contra 3–6 sin DAS</li>
</ul>
<p>Consulta la <a href="./pairs.html">estrategia básica para parejas</a> para más detalles.</p>

<h2>Restricciones para doblar</h2>
<p>La mayoría de los casinos permiten doblar con cualquier par de cartas iniciales, pero algunos solo con 9, 10 y 11. Entonces no se puede doblar con manos blandas, así que eliges una jugada alternativa:</p>
<ul>
<li>Casos de doblar con 13–17 blando → pedir</li>
<li>Casos de doblar con 18–19 blando → plantarse</li>
</ul>

<h2>Rendición</h2>
<p>Esta regla te permite abandonar tras ver tus dos primeras cartas y recuperar la mitad de la apuesta. Usarla en manos con muy pocas posibilidades de ganar reduce las pérdidas a largo plazo.</p>
<ul>
<li>16 duro contra 9, 10, A</li>
<li>15 duro contra 10</li>
<li>Solo con H17: 15 duro contra A, 17 duro contra A, 8-8 contra A</li>
</ul>
<p>La idea de la rendición no es «abandonar porque puedo perder», sino «abandonar solo cuando abandonar tiene mejor valor esperado». Usarla en otros casos aumenta tus pérdidas.</p>

<h2>Comprueba las reglas antes de practicar</h2>
<p>Si conoces las reglas de la mesa en la que vas a jugar, ajusta las reglas de la casa del <a href="../?lang=es">entrenador</a> para practicar de forma más eficaz. Si no las conoces, empieza con S17, DAS permitido, sin restricción para doblar y sin rendición.</p>
""")

C["privacy-policy.html"] = ("Política de privacidad", "Política de privacidad del Entrenador de estrategia básica de blackjack: cookies, publicidad, analítica y descargo de responsabilidad.", """
<p>El Entrenador de estrategia básica de blackjack («este sitio») respeta tu privacidad y procura proteger adecuadamente la información personal y de uso.</p>

<h2>1. Información recopilada</h2>
<p>Cuando visitas este sitio, información como tu dirección IP, datos del navegador y cookies puede ser recopilada automáticamente por proveedores de publicidad y servicios similares.</p>
<p>Este sitio no tiene formularios y no recopila directamente información personal como tu nombre o tu dirección de correo electrónico.</p>

<h2>2. Uso de la información</h2>
<p>La información recopilada se usa para operar y mejorar este sitio, corregir problemas, analizar el uso y optimizar la publicidad.</p>

<h2>3. Cookies</h2>
<p>Este sitio puede usar cookies por comodidad, para entender el uso y para mostrar anuncios. Las cookies no recopilan directamente información que te identifique, como tu nombre, dirección, correo electrónico o teléfono.</p>
<p>Puedes desactivar las cookies en la configuración de tu navegador, pero algunas funciones pueden volverse más difíciles de usar.</p>

<h2>4. Cómo se guardan tus datos de entrenamiento</h2>
<p>Tus estadísticas, tu lista de repaso y tus reglas de la casa se guardan solo en tu dispositivo (en el almacenamiento local del navegador) y nunca se envían a los servidores de este sitio ni de terceros. Puedes borrar estos datos con «Restablecer estadísticas, historial de repaso y ajustes» en el entrenador o borrando los datos de este sitio en tu navegador.</p>
<p>Para que el sitio funcione sin conexión, un Service Worker guarda temporalmente archivos de páginas y de diseño en tu dispositivo.</p>

<h2>5. Publicidad</h2>
<p>Este sitio usa, o puede usar en el futuro, un servicio de publicidad de terceros (Google AdSense).</p>
<p>Los proveedores externos, incluido Google, usan cookies para mostrar anuncios basados en tus visitas anteriores a este sitio o a otros sitios web.</p>
<p>El uso de cookies publicitarias por parte de Google le permite a él y a sus socios mostrar anuncios basados en tus visitas a este sitio y/o a otros sitios de Internet.</p>
<p>Puedes desactivar la publicidad personalizada en la <a href="https://adssettings.google.com/" target="_blank" rel="noopener noreferrer">configuración de anuncios de Google</a>. También puedes desactivar las cookies de proveedores externos para publicidad personalizada en <a href="https://www.aboutads.info/" target="_blank" rel="noopener noreferrer">aboutads.info</a>.</p>
<p>A los usuarios del Espacio Económico Europeo, el Reino Unido y Suiza se les pide su consentimiento antes de usar cookies para publicidad, cuando la ley lo exige.</p>
<p>Para saber cómo usa Google las cookies en publicidad, consulta las <a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener noreferrer">políticas de publicidad de Google</a>.</p>

<h2>6. Analítica</h2>
<p>Este sitio puede usar herramientas de analítica. Estas herramientas pueden usar cookies para recopilar datos de tráfico.</p>

<h2>7. Descargo de responsabilidad</h2>
<p>Procuramos que la información de este sitio sea correcta, pero no garantizamos su exactitud ni que esté completa.</p>
<p>El responsable de este sitio no acepta ninguna responsabilidad por los daños derivados de su uso.</p>
<p>La estrategia básica que se explica en este sitio es una forma de reducir las pérdidas a largo plazo; no garantiza ganar ni obtener beneficios. El responsable de este sitio no se hace responsable de los resultados de apuestas u otras actividades basadas en la información de este sitio, incluidas las pérdidas económicas.</p>

<h2>8. Enlaces externos</h2>
<p>Este sitio puede contener enlaces a sitios externos. No somos responsables de la información ni de los servicios que ofrezcan.</p>

<h2>9. Cambios en esta política</h2>
<p>Esta política puede cambiar sin previo aviso por cambios en la ley o por necesidades de funcionamiento.</p>

<h2>10. Contacto</h2>
<p>Para preguntas sobre esta política, usa el medio de contacto (GitHub Issues) indicado en la <a href="./contact.html">página de contacto</a>. Las publicaciones en GitHub Issues son públicas y se gestionan según la política de privacidad de GitHub.</p>

<p class="enacted-date">Establecida: 11 de julio de 2026<br>Última actualización: 30 de noviembre de 2026</p>
""")

C["contact.html"] = ("Contacto", "Cómo contactar con el Entrenador de estrategia básica de blackjack. Los informes de errores y comentarios son bienvenidos en GitHub Issues.", """
<p>Para informar de errores, enviar comentarios o hacer preguntas sobre el contenido, usa las opciones de contacto de abajo. Revisaremos tu mensaje y responderemos si es necesario.</p>

<div class="contact-box">
<h2>GitHub Issues (errores y sugerencias)</h2>
<p>Si tienes una cuenta de GitHub, puedes publicar en Issues.</p>
<p><a href="https://github.com/happytaro0103/blackjack-trainer/issues" target="_blank" rel="noopener noreferrer">Abrir GitHub Issues</a></p>
</div>

<div class="contact-box">
<h2>Responsable</h2>
<p>Responsable: happytaro0103<br>
<a href="https://github.com/happytaro0103" target="_blank" rel="noopener noreferrer">Perfil de GitHub</a></p>
</div>

<p class="note">* Las publicaciones en Issues son públicas. No incluyas información personal (nombre, correo electrónico, teléfono, etc.).<br>
* Las respuestas pueden tardar un tiempo.</p>
""")

C["how-to-use.html"] = ('Cómo usar el entrenador', 'Cómo usar el Entrenador de estrategia básica de blackjack: respuestas y explicaciones, repaso espaciado, la tabla de estrategia, cambiar las reglas de la casa y guardar tu progreso.', """
<p class="lead">En el <a href="../?lang=es">Entrenador de estrategia básica de blackjack</a>, miras una mano aleatoria y la carta visible del crupier y eliges la acción correcta.</p>

<h2>Blackjack desde cero</h2>
<p>¿Es tu primera vez con el blackjack? Empieza por «Blackjack desde cero» en el menú. Cinco lecciones cortas explican cómo contar las cartas, cómo se juega una mano, pedir, plantarse y las demás jugadas, y cómo juega el crupier, y te llevan hasta la estrategia básica.</p>
<p>Cada lección es una explicación breve seguida de unas pocas preguntas. Las lecciones terminadas quedan marcadas y, la próxima vez, sigues desde la lección siguiente. Cuando termines las cinco, pasa a la Práctica de jugadas. La primera vez que abres el entrenador aparece una invitación a estas lecciones.</p>

<h2>Responder preguntas</h2>
<p>Después de cada respuesta ves si acertaste y por qué.</p>
<p>Las combinaciones que más te cuestan aparecen con más frecuencia.</p>

<h2>Repaso de las preguntas falladas</h2>
<p>Las preguntas que falles se repasan siguiendo la idea de la curva del olvido de Ebbinghaus. Una pregunta fallada vuelve unas preguntas después para que la corrijas en el momento. Cuando la aciertas, se revisa de nuevo tras 1, 3, 7, 14 y 30 días, y el intervalo crece cada vez. Acertarla después de 30 días la marca como aprendida y la quita de la lista de repaso.</p>

<h2>Práctica de partida</h2>
<p>En la «Práctica de partida» del menú juegas cada mano hasta el final. Si pides, ves la siguiente carta y vuelves a decidir, y las manos separadas se juegan una tras otra. Al final el crupier pide cartas según las reglas de la casa y ves si ganas, pierdes o empatas.</p>
<p>Cada decisión se compara con la estrategia básica. Si te equivocas, se muestra brevemente la jugada correcta (toca «Por qué» para ver el motivo), y la mano sigue con la jugada que elegiste, para que veas adónde lleva el error. Al final de la mano se listan tus errores. Los errores también se añaden a tu lista de repaso con las mismas cartas (las manos de tres o más cartas vuelven tal cual, así que también practicas contar el total).</p>
<p>Puedes perder jugando bien y ganar tras un error, así que fíjate sobre todo en tus decisiones correctas. Las decisiones de la práctica de partida también cuentan en las estadísticas del menú (preguntas, aciertos y aciertos por manos duras, blandas y parejas). No hay fichas ni apuestas: solo se cuentan las victorias, derrotas y empates. Si activas el Seguro en Ajustes, cuando el crupier muestra un as también decides si tomas el seguro (o el pago 1 a 1 si tienes blackjack). La estrategia básica siempre dice que no.</p>

<h2>El sabot y la práctica de conteo de cartas</h2>
<p>En la práctica de partida, las cartas salen de un sabot con el número de barajas elegido en Ajustes (4, 6 u 8), y las cartas repartidas salen del sabot. Cuando queda alrededor de una cuarta parte, se baraja de nuevo antes de la siguiente mano. Las cartas que quedan se muestran en la fila de estadísticas de arriba.</p>
<p>Activa «Práctica de conteo de cartas» en Ajustes y al final de cada mano aparece el botón «Responder el conteo». Responde el conteo corrido Hi-Lo (2–6 = +1, 7–9 = 0, 10, figuras y Ases = −1, sumando todas las cartas desde que se barajó) para ver si acertaste y el conteo real (conteo corrido dividido entre las barajas restantes). Las jugadas correctas siguen siendo la estrategia básica.</p>
<p>Contar cartas no es ilegal, pero muchos casinos no lo aceptan y pueden pedirte que te vayas. Este sitio lo ofrece solo como práctica de aprendizaje.</p>

<h2>Tabla de estrategia</h2>
<p>«Tabla de estrategia» en el menú muestra en cualquier momento la tabla completa para tus reglas actuales. Toca una casilla para ver el porqué.</p>

<h2>Reglas de la casa y guardado del progreso</h2>
<p>Cambia las reglas de la casa (S17/H17, DAS, restricción para doblar, rendición) con el botón ⚙ de la parte superior de la Práctica de jugadas, la Práctica de partida y la Tabla de estrategia, o en la pantalla de Ajustes, y las respuestas y la tabla se ajustan.</p>
<p>El progreso se guarda en tu navegador y puedes llevarlo a otro dispositivo con exportar e importar en la pantalla de Ajustes.</p>
""")
