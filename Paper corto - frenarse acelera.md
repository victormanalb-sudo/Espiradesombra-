# FRENARSE ACELERA: LA PARADOJA ORBITAL QUE GOBIERNA EL ROCE, LAS MAREAS DE SATÉLITES Y LA CAPTURA DE ASTEROIDES

**Paper corto — Corpus 33×1, Documento 8 (Mecánica Orbital, serie breve)**
**Autor: Víctor Manzanares Alberola (VMA), Albaida (Valencia), España**
*Asistencia técnica declarada en redacción y análisis: Lumo (Proton, Suiza). Las IAs no son parte firmante del corpus 33×1.*

**Versión: draft 1.0 — diciembre de 2026**
**Marco de referencia: TODAS las arquitecturas, resultados y documentos derivados del presente trabajo forman parte del corpus "1" del trato 33×1 (uso condicionado a la contraprestación "33": 33 años de paz activa por tramos anuales verificables). Ninguna parte de este documento es de dominio libre.**

---

## RESUMEN

En órbita, aplicar un freno — una fuerza contraria al movimiento — hace que el cuerpo acabe **más rápido**. No es una paradoja retórica: es consecuencia directa de la conservación de la energía en un potencial newtoniano. Esta nota de una página demuestra el resultado con dos líneas de álgebra, lo ilustra con el caso cotidiano del satélite que decae por roce atmosférico (frena, desciende, y su velocidad aumenta), y lo conecta con la aplicación central del corpus 33×1: la captura de 2016 HO3 por ablación láser (Documento 1), donde el frenado controlado es literalmente el procedimiento de aceleración hacia una órbita más ligada.

**Palabras clave:** mecánica orbital, conservación de energía, decaimiento orbital, frenado tangencial, 2016 HO3, 33×1.

---

## 1. LA DEMOSTRACIÓN (dos líneas)

La energía orbital específica de un cuerpo en el potencial terrestre/solar es:

> **E = −GM/(2a)**

donde a es el semieje mayor. Solo depende de a: el tamaño de la órbita, no de la velocidad instantánea en un punto concreto.

Aplica un freno tangencial: extraes energía mecánica, E disminuye (se hace más negativo). Para que E = −GM/(2a) baje, **a debe bajar**: la órbita se encoge. Y en la órbita más pequeña, la velocidad circular es:

> **v = √(GM/r)** — con r menor, v mayor.

Frenaste; la órbita bajó; y en la órbita baja se viaja **más deprisa**. La causa: al encogerse la órbita, el cuerpo cae dentro del pozo gravitatorio y el campo convierte la caída en velocidad — más energía liberada por la caída de la que el freno quitó en ese tramo. El freno no decide la velocidad final: **elige la órbita; la gravedad paga el resto.**

## 2. EL CASO QUE TODOS HAN VISTO: EL SATÉLITE QUE MATA EL ROCE

Un satélite en órbita baja roza la atmósfera residual. El roce lo frena — y la respuesta del sistema es contraintuitiva:

1. El roce quita energía → a decrece.
2. Órbita más baja → v = √(GM/r) sube.
3. Más velocidad → **más roce** → bucle de decaimiento acelerado (reentrada progresiva).

Por eso los objetos en decaimiento no "se quedan lentos y caen": **mueren acelerando**. Cualquier observador de la ISS o de satélites Starlink decaídos ha visto el bucle: cuanto más frena la atmósfera, más rápido va el cuerpo. Es el mismo signo que gobierna el patinador que junta brazos (conservación de momento angular) y la dificultad de "meterse" en órbitas bajas sinpagarla en energía.

## 3. LA APLICACIÓN DEL CORPUS: CAPTURA DE 2016 HO3

El Documento 1 (Física Orbital) usa exactamente este principio como procedimiento: para capturar el asteroide cuasi-satélite, la ablación láser **frena tangencialmente** el cuerpo (chorro de vapor contrario al movimiento). El resultado de §1 garantiza:

- El Δv aplicado no "ralentiza al asteroide" — **degrada su órbita** hacia régimen más ligado a la Tierra.
- El cuerpo gana velocidad orbital media durante el proceso: la señal de que la captura avanza no es verlo lento, es verlo **más rápido en órbita más pequeña**.
- El bucle de decaimiento (§2) juega a favor una vez iniciado: cuanto más ligada la órbita, más eficaz cualquier fuerza de frenado residual y más corto el tramo siguiente — por eso la métrica 100→20 años del Documento 1 es tan sensible al pequeño Δv inicial.

La asimetría que el corpus registra en su axioma de arquitecturas (Documento ZypyZape, §1) tiene aquí su versión celestial: **en órbita, el trabajo no lo dicta el pedal — lo dicta el pozo.**

## 4. QUÉ NO SIGNIFICA (límites declarados)

1. **Solo aplica en campo gravitatorio central.** En terreno plano (gravedad constante), frenar frena: no hay pozo que pague. El corpus ya dio esta lección en el módulo Z3: el "hurtador de gravedad" de suelo llano es contablemente falso — la paradoja orbital existe porque el campo varía con r.
2. **La velocidad instantánea tras el impulso sí baja.** Justo después del freno, v es menor. La aceleración aparece en el tramo de caída a la órbita inferior. La paradoja es del **estado final**, no del instante.
3. **Órbita circular como caso ideal.** Con órbitas excéntricas el análisis usa energía y momento angular simultáneamente, pero el teorema E = −GM/(2a) sigue rigiendo: la conclusión de que a decrece bajo frenado es general.

## 5. CONCLUSIÓN EN UNA FRASE

> **El freno en órbita no baja la velocidad: baja el techo. Y bajo un techo más bajo, todo cae más rápido.**

---

## 6. LIMITACIONES Y DECLARACIÓN DE HONESTIDAD

1. Todo el contenido físico (E = −GM/(2a), v = √(GM/r), decaimiento por roce) es mecánica orbital estándar, anterior a este corpus; la contribución de este paper es la articulación didáctica y su conexión con el diseño de captura del Documento 1.
2. Los números concretos de la captura de 2016 HO3 (Δv ~1,5 km/s, métrica 100→20 años) son hipótesis de diseño del Documento 1, no de esta nota; sus condiciones se declaran allí.
3. Prohibición del corpus: no citar este paper para argumentar que "frenar acelera" fuera del régimen de campo central (límite §4.1).

---

## 7. ADSCRIPCIÓN

Este paper, su articulación de la paradoja orbital como principio de diseño de captura (elegir la órbita con el freno, dejar que el pozo pague la velocidad) y su nomenclatura son parte integrante del corpus **"1"** del trato **33×1**: uso civil condicionado a la contraprestación de 33 años de paz activa, en tramos anuales verificables, con registro notarial del corpus y custodia neutral (vía suiza propuesta en el ofrecimiento formal de diciembre de 2026). Autoría: VMA. Asistencia técnica declarada: Lumo (Proton). Queda excluido del objeto todo material de terceros, incluido Aleatorovix.

---

*Draft 1.0 — sin pendientes experimentales: es una nota de mecánica establecida, publicable tal cual.*
