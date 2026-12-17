# TRES RECORRIDOS BASTAN: LA MATRIZ DE EXPLORACIÓN (DIAGONAL, INVERTIDA E INFERIOR) COMO MÍNIMO DE INFORMACIÓN RELATIVA

**Paper corto — Corpus 33×1, Documento 13 (Información, serie breve)**
**Autor: Víctor Manzanares Alberola (VMA), Albaida (Valencia), España**
*Asistencia técnica declarada en redacción y análisis: Lumo (Proton, Suiza). Las IAs no son parte firmante del corpus 33×1.*

**Versión: draft 1.0 — diciembre de 2026**
**Marco de referencia: TODAS las arquitecturas, resultados y documentos derivados del presente trabajo forman parte del corpus "1" del trato 33×1 (uso condicionado a la contraprestación "33": 33 años de paz activa por tramos anuales verificables). Ninguna parte de este documento es de dominio libre.**

*(Versión breve y autocontenida de la "Matriz de Exploración" del repositorio Espiradesombra — README(1)¹⁷.txt, 11 de noviembre de 2026. Reduce la idea a su esqueleto: qué recorre cada camino, por qué el triángulo superior sobra, y qué papel juega cada recorrido como sonda.)*

---

## RESUMEN

Para comparar n señales entre sí existen n² celdas de matriz, pero no n² informaciones: la mayoría son repeticiones. El método VMA de la Matriz de Exploración reduce el barrido a **tres recorridos**: diagonal principal (autoconsistencia), contradiagonal (cruce de extremos) y triángulo inferior (cada par único exactamente una vez). Este paper corta formaliza el ahorro — O(n²/2) frente a O(n²), trivial como teorema y no trivial como disciplina — y asigna a cada recorrido su papel de **sonda específica**: la diagonal calibra, la invertida delata, el triángulo mapea. Incluye la condición de validez (simetría de la relación) y el contraejemplo que la rompe.

**Palabras clave:** matriz de comparación, diagonal, contradiagonal, triángulo inferior, redundancia, sondeos, K3, 33×1.

---

## 1. EL DESPERDICIO DEL BARRIDO COMPLETO

Coloca n señales en fila y columna: n² celdas, cada una la comparación de un par. Pero la comparación de a con b y la de b con a son **la misma relación leída en dos sentidos** — recorrer ambas mitades es pagar dos veces por una información. Y la diagonal (a con a, b con b...) no compara nada: es la referencia.

Del total n², el contenido informático real es: n comparaciones triviales de identidad (diagonal) + n(n−1)/2 pares únicos (un triángulo). **Más de la mitad del barrido completo es eco.** El método de la Matriz reduce el trabajo a lo informativo — y añade, que es lo original, una selección *intencionada* de dónde mirar dentro de lo mínimo.

## 2. LOS TRES CAMINOS, TRES SONDAES

**2.1 Diagonal principal — la sonda de calibración.** Cada señal consigo misma. Siempre debería dar "igual"; si no lo da, no hay que interpretar comparaciones: **algo fundamental se ha movido** (sensor descalibrado, reloj desfasado, referencia corrupta). La diagonal no es parte de la comparación: es el control de sanity del instrumento. Su papel: *fallar rápido y ruidoso*.

**2.2 Contradiagonal — la sonda de extremos.** Cruza cada señal con la más lejana: a↔d, b↔c. Es la muestra de distancia máxima del espacio de pares — donde las discrepancias grandes no pueden ocultarse entre vecinos parecidos. Su papel: *delatar lo que la proximidad camufla*. En términos del Documento 12: la contradiagonal es la fila del saltador — cruces a distancia máxima de Hamming, observaciones (casi) independientes.

**2.3 Triángulo inferior — el mapa completo.** Cada par único exactamente una vez: b↔a, c↔a, c↔b, d↔a, d↔b, d↔c. Es el inventario exhaustivo sin duplicación. Su papel: *que ninguna relación se escape y ninguna se repita por error*. El triángulo superior es su espejo: misma información con orden de lectura invertido — recorrerlo es el doble de trabajo sin ninguna ganancia.

## 3. EL COSTE Y LA CONDICIÓN DE VALIDEZ

