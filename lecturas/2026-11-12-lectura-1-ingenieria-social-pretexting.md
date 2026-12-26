# Pretexting con ticket falso: cuando el intruso ya está "autorizado"

*Lectura larga · ~20 minutos · Ingeniería social en el datacenter*

---

## Parte 1. La historia que abre la puerta

Eran las 2:47 de la madrugada de un martes. En el piso técnico de un datacenter en Bogotá, el turno 7x24 de soporte de hardware apenas llevaba tres horas. Andrés llevaba quince años en ese oficio: había cambiado miles de discos, reemplazado memorias, diagnosticado placas. Conocía el ruido de cada rack, el olor del aire acondicionado a las tres de la mañana, el peso exacto de una bandeja de servidores. Se sentía en control.

El teléfono del puesto de control sonó. No era el interno, era una línea que no reconocía.

—¿Aló? —contestó, con la voz cansada pero alerta.

—Hola, ¿Andrés? —dijo una voz masculina, segura, sin titubeos—. Te habla Carlos, de Infraestructura de la casa matriz. Disculpá la hora, pero tenemos un problema crítico.

Andrés frunció el ceño. "Carlos" no le sonaba. En quince años había conocido a mucha gente, pero un nombre genérico a las tres de la mañana siempre enciende una luz.

—¿Carlos de qué área, exactamente?

—De la mesa de control de centro de datos, el equipo nuevo de monitoreo. Te paso el número de ticket: INC-2026-0847. Es una falla de firmware en el rack 14, servidor de base de datos primaria. Necesitamos que un técnico vaya, revise el estado de la memoria y haga un ciclo de energía controlado.

Andrés anotó el número. Sonaba legítimo. Tenía el formato correcto de los tickets internos. La urgencia era creíble: a esa hora, cualquier falla en la base de datos principal es una emergencia. El rack 14 existía, y de hecho tenía servidores de base de datos. Todo cuadraba.

—¿Y quién autoriza el ciclo de energía a esta hora? —preguntó, por puro reflejo profesional.

—Ya está aprobado, quedó registrado en el ticket. El cambio es de bajo riesgo, lo validó el supervisor de turno. Mirá, te mando el detalle por el canal interno.

Colgó. Treinta segundos después llegó un mensaje por el canal de chat interno del equipo, con el número de ticket, el servidor, el rack, y una nota de "aprobación" firmada con el nombre de un supervisor que efectivamente existía y estaba de turno esa noche.

Andrés miró el mensaje. Todo parecía en orden. El formato era correcto, el ticket existía, el rack existía, el supervisor existía. ¿Qué más necesitaba?

Cinco minutos después, Andrés estaba frente al rack 14, con la llave de acceso abierta, listo para hacer el ciclo de energía en el servidor de base de datos primaria.

Lo que no sabía: "Carlos" no existía. El ticket era falso, fabricado en minutos con el formato exacto de los tickets reales. El supervisor estaba de turno pero jamás había aprobado nada. Y el objetivo de todo ese teatro no era el servidor: era Andrés. Era ver qué tan lejos llegaría un intruso usando solo un número de ticket inventado y una voz segura.

La historia de Andrés terminó bien —un colega de confianza lo interceptó antes de tocar el servidor— pero la pregunta incómoda queda flotando: ¿cuántos de nosotros habríamos hecho lo mismo que Andrés? ¿Cuántos habríamos confiado en el ticket, la voz y la urgencia?

Esto no es un cuento de hackers con tecnología sofisticada. No hubo exploits, ni malware, ni fuerza bruta. Hubo una llamada, un mensaje y una autoridad fabricada. Esto es **pretexting**, y es la forma más barata y más efectiva de atacar una infraestructura crítica. Hoy vamos a desarmarlo pieza por pieza, desde la perspectiva de quien está en el turno de la madrugada, con el cansancio encima y la presión de no fallar.

---

## Parte 2. Qué es el pretexting y por qué funciona tan bien

Empecemos por el nombre. "Pretexting" viene de "pretexto": el atacante construye una historia falsa (un pretexto) para que la víctima haga algo que no debería. No es un ataque técnico, es un ataque psicológico. El atacante no fuerza la puerta con un código malicioso; la abre convenciendo a alguien de que tiene permiso para entrar.

Es la rama más artesanal de la ingeniería social, y por eso es tan peligrosa. No necesita vulnerabilidades de software. Necesita una persona, un teléfono, y un buen guion.

