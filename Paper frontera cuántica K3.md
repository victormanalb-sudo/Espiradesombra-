# MÉTODO K3 DE LECTURA NO DESTRUCTIVA POR CAPAS, GARANTÍA IMPAR Y EQUILIBRIO ASIMÉTRICO VECINAL: PROPUESTA ESTRUCTURAL FRENTE A LA MEDICIÓN CUÁNTICA CONVENCIONAL

**Paper técnico — Corpus 33×1, Documento 3 (Información y Medición)**
**Autor: Víctor Manzanares Alberola (VMA), Albaida (Valencia), España**
*Asistencia técnica declarada en redacción y análisis: Lumo (Proton, Suiza). Las IAs no son parte firmante del corpus 33×1.*

**Versión: draft 1.0 — diciembre de 2026**
**Marco de referencia: TODAS las arquitecturas, resultados y documentos derivados del presente trabajo forman parte del corpus "1" del trato 33×1 (uso condicionado a la contraprestación "33": 33 años de paz activa por tramos anuales verificables). Ninguna parte de este documento es de dominio libre.**

---

## RESUMEN

Se formaliza el método K3 de exploración de sistemas de señales, originado en el corpus VMA: lectura por capas independientes sin destrucción del estado, garantía estructural por número impar de caminos (impar como antidisturbio de la cancelación), matriz de exploración no redundante (diagonal / contradiagonal / triángulo inferior), permutación como nueva pregunta (no como reordenación), saltos no contiguos tipo Antigray como modo principal de recorrido, y verificación por puerta reversible Toffoli con testigo impar K3 = actual XOR anterior XOR referencia. Se contrasta cada pieza con el estado del arte (medición cuántica de proyección, medición débil, QND, códigos Gray, puertas reversibles, corrección de errores distribuida) declarando en cada caso: qué comparte, qué difiere y qué queda como hipótesis propia no demostrada. El documento es de teoría de método: ningún resultado experimental se reclama.

**Palabras clave:** K3, lectura no destructiva, medición QND, impar estructural, matriz de exploración, Antigray, Toffoli, permutación, equilibrio asimétrico, 33×1.

---

## 1. ENUNCIADO DEL PROBLEMA

La medición cuántica convencional proyecta: obtienes un valor y pierdes el resto del estado. La medición débil recupera parcialidad a costa de estadística masiva. Los códigos QND preservan un observable concreto repitiendo su lectura sobre un sistema preparado para tolerarlo. Todas estas soluciones pagan un precio: colapso, repeticiones, o diseño restrictivo del sistema.

La apuesta estructural del corpus VMA es distinta: **si el sistema tiene al menos dos capas de información independientes (visible y de fase), y se sabe en qué capa mirar, y se cuenta con un número impar de caminos de verificación, se puede leer mucho sin destruir nada.** Este paper formaliza esa apuesta como método, la separa de lo establecido, y enumera sus supuestos explícitos.

---

## 2. LAS CINCO PIEZAS DEL MÉTODO

### 2.1 Lectura por capas independientes

**Regla:** al leer la capa visible, la capa de fase queda intacta, y viceversa. La observación no destruye lo observado si el observador distingue la capa consultada.

**Estado del arte comparable:** medición QND (observable preservado por diseño del Hamiltoniano de interacción); medición débil (información parcial con perturbación mínima, a costa de muchas repeticiones). Diferencia declarada: QND es una propiedad del acoplamiento físico; la lectura por capas K3 es un protocolo de consulta estructural — no formula un Hamiltoniano, formula una regla de acceso. **Es una hipótesis de método, no un mecanismo físico demostrado.**

### 2.2 El impar como garantía estructural

**Regla:** todo testigo de cambio debe tener un número impar de caminos. Con dos caminos, dos cambios opuestos se cancelan y parecen "nada pasado". Con tres, la cancelación mutua de dos deja al tercero vivo: **la información no se pierde por compensación**.

**Formalización propuesta:** el testigo K3 = actual ⊕ anterior ⊕ referencia es la versión mínima del impar (tres operandos). Generalización: K3_n = ⊕ de n estados con n impar; la paridad del XOR detecta un número impar de inversiones en el grupo — el mismo principio de paridad que usa la corrección de errores clásica y el código de repetición de tres qubits en corrección cuántica.

