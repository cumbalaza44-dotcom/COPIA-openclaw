# Lectura 4: La puerta que se abre por cortesía — Tailgating

## La historia que abre esta lectura

Son las 4:10 de la madrugada en el datacenter. Mr. Jair va saliendo de la sala de control hacia la zona de racks para hacer su ronda de verificación. Al llegar a la puerta de acceso restringido, pasa su tarjeta, la luz verde parpadea, y la puerta se abre con ese sonido mecánico que ya conoce de memoria.

En ese momento, aparece por el pasillo un tipo con overol azul, cargando una caja de herramientas. Camina rápido, con seguridad, como quien conoce el edificio.

—¡Ey, hermano! —le dice al cruzar—. ¿Me puede hacer el favor de sostener la puerta? Se me está cerrando y voy cargado.

Jair sostiene la puerta. El tipo entra. Sonríe, agradece, y se pierde por el pasillo que lleva a la zona de racks.

Tres minutos después, Jair se queda pensando. ¿Quién era ese tipo? ¿Lo había visto antes? ¿Tenía credencial? ¿Estaba registrado como visita? La respuesta a todas esas preguntas era "no sé", y "no sé" es la respuesta más peligrosa que puede haber en un datacenter.

Ese tipo no era de mantenimiento. Era un atacante en prueba de tailgating, y Jair acababa de abrirle la puerta por pura cortesía.

## Qué es el tailgating

El **tailgating** (o "piggybacking") es la técnica de ingeniería social de entrar a un área restringida siguiendo de cerca a una persona autorizada, aprovechando la puerta que esa persona abrió. No se necesita tarjeta, ni código, ni forzar nada: solo se necesita que alguien con acceso sea lo suficientemente amable — o distraído — para dejar pasar a quien no tiene permiso.

Es primo hermano del pretexting (que vimos en la Lectura 1), pero con una diferencia clave: en el pretexting, el atacante te pide algo con una historia inventada. En el tailgating, el atacante no te pide nada directamente: solo se pega a ti y deja que tu cortesía haga el trabajo.

Y funciona. Mucho. Los estudios de seguridad física muestran que una gran parte de las entradas no autorizadas a edificios se logran por tailgating, no por romper cerraduras. ¿Por qué? Porque va contra un instinto humano muy fuerte: el de ser amable.

## La batalla entre la cortesía y la seguridad

Aquí está el corazón del problema. Cuando alguien te pide sostener la puerta, tu cerebro recibe dos órdenes en conflicto:

- **La orden de la cortesía**: "Sé amable, ayuda al que lo necesita, no seas grosero." Es una orden social poderosa. Nadie quiere quedar como el técnico antipático que deja fuera a un compañero cargado.
- **La orden de la seguridad**: "Verifica quién entra, protege el área restringida, sigue el protocolo."

Y en la mayoría de las personas, gana la cortesía. No porque la gente sea irresponsable, sino porque el instinto social es más rápido que el pensamiento de seguridad. La puerta se abre, el tipo entra, y recién después — como le pasó a Jair — te das cuenta de que no sabías quién era.

Los atacantes lo saben. Por eso el tailgating es tan efectivo: **no ataca tu tecnología, ataca tu instinto de ser amable.** Y perder contra tu propio instinto no se siente como un error de seguridad; se siente como "haber sido buena persona". Eso es lo que lo hace tan peligroso: ni siquiera te das cuenta de que te engañaron.

### Las variantes del tailgating

El tailgating no es solo "sostener la puerta". Tiene varias caras:

**El que va "cargado".** El clásico: manos ocupadas, caja de herramientas, bolsas. La excusa perfecta para que le sostengas la puerta. Nadie quiere hacer cargar a otro con las manos llenas.

**El que "perdió la tarjeta".** "Se me quedó la tarjeta en el carro, ¿me abres?" Apela a tu empatía y a la idea de que "es mi compañero". Pero no lo has verificado.