Pensemos en la anatomía del pretexto de Andrés:

**1. La autoridad fabricada.** El atacante se presentó como "Carlos, de Infraestructura de la casa matriz". No como un proveedor externo ni como un cliente: como una figura interna de mayor jerarquía, con autoridad sobre el área. La autoridad es el combustible del pretexto. Cuando alguien con un cargo superior pide algo "con urgencia", el instinto humano es obedecer, no cuestionar.

**2. La urgencia.** "Problema crítico", "servidor de base de datos primaria", "a esta hora". La urgencia comprime el tiempo de pensamiento. Una persona apurada no verifica. El atacante sabe que a las 3 de la mañana, con una falla crítica encima, el técnico va a priorizar la acción sobre la duda.

**3. La verosimilitud.** El ticket tenía el formato correcto. El rack existía. El supervisor existía. El atacante no inventó un servidor fantasma: usó detalles reales del entorno, obtenidos probablemente de información pública, de conversaciones previas o de un colega comprometido. El pretexto perfecto no se nota porque está hecho de retazos de verdad.

**4. La manipulación de la confianza.** Andrés no desconfiaba de "Carlos" porque "Carlos" sonaba como el tipo de persona con la que Andrés trabaja todos los días. El atacante no atacó la tecnología de Andrés: atacó su sentido de pertenencia, su deseo de ser útil, su miedo a fallar en una emergencia.

Esto último es clave. La ingeniería social no explota la ignorancia; explota la **psicología humana normal**. El deseo de ayudar, el miedo al castigo, la confianza en la autoridad, la tendencia a seguir el guion establecido. Todos somos vulnerables a esto, incluso los más expertos. De hecho, a veces los más expertos son los más vulnerables: llevan tanto tiempo haciendo lo correcto que han dejado de preguntarse por qué lo hacen.

El pretexting es la puerta de entrada. Una vez que el atacante convence a alguien de que tiene permiso, puede pedir credenciales, instalar un dispositivo, copiar un archivo, o simplemente observar. El pretexto no es el ataque final: es la llave que abre el edificio.

---

## Parte 3. El turno de la madrugada: el escenario perfecto

Para entender por qué el pretexting funciona tan bien en un datacenter, hay que entender el turno 7x24. No es un trabajo de oficina con horario de 8 a 5. Es un mundo aparte, con sus propias reglas, sus propios ritmos y sus propias vulnerabilidades.

Vamos a caminar por ese turno como si estuviéramos ahí, con un técnico especialista en hardware de un centro de datos de inteligencia artificial. Es el tipo de instalación donde se entrenan modelos grandes, donde cada rack vale millones, donde un minuto de caída cuesta dinero real y reputación.

**Las 3 de la mañana.** El piso técnico está en penumbra, iluminado por las luces rojas y verdes de los servidores. El ruido es constante: ventiladores, discos, el zumbido de la refrigeración. Hay dos técnicos de turno, uno de ellos especialista. El cansancio es un estado permanente, no un episodio. El cuerpo dice que debería estar durmiendo, pero la mente está entrenada para mantenerse alerta.

**La presión del SLA.** Sobre la mesa hay un contrato de nivel de servicio (SLA) que promete a los clientes un porcentaje altísimo de disponibilidad. Cada minuto de caída se mide, se reporta, se cobra. El técnico sabe que si falla, las consecuencias son reales: reuniones, reportes, tal vez su puesto. Esa presión es exactamente lo que el atacante explota.

**La rotación y la falta de contexto.** En un turno 7x24, la gente rota. El técnico de la madrugada no conoce personalmente a todos los que llaman. Las caras cambian, los nombres se mezclan, los equipos se reorganizan. "Carlos, del equipo nuevo de monitoreo" es perfectamente plausible porque en ese mundo, siempre hay alguien nuevo. El atacante no necesita conocer a la gente: necesita sonar como si la conociera.

**El conocimiento técnico.** Un técnico especialista en hardware de un datacenter de IA sabe cosas que el público no sabe. Sabe qué racks son críticos, qué servidores corren la base de datos, cómo se hace un ciclo de energía, qué llaves abren qué puertas. Ese conocimiento es exactamente lo que el atacante quiere. No quiere que el técnico haga algo mal: quiere que el técnico haga algo *bien*, usando su propio expertise, creyendo que está ayudando.