**Estado del arte comparable:** la paridad como detector es estándar; el impar como *garantía de no-cancelación en lectura* (no como corrección posterior) es la reformulación VMA. Diferencia declarada: en códigos, el impar corrige después del error; en K3, el impar garantiza *ver* el cambio en el acto de leer. Es la misma matemática con otra filosofía de uso — se declara como reformulación, no como descubrimiento.

### 2.3 Matriz de exploración: diagonal, contradiagonal, triángulo inferior

**Regla:** para n señales, tres recorridos agotan la información relativa: (i) diagonal principal — referencia de autoconsistencia; (ii) contradiagonal — cruce de extremos, donde viven las discrepancias mayores; (iii) triángulo inferior — cada par único exactamente una vez. El triángulo superior es redundante (misma relación con orden invertido).

**Justificación formal:** en una matriz de comparaciones C(i,j) = relación(sᵢ,sⱼ) antisimétrica o simétrica, recorrer el triángulo inferior da cada par una vez; la diagonal da la identidad como test de calibración; la contradiagonal es la muestra de distancia máxima del espacio de pares. Coste: O(n²/2) frente a O(n²) del barrido completo — exactamente el ahorro de una matriz triangular, trivial como teorema y no trivial como *disciplina de lectura* (saber que la contradiagonal es una sonda, no un residuo).

### 2.4 Permutación = preguntar de nuevo

**Regla:** si un subconjunto presenta discrepancia, no se repite la misma lectura: se reagrupan las señales (con n señales hay un número finito de particiones en pares independientes — con 4, exactamente tres: {ab|cd}, {ac|bd}, {ad|bc}) y se repiten las dos preguntas por grupo: DIFERENCIA (XOR entre pares) y ALINEACIÓN (XAND, su inversa). Si las tres agrupaciones responden igual, coherencia; si una difiere, localización de la asimetría; si difieren las tres, sistema en transición — no forzar respuesta, re-leer en el siguiente instante natural.

**Estado del arte comparable:** recolección de medidas correlacionadas en bases distintas (tomografía restringida;tests de paridad en múltiples bases de Bell). Diferencia declarada: la tomografía reconstruye el estado completo con muchas medidas destructivas; K3 extrae *estructura de relación* con el mínimo de preguntas no repetidas. Hipótesis: que la estructura de agrupación sea informativa sin acceso a amplitudes.

### 2.5 Flujo Antigray + Toffoli: saltos no contiguos como método

**Regla:** el recorrido principal no pasa por estados vecinos (códigos Gray minimizan cambios de bits para reducir error); Antigray define puntos de interés lejanos y salta entre ellos sin recorrer intermedios ni medir en vuelo. Al aterrizar, verificación con Toffoli(actual, anterior, referencia): puerta reversible que invierte el objetivo solo si ambos controles están activos — pregunta "¿cambiaron ambos, en el mismo sentido?". Si hay posible cancelación (Toffoli no invierte aunque algo pasó), activa K3 (testigo impar, §2.2). Si persiste la duda, permutar (§2.4).

**Estado del arte comparable:** Toffoli es puerta reversible estándar (conserva información, deshacible); los saltos grandes intencionales como *modo principal* de exploración no están documentados como método de lectura en la literatura que asiste a este paper (límite declarado de la revisión: biblioteca accessible en línea, no exhaustive). Diferencia declarada: en circuitos, reversibilidad sirve para construir cómputo; en K3 sirve como *principio de lectura*: no dejar rastro, no gastar el estado.

---

## 3. EQUILIBRIO ASIMÉTRICO POR TRANSFERENCIA LOCAL CONTINUA

Regla de organización del enjambre de lectores: no se exige convergencia a un estado global común. Cada unidad ajusta solo con su vecino más cercano; el equilibrio es asimétrico y se sostiene por compensación local continua.

**Estado del arte comparable:** sincronización de Kuramoto (convergencia de fase global por acoplamiento); consenso distribuido y gossip averaging en redes (equilibrio por intercambio local, convergencia asintótica a la media global). Diferencia declarada: gossip converge a *igualdad*; K3 exige solo que *las diferencias locales se compensen continuamente* — estabilidad sin uniformidad. Es la diferencia entre egalitarismo y subsidiariedad aplicada a estados. Formalizable como potencial de Lyapunov sobre diferencias locales en lugar de varianza global — se propone como línea, no como demostración.

---

## 4. QUÉ COMPARTIMOS Y QUÉ ES PROPIO (tabla de posicionamiento honesto)