**El que "va de prisa".** Corre, saluda rápido, pasa justo detrás de ti mientras la puerta se cierra. No te pide nada: solo se cuela en el momento exacto. Aprovecha el tiempo en que la puerta está abierta y tu atención está en otra cosa.

**El que "entra con el grupo".** En horas de cambio de turno, cuando salen y entran muchos técnicos a la vez, se mezcla con el grupo y nadie lo nota. La multitud es la mejor coartada.

**El que usa la puerta de carga o de servicio.** Las puertas de mercancía, las de mantenimiento, las de emergencia (mal usadas) son puntos donde el control es más laxo. El atacante busca el punto débil del perímetro.

## Por qué es peligroso en un datacenter

En el datacenter de hardware IA donde trabaja Mr. Jair, el tailgating no es una molestia menor: es una amenaza crítica. Y esto es por lo que hay adentro:

- **Hardware de altísimo valor**: aceleradores y servidores IA que valen fortunas. Un ladrón con acceso físico puede robar un módulo en segundos.
- **Datos sensibles**: equipos que procesan información de clientes y de la organización. Acceso físico a un rack puede significar acceso a datos.
- **Sabotaje**: un atacante no tiene que robar nada para hacer daño. Puede desconectar un cable, modificar una configuración, dejar un dispositivo de escucha. El daño físico es difícil de detectar y caro de reparar.
- **Ingeniería inversa**: en un entorno de hardware IA, alguien con acceso físico puede estudiar los equipos, tomar fotos, extraer información técnica valiosa.

Y aquí está la clave: **la seguridad perimetral del datacenter vale lo que vale su eslabón más débil.** Puedes tener las mejores puertas biométricas del mundo, pero si un técnico sostiene la puerta por cortesía a un desconocido, todo ese sistema se vuelve decoración.

## La regla de oro: la cortesía no entra al área restringida

Entonces, ¿qué se hace? ¿Hay que ser grosero con todo el mundo? No. La respuesta no es dejar de ser amable; es **ser amable dentro del protocolo**.

La regla de oro del control de acceso: **nunca, jamás, sostengas la puerta a alguien que no acaba de pasar su propia credencial.** No importa lo cargado que vaya, no importa lo amable que sea, no importa que "parezca" de mantenimiento. Si no pasó su tarjeta, no entra. Punto.

Y esto no es ser antipático: es ser profesional. De hecho, la persona correcta — la que de verdad tiene permiso — va a entender perfectamente. Un técnico real de mantenimiento tiene su propia tarjeta y su propio registro. El que no la tiene, es el que te va a presionar con la urgencia, el halago o la lástima para que le abras. Y esa presión es exactamente la señal de alerta.

La frase que debes tener lista: **"Con gusto le ayudo, pero aquí cada quien entra con su credencial. Puede pedir acceso en recepción."** Dicha con calma, con respeto, no es grosería: es seguridad. Y un atacante real se va a desinflar con esa respuesta, porque su plan dependía de que no la dijeras.

### Las tres preguntas que siempre debes hacerte

Cuando alguien entre contigo o te pida acceso, hazte estas tres preguntas, rápido como un reflejo:

1. **¿Lo conozco?** ¿Lo he visto antes en el turno, en el equipo, en el edificio? Si no lo ubico, no entra.
2. **¿Tiene credencial visible y válida?** No "creo que la tiene": la veo. Si no la veo, no entra.
3. **¿Está registrado para esta zona?** Aunque tenga credencial, ¿tiene permiso para esta área restringida? La credencial de una zona no abre todas.

Si alguna de las tres respuestas es "no", la respuesta es la misma: no entra, y se le orienta al protocolo oficial.

## Aplicarlo al turno 7x24 de Mr. Jair

En el ambiente 7x24, el tailgating tiene una ventaja extra para el atacante: **la noche y el cansancio.** A las 4 de la madrugada, después de horas de turno, la atención baja, los reflejos se aletargan, y la cortesía automática gana más fácil. El atacante elige la madrugada justamente por eso.