Aquí está la trampa más cruel del pretexting en un entorno técnico: **el atacante usa la competencia de la víctima contra ella**. El técnico no es un eslabón débil por ignorante; es un eslabón débil precisamente porque sabe hacer el trabajo. Confía en su propio criterio. Y el pretexto está diseñado para que su criterio le diga "esto es legítimo".

Pensemos en un caso concreto dentro de este turno. Digamos que el técnico se llama Laura, y está especializada en el mantenimiento de los servidores de entrenamiento de IA. Son las 4 de la mañana. Recibe una llamada de "Ingeniería de Redes" —otro equipo con autoridad— diciendo que hay un problema de latencia en un enlace crítico y que necesitan que ella "verifique el estado de los adaptadores de red del rack 22" y les reporte los números de serie de los componentes.

Suena inofensivo. Verificar adaptadores de red, reportar números de serie. ¿Qué riesgo hay en eso?

El riesgo es enorme. Los números de serie de componentes de red, combinados con otra información, pueden usarse para fabricar credenciales de garantía, para suplantar el inventario, o para planificar un ataque físico. El técnico no está "solo verificando": está entregando información que el atacante convirtió en munición. Y lo hace con la mejor intención, creyendo que está ayudando a un colega.

O imaginemos a un técnico llamado Jorge. Recibe un correo de "Soporte de Proveedor" —el fabricante de los servidores— diciendo que hay una actualización de firmware "urgente y obligatoria" para prevenir una vulnerabilidad crítica. El correo tiene el logo del fabricante, un enlace a un "portal de descargas" y una fecha límite. Jorge, que quiere hacer su trabajo bien, hace clic en el enlace. El "portal" es falso, y el "firmware" es malware. Jorge no instaló una actualización: instaló una puerta trasera.

El punto es este: en el turno de la madrugada, con el cansancio, la presión del SLA y la rotación de personal, el técnico está programado para confiar. Es su trabajo confiar en los procedimientos, en los tickets, en las llamadas internas. El atacante no rompe esa confianza: la explota.

---

## Parte 4. Los otros disfraces del pretexto

El pretexting no se limita a llamadas telefónicas y tickets falsos. Se disfraza de mil maneras, y todas tienen la misma estructura: una autoridad fabricada, una historia verosímil, y una petición que parece razonable. Vamos a recorrer los más comunes en el mundo del datacenter.

**El falso proveedor.** Un atacante se hace pasar por el fabricante de los servidores, por el proveedor de energía, por la empresa de refrigeración. "Venimos a hacer el mantenimiento preventivo programado." Si el técnico no verifica la orden de trabajo contra el calendario real, el "técnico" entra, instala un dispositivo, copia información, o simplemente deja una puerta abierta. El pretexto del proveedor es peligroso porque juega con la rutina: en un datacenter, los mantenimientos programados son normales.

**El falso auditor.** "Soy el auditor de seguridad, necesito revisar los accesos." La palabra "auditoría" tiene un peso enorme. Nadie quiere bloquear a un auditor, nadie quiere quedar mal ante una auditoría. El atacante usa ese miedo para obtener acceso a registros, a llaves, a la configuración de seguridad. Y la mayor parte de las veces, nadie llama a la oficina de auditoría real para confirmar.

**El falso nuevo empleado.** "Soy el nuevo del equipo, perdí mi tarjeta de acceso, ¿me abrís?" La empatía es un arma. El técnico quiere ayudar al nuevo colega, quiere ser amable, quiere dar una buena impresión. El atacante cuenta con eso. Un "nuevo empleado" que necesita ayuda es un pretexto casi imposible de rechazar sin parecer grosero.

**El falso incidente de seguridad.** "Hay un ataque en curso, necesitamos que desactives temporalmente el firewall para aislar el problema." La urgencia es máxima: un ataque en curso justifica cualquier medida. El técnico, asustado, hace lo que le piden. El "ataque" era falso; la desactivación del firewall era el objetivo real.

**El falso ejecutivo.** "Soy el gerente de TI, estoy en una reunión importante, necesito las credenciales de acceso al sistema de monitoreo, es una emergencia." La autoridad máxima, la urgencia máxima, la petición directa. Es el pretexto más agresivo, y sorprendentemente, uno de los que más funciona. La gente no quiere decirle que no a un ejecutivo.

**El falso mensaje de phishing.** No todo pretexto es una llamada. Un correo o un mensaje de chat que imita a un sistema interno —"tu contraseña va a expirar, haz clic aquí para renovarla"— es también un pretexto: la historia falsa es "esto es un aviso legítimo del sistema". El enlace lleva a una página falsa que roba la credencial.