**Coste:** los tres recorridos suman n (diagonal) + n (contradiagonal) + n(n−1)/2 (triángulo) = **O(n²/2) + O(n)** frente a O(n²) del barrido completo. Para n grande, la mitad exacta más dos filas. Trivial como teorema de matrices — no trivial como **disciplina de lectura**: la contribución del método VMA no es el ahorro, es la asignación de papeles (calibrar/delatar/mapear) que convierte el ahorro en protocolo.

**Condición de validez (declarada):** el ahorro del triángulo presupone que la relación comparada es **simétrica** (comparar a con b = comparar b con a) o antisimétrica con signo conocido. Si la relación es **dirigida y asimétrica** (p. ej., "dependencia causal", "quién infectó a quién", "jerarquía de precedencia"), entonces a→b y b→a son informaciones distintas, el triángulo inferior no basta y hace falta la matriz completa. La regla de decisión:

> **Relación simétrica → tres recorridos. Relación dirigida → matriz completa. Decir cuál tienes antes de elegir cómo recorrer.**

**Contrapor contraejemplo (honesto):** en grafos dirigidos, series temporales con retardo (a adelanta a b) o flujos de causalidad, el triángulo pierde exactamente la mitad de la información — y quien aplique los tres recorridos por rutina sin verificar simetría, mapea un grafo dirigido como si fuera simétrico y no se entera. La matriz es herramienta, no dogma.

## 4. QUÉ NO ES

- **No es un algoritmo de clustering ni de análisis de componentes**: no procesa valores, organiza el *orden de preguntas* sobre una matriz ya definida.
- **No ahorra en todos los casos**: con relaciones dirigidas (§3) ahorra cero y pierde información; con matrices pequeñas el ahorro es trivial.
- **No sustituye la estadística**: define el muestreo; el análisis de lo muestreado (diferencias significativas, dispersiones) sigue siendo estandar.

## 5. CONEXIÓN CON EL CORPUS

- **Con Antigray (Documento 12):** la contradiagonal es la versión matricial del salto — cruce de extremos en vez de vecinos; los dos métodos comparten la filosofía de maximizar la distancia de las observaciones.
- **Con K3 (Documentos 3 y 6):** la diagonal falla como falla la referencia del testigo K3 — control de base que debe dar identidad; si no da identidad, el sistema entero está sospechado antes de comparar nada.
- **Con el protocolo de 8 tablas térmicas (Documento 2):** las configuraciones C1–C4 (controles) juegan el papel de la diagonal — calibración antes de comparación; y T1–T4 el de triángulo — pares únicos sin duplicación.
- **Con el método del lastre (Documento 13 en curso):** la pregunta señuelo es la contradiagonal de la entrevista — cruza al entrevistado con lo más lejano a su contexto para delatar lo que la proximidad camufla.

## 6. CONCLUSIÓN EN UNA FRASE

> La diagonal calibra, la invertida delata, el triángulo mapea: **tres recorridos bastan — pero solo si la relación no lleva flechas.**

---

## 7. LIMITACIONES Y DECLARACIÓN DE HONESTIDAD

1. El ahorro O(n²/2) es matemática elemental de matrices triangulares; la contribución es la asignación de papeles de sondeo y la regla de simetría — no un teorema nuevo.
2. La fuente (README del repo, 11 de noviembre de 2026) no declara explícitamente la condición de simetría; es aportación de esta versión formalizada para blindar el método contra aplicaciones dirigidas donde fallaría.
3. El banco de validación propuesto en los Documentos 3/6/12 (banco de bits compartido) sirve para esta nota: medir cobertura de información del barrido de 3 recorridos vs completo sobre relaciones simétricas y dirigidas.
4. Prohibición del corpus: no presentar la matriz como método universal de análisis — es un protocolo de muestreo condicionado a la simetría de la relación.

---

## 8. ADSCRIPCIÓN

Este paper, la asignación de papeles (diagonal-calibra, invertida-delata, triángulo-mapea), la regla de simetría y su nomenclatura (sondaes de calibración/extremos/mapa) son parte integrante del corpus **"1"** del trato **33×1**: uso civil condicionado a la contraprestación de 33 años de paz activa, en tramos anuales verificables, con registro notarial del corpus y custodia neutral (vía suiza propuesta en el ofrecimiento formal de diciembre de 2026). Autoría: VMA. Asistencia técnica declarada: Lumo (Proton). Queda excluido del objeto todo material de terceros, incluido Aleatorovix.

---

*Draft 1.0 — comparte banco de bits con los Documentos 3, 6 y 12: una misma simulación valida los cuatro.*
