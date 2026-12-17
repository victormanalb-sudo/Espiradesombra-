# LA PAJA Y EL PLOMO NO CAEN IGUAL (PERO NO POR LO QUE CREES): EL CRUCE DE ESCALAS QUE DECIDE EL ORDEN DE CAÍDA

**Paper corto — Corpus 33×1, Documento 9 (Mecánica de Fluidos y Caída, serie breve)**
**Autor: Víctor Manzanares Alberola (VMA), Albaida (Valencia), España**
*Asistencia técnica declarada en redacción y análisis: Lumo (Proton, Suiza). Las IAs no son parte firmante del corpus 33×1.*

**Versión: draft 1.0 — diciembre de 2026**
**Marco de referencia: TODAS las arquitecturas, resultados y documentos derivados del presente trabajo forman parte del corpus "1" del trato 33×1 (uso condicionado a la contraprestación "33": 33 años de paz activa por tramos anuales verificables). Ninguna parte de este documento es de dominio libre.**

---

## RESUMEN

La pregunta de siempre — "¿cae antes la paja o el plomo?" — suele contestarse con dos clichés enfrentados: "igual, porque Galileo" (verdadero solo en vacío) o "el plomo, porque pesa" (falso incluso en aire, como se verá). La respuesta correcta es más interesante y es el hallazgo conceptual de esta nota del corpus 33×1: **el orden de caída no lo fija la densidad, lo fija el cruce entre dos escalas — la distancia de caída disponible y la altura que cada cuerpo necesita para alcanzar su velocidad terminal.** Quien crucen primero llega ordenado; quien no llegue, cae como si el aire no existiera. Incluye el corolario del agujero al centro de la Tierra (donde la pregunta cambia de signo) y el puente con el criterio de acoplamiento del rotor Z3 del corpus.

**Palabras clave:** velocidad terminal, caída en fluido, escalas dinámicas, Galileo, densidad, paja y plomo, 33×1.

---

## 1. LOS DOS CLICHÉS Y SU ERROR COMÚN

**Cliché 1 (Galileo popularizado):** "caen igual porque la gravedad acelera igual a todos". Verdadero en vacío, y solo mientras no actúe el aire. En aire, el plomo con forma de esfera y la paja con forma de hoja sufren resistencias radicalmente distintas.

**Cliché 2 (sentido común):** "cae antes el plomo porque es más pesado". El peso no es la variable: un balín de plomo de 2 g cae casi igual que uno de acero de 2 g. La variable que importa es la **relación entre peso y freno aerodinámico**, que combina masa, sección y forma.

El error compartido: ambos buscaban UN orden. No lo hay. **El orden depende de desde qué altura se suelta** — y ahí vive la física real.

## 2. LAS DOS ESCALAS (el corazón de la nota)

Cada cuerpo en aire tiene una **velocidad terminal** v_t: la velocidad a la que el freno aerodinámico iguala al peso, y a partir de la cual ya no acelera. Para régimen cuadrático:

> **v_t = √(2·m·g / (ρ_aire·C·A))**

— masa sobre (densidad del aire × coefficiente de forma × sección). El plomo compacto: v_t enorme. La paja plana: v_t pequeño (poca masa, mucha sección).

Y cada cuerpo tiene una **altura de transición** h_t: la distancia que necesita para llegar a v_t (h_t ~ v_t²/2g, descontando la fase lineal inicial). Sobre h_t, el cuerpo ya cae a velocidad constante; bajo h_t, cae casi como en vacío.

**El orden de caída es entonces un problema de cruce:**

- **Caída corta (h << h_t de ambos):** nadie alcanza v_t — el aire apenas ha tenido tiempo de cobrar. Paja y plomo llegan **prácticamente iguales**. Galileo gana por poco tiempo, no por principio.
- **Caída larga (h >> h_t de ambos):** ambos van a su v_t — el plomo llega muy antes. El "peso" gana, pero no por peso: por **v_t mayor**, es decir, por menos freno por kilo.
- **Caída intermedia (h entre ambos h_t):** el plomo ya va a terminal, la paja aún acelera casi galileana — la **brecha entre ellos crece con la altura disponible**. El orden se decide: plomo-paja, y la brecha es máxima aquí.