Todos estos disfraces comparten la misma arquitectura. El atacante construye un escenario donde la víctima tiene una razón *razonable* para hacer lo que se le pide. No pide algo absurdo. Pide algo que, en circunstancias normales, sería perfectamente legítimo. Esa es la genialidad oscura del pretexto: no parece una estafa, parece trabajo normal.

---

## Parte 5. La psicología detrás del engaño

Para defendernos del pretexting, tenemos que entender por qué funciona. No es magia. Es psicología aplicada, y los atacantes la conocen mejor que la mayoría de nosotros.

**El principio de autoridad.** Los seres humanos estamos programados para obedecer a la autoridad. Es un atajo mental: si alguien con un cargo superior pide algo, asumimos que es correcto. El atacante fabrica autoridad con un nombre, un cargo y un tono de voz seguro. No necesita un uniforme ni una insignia: necesita sonar como alguien que manda.

**El principio de urgencia.** La urgencia es el enemigo del pensamiento crítico. Cuando algo es urgente, no tenemos tiempo de verificar. El atacante siempre añade urgencia: "es crítico", "es una emergencia", "tenés que hacerlo ya". La urgencia no solo acelera la acción: justifica la falta de verificación. "No tuve tiempo de verificar porque era urgente."

**El principio de reciprocidad.** Si alguien nos hace un favor, sentimos la necesidad de devolverlo. El atacante puede darnos información útil, ayudarnos con un problema, o simplemente ser amable, para crear una deuda psicológica. Después, cuando pide algo, nos cuesta decir que no.

**El principio de compromiso y coherencia.** Si empezamos a hacer algo, tendemos a seguir haciéndolo para ser coherentes con nosotros mismos. El atacante logra que demos un primer paso pequeño e inofensivo, y luego escala. "Ya me diste el rack, ahora solo necesito el número de serie." Es más fácil seguir que detenerse y admitir que cometimos un error.

**El principio de simpatía.** Nos es más fácil confiar en alguien que nos cae bien. El atacante se presenta como un colega amable, con humor, con empatía. No es un extraño frío: es alguien con quien "da gusto hablar". La simpatía desactiva nuestras defensas.

**El principio de escasez.** "Esta oferta de actualización vence hoy." "Este acceso solo está disponible ahora." La percepción de que algo es escaso o limitado aumenta su valor percibido y reduce nuestro tiempo de decisión.

**El principio de prueba social.** "Todos los demás equipos ya lo hicieron." "Es el procedimiento estándar." Si creemos que los demás ya lo hicieron, confiamos más. El atacante usa la normalidad percibida como prueba de legitimidad.

Estos principios no son malos en sí mismos. Son atajos mentales que usamos todos los días para funcionar. El problema es que el atacante los activa deliberadamente, uno por uno, para construir una trampa perfecta. Y como son atajos automáticos, no los notamos mientras se activan. Solo los vemos en retrospectiva, cuando ya es tarde.

Hay una lección central aquí: **la ingeniería social vence a la tecnología porque ataca el eslabón más impredecible del sistema: la persona.** Puedes tener el firewall más caro del mundo, la encriptación más avanzada, el control de acceso más estricto. Si una persona, cansada a las 3 de la mañana, cree que un extraño tiene permiso, todo eso se cae.

---

## Parte 6. Cinco ideas accionables para blindar tu turno

Todo esto suena abrumador. ¿Cómo se defiende uno de algo que ataca la psicología humana? La respuesta no es volverse paranoico. Es construir hábitos simples que conviertan la verificación en un reflejo. Aquí van cinco ideas concretas, accionables, que puedes aplicar desde tu próximo turno.

### Idea 1. La regla de la llamada de vuelta

La verificación más simple y más efectiva: **si alguien te pide algo por teléfono o por chat, devuelve la llamada por un canal que tú conozcas.** No uses el número del que te llamaron. Usa el número interno, el directorio oficial, el contacto que ya tienes guardado.

En el caso de Andrés, la regla habría sido: "Carlos" llamó desde un número desconocido. Antes de mover un dedo, Andrés debería haber llamado al supervisor real, por el número que él ya conocía, y preguntar: "¿Usted aprobó un ciclo de energía en el rack 14?" El supervisor habría dicho "¿qué?" y el pretexto se habría derrumbado en segundos.