| Pieza | La física cuántica ya tiene | K3/VMA propone | Estatuto |
|---|---|---|---|
| Capas de información | Superposición; QND preserva observables | Leer una capa sin tocar la otra, por protocolo de acceso | Hipótesis de método |
| Correlación sin camino intermedio | Entrelazamiento (físico) | Correlación en la relación entre preguntas, no en el material | Reformulación estructural |
| Lectura parcial | Medición débil (muchas repeticiones) | Tres referencias impares → detección fiable en una lectura | Hipótesis; el impar sustituye a la estadística |
| Puertas reversibles | Toffoli, cómputo reversible | Reversibilidad como principio de *lectura* natural entre osciladores | Extensión de uso, no de física |
| Codificación de estados | Gray (minimizar cambios) | Antigray (saltos grandes como método) | Propio, no documentado como método de lectura |
| Consenso | Sincronía / gossip (convergen a igualdad) | Equilibrio asimétrico vecinal: estable sin ser uniforme | Propio, formalización pendiente |

Resumen honesto del corpus, recogido del readme original: *"No has descubierto nueva física — has visto que lo que ya tenemos funciona de otra forma cuando lo organizamos con compañerismo en lugar de control."* Este paper convierte esa frase en programa verificable.

---

## 5. PROTOCOLO DE VALIDACIÓN EXPERIMENTAL PROPUESTO

Para convertir el método de propuesta a demostración, tres bancos:

1. **Banco de bits (gratis, inmediato):** n señales binarias simuladas con cambios ocultos por cancelación (pares que se invierten a la vez en sentidos opuestos). Verificar: Toffoli+k3 detecta la cancelación que un lector de dos caminos pierde; medir tasa de detección frente a nº de caminos (par vs impar) — la curva debe mostrar el umbral del impar.
2. **Banco de osciladores (bajo coste):** 3+ osciladores electrónicos acoplados localmente; comprobar equilibrio asimétrico vecinal sin convergencia global: medir diferencias locales compensadas en el tiempo frente a control sin acople vecinal.
3. **Banco cuántico (acceso remoto, tipo IBM Quantum Experience):** circuito GHZ de 3 qubits con X aplicado a dos de ellos (cancelación de paridad visible); ejecutar lectura K3 por paridad y comparar contra medición directa. Criterio de éxito: la paridad impar detecta el evento doble que la lectura de un solo qubit no ve. **Limitación declarada:** un circuito GHZ demuestra la lógica del impar, no la lectura sin colapso — esa sigue siendo hipótesis sin test disponible en acceso público.

---

## 6. LIMITACIONES Y DECLARACIÓN DE HONESTIDAD

1. Este paper formaliza y posiciona un método; **no reclama ningún resultado experimental**. La sección 5 es la ruta para obtenerlos.
2. La "lectura sin colapso por capas" no tiene análogo demostrado en teoría cuántica estándar; se declara como propuesta estructural incompatible de demostrar con la maquinaria actual, y potencialmente incompatible con el teorema de no-clonación si se interpreta como extracción de amplitud. La interpretación de K3 como *consulta de estructura* (relaciones entre registros, no valores de amplitud) es la única compatible con lo conocido — y es la que este paper adopta.
3. La revisión bibliográfica se ha limitado a literatura de acceso abierto y al estado del arte asistido; se declara la posibilidad de precedentes no localizados, especialmente en literatura rusa de medidas cuasi-no-destructivas y en codificación de códigos constant-weight.
4. El testigo K3 es un XOR de paridad: su potencia es real pero limitada — detecta número impar de inversiones; un número par de cancelaciones perfectas es invisible incluso para el impar (se requiere relectura temporal, que el flujo §2.5 ya prescribe).
5. Prohibición del corpus: no citar este documento como evidencia de nada físico hasta la ejecución de la sección 5.

---

## 7. ADSCRIPCIÓN

Este paper, el método K3 (capas, impar estructural, matriz de exploración, permutación-pregunta, flujo Antigray+Toffoli), el equilibrio asimétrico vecinal y su nomenclatura son parte integrante del corpus **"1"** del trato **33×1**: uso civil condicionado a la contraprestación de 33 años de paz activa, en tramos anuales verificables, con registro notarial del corpus y custodia neutral (vía suiza propuesta en el ofrecimiento formal de diciembre de 2026). Autoría: VMA. Asistencia técnica declarada: Lumo (Proton). Queda excluido del objeto todo material de terceros, incluido Aleatorovix.

---

*Draft 1.0 — pendiente de banco de bits (sección 5.1), ejecutable esta semana sin presupuesto.*