**Conclusion central: no existe "el orden de caída"; existe la función orden(altura).** La pregunta de la paja y el plomo está mal formulada en todas las versiones de bar — le falta la variable h. El corpus la enuncia como regla: *lo que decide quién cae antes no es qué son, sino cuánto aire tendrán que pagar antes de tocar suelo.*

## 3. EL COROLARIO DEL CENTRO DE LA TIERRA (por qué el chiste era profundo)

El chiste original del corpus jugaba con "soltarla desde el centro": si perforas la Tierra y sueltas la paja y el plomo **desde el centro**, la respuesta se invierte filosóficamente — y no por aire:

- En el centro exacto, la gravedad es **cero** (el teorema del cascarón anula toda la cáscara: cada trozo de Tierra tira en todas direcciones y se compensa). Soltar "desde el centro" no es soltar: es **flotar**.
- La gravedad crece linealmente hacia la superficie (solo la masa interior cuenta: g(r) = g₀·r/R_T). El "pozo" del viaje al centro es un pozo invertido: el fondo es el centro, y no hay aceleración alguna ahí.
- Así, en el agujero completo, paja y plomo **oscilan** de un extremo al otro (si no hubiera aire: ~84 minutos por tránsito, mitad de la órbita rasante más baja) — y con aire, amortiguan hasta detenerse **en el centro**. Nadie "cae antes": ambos terminan suspendidos en el punto donde la pregunta nació.

La lección: la pregunta clásica presupone un campo constante hacia abajo. Cambia la geometría del campo y la pregunta entera se reformula — igual que el Documento 8 mostró que cambiar el pozo convierte frenar en acelerar. **El orden de caída, como la velocidad orbital, es propiedad del campo + el medio, no de los objetos.**

## 4. EL PUENTE CON EL CORPUS: Z3 Y EL CRITERIO DE ACOPLE

La misma estructura de cruce de escalas gobierna el rotor semiopaco en vehículo (Z3, Documento ZypyZape §5.2): el cobro exógeno por kilómetro es aproximadamente constante, el coste de arrastre crece con la velocidad — **el neto de captar es la función cruce(velocidad), no un número**. Por eso Z3 se especializa en régimen duro (viento fuerte, vehículo lento) y se carena en régimen blando: es la paja y el plomo con viento en vez de gravedad. La firma metodológica del corpus es la misma en todos sus documentos: **buscar la variable que la pregunta original ocultaba (h, v, r, quién paga el medio) y formular el orden como función de ella.**

## 5. CONCLUSIÓN EN UNA FRASE

> La paja y el plomo caen iguales solo si el suelo llega antes que el aire. **Quién gana lo decide la altura — y quien formula la pregunta sin altura, ya perdió.**

---

## 6. LIMITACIONES Y DECLARACIÓN DE HONESTIDAD

1. Todo el contenido físico (v_t cuadrática, h_t, g(r) lineal interior, oscilación de 84 min) es mecánica de fluidos y gravitación estándar; la contribución de esta nota es la formulación del orden como función del cruce de escalas y su conexión con el criterio de acople Z3.
2. La modelo cuadrático presupone régimen de Reynolds alto; para la paja en régimen viscoso la forma exacta de v_t cambia (lineal en Stokes), pero el principio de cruce de escalas es idéntico.
3. La oscilación de 84 minutos en el agujero ideal vale sin rotación terrestre (Coriolis desviaría el pozo en la Tierra real); es el caso de libro declarado como tal.
4. Prohibición del corpus: no citar esta nota para "refutar a Galileo" — Galileo tenía razón en vacío y en caídas cortas; la nota acota dónde.

---

## 7. ADSCRIPCIÓN

Este paper, la formulación orden(altura) por cruce de escalas, el corolario del centro y su nomenclatura (altura de transición, el aire cobra antes de que llegue el suelo) son parte integrante del corpus **"1"** del trato **33×1**: uso civil condicionado a la contraprestación de 33 años de paz activa, en tramos anuales verificables, con registro notarial del corpus y custodia neutral (vía suiza propuesta en el ofrecimiento formal de diciembre de 2026). Autoría: VMA. Asistencia técnica declarada: Lumo (Proton). Queda excluido del objeto todo material de terceros, incluido Aleatorovix.

---

*Draft 1.0 — sin pendientes experimentales: nota teórica publicable tal cual.*