La llamada de vuelta es tan poderosa porque corta el circuito de la autoridad fabricada. El atacante controla el canal por el que te contacta, pero no controla el canal que tú usas para verificar. Al cambiar de canal, sales del escenario que él construyó.

**Hábito:** ante cualquier petición sensible —acceso, cambio de configuración, entrega de información, instalación— haz una llamada de vuelta por un canal verificado. Siempre. Sin excepciones. Es un hábito que se vuelve automático con la práctica.

### Idea 2. El ticket se verifica en el sistema, no en el papel

Un ticket falso se ve idéntico a uno real porque está copiado. La única forma de distinguirlos es verificar en el sistema real de tickets, no en el mensaje que te mandaron.

**Hábito:** nunca actúes sobre un ticket que te llegó por un mensaje, un correo o una llamada. Búscalo tú mismo en el sistema oficial de gestión de tickets. Si no aparece, no existe. Y si no tienes acceso al sistema en ese momento, no actúes hasta que lo tengas.

Esto suena obvio, pero en la práctica, la gente actúa sobre el ticket que "le llegó" sin buscar el original. El atacante cuenta con eso. El ticket falso es una copia; el sistema real es la verdad.

### Idea 3. La regla de las dos personas para acciones críticas

Para las acciones de alto riesgo —ciclo de energía, cambios de configuración, accesos físicos— establece una regla de doble verificación: **nunca actúes solo sobre una petición. Siempre confirma con una segunda persona de confianza.**

No importa si el que pide es un ejecutivo, un proveedor o un colega. Para lo crítico, siempre hay una segunda persona que confirma. En el caso de Andrés, ese segundo par de ojos lo salvó: un colega de confianza lo interceptó antes de tocar el servidor.

**Hábito:** define con tu equipo cuáles son las acciones "críticas" que siempre requieren doble confirmación. Haz una lista corta y clara. Y acostúmbrate a decir: "Para esto necesito confirmar con mi compañero de turno, vuelvo en un momento." Esa frase es un escudo.

### Idea 4. Aprende a decir "no" con elegancia

La ingeniería social funciona porque a la gente le da miedo decir que no. Miedo a parecer incompetente, miedo a ofender a un superior, miedo a quedarse mal con un colega. El atacante cuenta con ese miedo.

**Hábito:** practica frases de rechazo amable y profesional, y úsalas sin culpa. "Entiendo la urgencia, pero necesito verificar esto antes de actuar." "Claro, pero primero confirmo con el sistema." "¿Me puede dar un momento para validar la autorización?" Estas frases no te hacen parecer incompetente: te hacen parecer responsable. Y un atacante, ante una víctima que verifica, suele abandonar el intento y buscar una más fácil.

La clave es que el "no" no sea un rechazo a la persona, sino una adhesión al procedimiento. No estás desconfiando de "Carlos": estás siguiendo el protocolo. Esa distinción hace que decir "no" sea mucho más fácil.

### Idea 5. Convierte la verificación en un juego de equipo

La defensa individual es importante, pero la defensa colectiva es mucho más fuerte. El pretexting se derrumba cuando hay un equipo que se cubre las espaldas.

**Hábito:** establece con tu equipo una cultura donde sea normal preguntar, confirmar y detenerse. Celebra a quien detiene una acción sospechosa, en lugar de castigarlo por "perder tiempo". Comparte los intentos de pretexto que veas: "Hoy me llamó un tal Carlos de Infraestructura, ojo." Cuando un atacante es detectado una vez, su guion queda quemado para todo el equipo.

También funciona al revés: si ves a un compañero a punto de hacer algo que no cuadra, interviene. "Oye, ¿eso lo verificaste?" Esa intervención, hecha con respeto y en el momento correcto, puede ser la diferencia entre un susto y una catástrofe.

---

## Parte 7. El ejercicio para mañana

La teoría es necesaria, pero la defensa real se construye con práctica. Aquí tienes un ejercicio concreto para hacer mañana, en tu turno, que te va a tomar unos minutos y te va a dejar un reflejo nuevo.

### El ejercicio: la cacería de pretextos

**Objetivo:** entrenar tu ojo para detectar los componentes de un pretexto antes de actuar.

**Paso 1. El registro de la mañana.** Al empezar tu turno, toma una hoja (física o digital) y anota tres columnas: **Quién llama**, **Qué pide**, **Cómo lo pide**. Durante todo el turno, cada vez que recibas una llamada, un correo, un mensaje o una visita que pida algo —por pequeño que sea— anótalo. No necesitas escribir mucho: un nombre, una petición, una frase.