Por eso, para Jair y cualquier técnico de turno nocturno, la regla es doblemente importante:

- **De noche, el protocolo se vuelve ley.** No hay "relajos" de madrugada. El área restringida es restringida las 24 horas, y la 1 de la mañana no es más permisiva que las 3 de la tarde.
- **El cansancio no es excusa, es la razón para ser más estricto.** Cuando tu instinto está dormido, tienes que apoyarte en el protocolo escrito, porque el protocolo no se cansa.

Y hay algo más: el cambio de turno es un momento de alto riesgo. Todos entran y salen, hay movimiento, saludos, prisa. Es exactamente el momento en que el atacante se cuela en el grupo. Si Jair sabe esto, va a estar especialmente atento en esos cruces.

## Cinco ideas accionables

**1. Nunca sostengas la puerta a quien no pasó su credencial.**
Es la regla de oro, y no tiene excepciones. Ni cargado, ni apurado, ni "compañero". Si no pasó su tarjeta, no entra. Tenlo grabado como un reflejo.

**2. Ten lista tu frase de cortesía firme.**
"No hay problema, pero aquí cada quien entra con su credencial. Puede registrar su acceso en recepción." Dicha con calma y respeto. No es grosería: es profesionalismo. Practícala hasta que salga sola.

**3. Hazte las tres preguntas antes de que alguien entre contigo.**
¿Lo conozco? ¿Veo su credencial válida? ¿Está registrado para esta zona? Si alguna es "no", no entra. Rápido, como un reflejo.

**4. En el cambio de turno y de madrugada, duplica la atención.**
Son los momentos de mayor riesgo: la multitud y el cansancio son los mejores aliados del atacante. Cuando haya movimiento de grupo o cuando estés cansado, sé el doble de estricto, no el doble de flexible.

**5. Reporta cualquier intento de tailgating.**
Si alguien intenta colarse o te pide que le abras sin credencial, anótalo: hora, descripción, lo que pidió. Ese reporte protege a todo el equipo y puede impedir el siguiente intento. No es paranoia: es trabajo bien hecho.

## Un ejercicio para mañana

**El ensayo de la puerta.** Mañana, antes o durante tu turno, haz este ejercicio en tu cabeza (o con un compañero, si tienes chance):

1. Escribe las tres variantes de tailgating que te pueden tocar: el que va cargado, el que "perdió la tarjeta", el que se cuela con el grupo.
2. Para cada una, escribe tu respuesta exacta, con calma y firmeza, usando la frase de cortesía firme.
3. Ensáyala en voz alta una vez, para que no sea solo una idea sino una respuesta que ya sale.

Luego, en tu turno, presta atención a cómo entran y salen las personas por las puertas restringidas. Fíjate cuántos sostienen la puerta por cortesía. Ese solo acto de observar te va a volver más consciente, y la conciencia es la primera defensa contra el tailgating.

## Cierre contundente

La puerta que se abre por cortesía es la puerta más peligrosa del datacenter. No porque la cortesía sea mala, sino porque el atacante la usa como llave maestra.

Mr. Jair, usted sostuvo la puerta pensando que hacía un favor. Y en la vida diaria, sostener la puerta es un gesto noble. Pero en un área restringida, la cortesía tiene un límite: el límite de la credencial. La persona correcta tiene la suya. El que te presiona para que le abras sin ella, es el que no debería estar ahí.

Aprenda a ser amable sin abrir la puerta. Aprenda a decir "con gusto" y "no entra" en la misma frase. Porque la seguridad de todo el edificio — el hardware, los datos, el trabajo de todos sus compañeros — se decide en esos tres segundos de cortesía que nadie ve.

Y la próxima vez que un tipo con overol azul aparezca de la nada a las 4 de la madrugada, cargado y sonriente, usted ya va a saber: la puerta no se sostiene. Se verifica.

*— Fin de la Lectura 4 —*