**Paso 2. El examen de la tarde.** Al final del turno, relee tu registro y aplica a cada entrada cuatro preguntas:

1. **¿La petición era sensible?** ¿Implicaba acceso, información, cambios o autorización?
2. **¿Verifiqué la identidad?** ¿Hice una llamada de vuelta, busqué el ticket en el sistema, confirmé con alguien?
3. **¿Había urgencia?** ¿Me pidieron que actuara rápido, sin tiempo de verificar?
4. **¿Habría actuado igual a las 3 de la madrugada, cansado y con presión?** Esta es la pregunta más honesta.

**Paso 3. La lección.** Para cada entrada donde la respuesta a "¿verifiqué?" sea "no", pregúntate: ¿qué habría pasado si hubiera sido un atacante real? Y escribe una frase: "La próxima vez, para esto haré X."

**Paso 4. La conversación.** Comparte tu registro con un compañero de turno. Muéstrale las llamadas que recibiste, y pregúntale qué habría hecho él. Escuchar cómo otro aborda la misma situación te da herramientas nuevas y normaliza la conversación sobre seguridad.

**Por qué funciona este ejercicio:** no te pide que memorices reglas. Te pide que observes tu propio comportamiento real durante un día, que identifiques tus puntos ciegos, y que conviertas la verificación en un reflejo consciente. Un solo día de observación te va a mostrar cosas que no sabías de ti mismo: cuánta gente pide cosas, cuántas veces actúas sin verificar, cuánta urgencia hay en tu turno.

Hazlo mañana. No es una tarea enorme: es un registro, cuatro preguntas y una conversación. Pero repite el ejercicio una vez por semana durante un mes, y vas a ver cómo cambia tu comportamiento. La verificación dejará de ser una regla que te impones y se convertirá en un reflejo natural.

---

## Parte 8. El cierre contundente

Volvamos a Andrés, a las 2:47 de la madrugada, al rack 14, al servidor de base de datos primaria.

Lo que salvó a Andrés no fue una tecnología milagrosa. Fue otro ser humano que, en el momento justo, dijo "esperá, esto no cuadra" y lo detuvo. No hubo un exploit. No hubo un algoritmo de detección de intrusos. Hubo un colega que dudó, y esa duda valió más que cualquier firewall.

Esa es la lección que quiero que te lleves de esta lectura: **la defensa contra el pretexting no es tecnológica, es humana.** Y eso es una buena noticia, porque significa que está en tus manos.

No necesitas ser un experto en seguridad para defenderte. Necesitas tres reflejos simples:

**Uno: verifica siempre.** Ante cualquier petición sensible, haz la llamada de vuelta, busca el ticket en el sistema, confirma con una segunda persona. La verificación no te hace lento: te hace confiable.

**Dos: desconfía de la urgencia.** La urgencia es la herramienta favorita del atacante. Cuando alguien te pide que actúes rápido, sin tiempo de verificar, es exactamente el momento de verificar. La urgencia que no soporta una verificación de cinco minutos no es una emergencia real: es una trampa.

**Tres: cuida a tu equipo.** Interviene cuando veas que un compañero está a punto de caer, y deja que te intervengan a ti. La defensa más fuerte no es la del técnico solitario: es la del turno que se cubre las espaldas.

El pretexting existe desde antes que los datacenters, y va a existir después. No es una moda, no es un bug que se pueda parchear. Es una constante de la naturaleza humana: siempre va a haber alguien dispuesto a explotar la confianza de los demás. No podemos eliminar esa realidad. Lo que podemos hacer es no ser la puerta abierta.

La próxima vez que suene el teléfono a las 3 de la madrugada, que llegue un correo con un logo familiar, que un "colega" pida acceso con urgencia, detente. No es paranoia: es profesionalismo. Es la diferencia entre el técnico que actúa y el técnico que piensa. Es la diferencia entre abrir la puerta y preguntar quién llama.

Andrés aprendió esa lección la noche del rack 14. Ahora tú la tienes. No la dejes en el papel: llévala a tu turno, aplícala mañana, y compártela con tu equipo. Porque en la guerra silenciosa contra la ingeniería social, la primera línea de defensa eres tú. Y tú, con un reflejo de verificación, eres más fuerte que cualquier pretexto que hayan inventado.

*— Fin de la lectura —*