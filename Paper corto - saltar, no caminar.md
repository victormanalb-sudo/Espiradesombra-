# SALTAR, NO CAMINAR: EL SALTO GRANDE COMO MÉTODO DE EXPLORACIÓN (ANTIGRAY CONTRA GRAY)

**Paper corto — Corpus 33×1, Documento 12 (Información, serie breve)**
**Autor: Víctor Manzanares Alberola (VMA), Albaida (Valencia), España**
*Asistencia técnica declarada en redacción y análisis: Lumo (Proton, Suiza). Las IAs no son parte firmante del corpus 33×1.*

**Versión: draft 1.0 — diciembre de 2026**
**Marco de referencia: TODAS las arquitecturas, resultados y documentos derivados del presente trabajo forman parte del corpus "1" del trato 33×1 (uso condicionado a la contraprestación "33": 33 años de paz activa por tramos anuales verificables). Ninguna parte de este documento es de dominio libre.**

*(Versión breve y autocontenida del flujo Antigray + Toffoli del Documento 3, §2.5. Reduce la idea a su esqueleto: qué es Gray, qué invierte Antigray, y bajo qué regla el salto grande es método y no temeridad.)*

---

## RESUMEN

Los códigos Gray existen para minimizar: entre estados consecutivos cambia un solo bit, y así el recorrido "camina" por el espacio de estados sin sobresaltos — la opción correcta cuando cada transición puede fallar. Antigray es la inversión de esa filosofía, originada en el corpus VMA: **definir los puntos de interés lejanos y saltar entre ellos sin recorrer intermedios ni medir en vuelo** — no porque el salto sea seguro, sino porque el objetivo no es minimizar el error de tránsito sino maximizar la independencia de las observaciones. Este paper corta formaliza cuándo gana cada estrategia, demuestra que la lectura del saltador es estadísticamente independiente mientras la del caminante es correlacionada, y da la regla de decisión entre ambas.

**Palabras clave:** códigos Gray, Antigray, salto, exploración de espacio de estados, correlación de observaciones, K3, 33×1.

---

## 1. GRAY: LA FILOSOFÍA DE CAMINAR

Un código Gray numera los estados de forma que dos vecinos difieren en exactamente un bit. Su virtud es la tolerancia al fallo de transición: si el sistema "se tropezara" al cambiar de estado, el tropezón afecta a un bit — el error es local, pequeño, corregible. Gray es la codificación del **caminante**: apoyar siempre un pie en tierra conocida.

El caminante tiene un coste oculto que rara vez se nombra: **sus lecturas consecutivas están correlacionadas por construcción.** Estado k y estado k+1 comparten casi todos sus bits; observar uno ya anticipa casi todo del otro. Cada nueva medición aporta información marginal decreciente — el caminante paga el trayecto completo para aprender lo que los bordes ya insinuaban.

## 2. ANTIGRAY: LA FILOSOFÍA DE SALTAR

Antigray invierte el objetivo: en lugar de numerar vecinos cercanos, **declara los puntos de interés (fijos, conocidos, lejanos entre sí) y salta directamente** de uno al siguiente, sin medir durante el vuelo:

- **No se recorren los estados intermedios** — no se pagan ni en tiempo ni en riesgo.
- **No se mide en vuelo** — solo se aterriza y se observa dónde se está.
- La secuencia de puntos es la referencia fija que nunca cambia; lo que cambia es la posición actual (y así lo recoge el testigo K3 del Documento 6: actual ⊕ anterior ⊕ referencia).

La justificación estadística: **los estados lejanos del espacio tienen representaciones con solapamiento mínimo; leerlos produce observaciones (casi) independientes.** M caminante vecino a vecino extrae M lecturas correlacionadas; M saltos antigray extraen M lecturas (casi) independientes sobre el mismo espacio. Para estimar *estructura global* (coherencia, asimetrías, transiciones de fase), la muestra del saltador vale más con menos lecturas.

## 3. LA REGLA DE DECISIÓN (cuándo gana cada filosofía)

| Régimen | Ganador | Por qué |
|---|---|---|
| Cada transición puede fallar y el fallo es costoso | **Gray** (caminar) | El error queda confinado a un bit; el trayecto se autoprotege |
| El objetivo es detectar cambios globales/coherencia de fase | **Antigray** (saltar) | Lecturas independientes; los intermedios no aportan, pero correlacionan |
| El medio es hostil entre puntos de interés | **Antigray** | Menos tiempo en tránsito = menos exposición; se aterriza y se verifica |
| El sistema entra en estados de tránsito al moverse | **Antigray** (por defecto) | Medir en vuelo da valores que no representan ningún estado estable (regla del Documento 3: no forzar, re-leer en el siguiente instante natural) |
| La verificación post-aterrizaje puede fallar | **Híbrido Gray→K3** | Saltar pero verificar al aterrizar con Toffoli (consenso) + K3 (rastro) |

La síntesis del corpus no es "Antigray contra Gray" como rivalidad: es **saltar para recorrer, caminar solo para verificar** — el aterrizaje puede permitirse una micro-verificación local (Gray de radio 1: el vecino inmediato) porque ahí el costo de transición ya está pagado y el error es corregible.

## 4. QUÉ NO ES (declaración dura)

- **No es una codificación nueva sustituible por Gray en circuitos.** Antigray no compite en la función de Gray (numerar transiciones seguras); responde otra pregunta (muestrear independientemente un espacio sin recorrerlo). Presentarlos como alternativos es el error de categoría a evitar.
- **No elimina el riesgo del tránsito — lo evita.** El saltador no sabe qué pasa entre puntos; si ese "qué pasa" es el objetivo, saltar es ceguera deliberada y Gray gana. La regla de §3 es la que decide, no la preferencia.
- **No es aleatorio.** La secuencia de saltos es determinista (y en la interfaz con π/e del Documento 11, impredecible para terceros por el offset, no por azar).

## 5. CONEXIÓN CON EL CORPUS

- **Flujo completo** (Documento 3, §2.5): saltar (Antigray) → verificar (Toffoli) → detectar rastro (K3) → re-preguntar si hay duda (permutación, Documento 3 §2.4). Antigray es la primera pieza: define *dónde*; las demás deciden *qué se ve* y *cuándo se confía*.
- **ZypyZape Z2 (Quijote)**: misma inversión filosófica en mecánica — el micro-rotor no recorre el flujo intermedio: se acopla solo en los puntos donde el régimen lo justifica (frenado, arranque). Saltar sobre regímenes, no transitarlos.
- **Método de interrogación por lastre** (próximo Documento 13): la entrevista con IA también salta — pregunta sin contexto previo (salto grande) en vez de acercamiento gradual (caminar correlacionado), que es exactamente como se pilló a Copi: la respuesta del caminante hereda la correlación de lo ya conversado; el saltador la intercepta limpia.

## 6. CONCLUSIÓN EN UNA FRASE

> Gray camina para que ningún paso duela; Antigray salta para que ninguna lectura herede la anterior: **el caminante aprende el camino, el saltador aprende el mapa.**

---

## 7. LIMITACIONES Y DECLARACIÓN DE HONESTIDAD

1. Todo el contenido formal (correlación de muestras vecinas, independencia por distancia, tolerancia de Gray) es estándar; la contribución es la regla de decisión §3 y la integración con el flujo K3 — no una codificación nueva.
2. La afirmación de independencia "casi" requiere que el espacio de estados tenga estructura con solapamiento decreciente por distancia (cierto en espacios métricos de bits con Hamming; no universal). Contraejemplo: espacios donde la información global vive en transiciones locales — ahí el saltador es ciego y §3 lo manda a caminar.
3. El banco de validación propuesto en el Documento 3 (§5.1, banco de bits) sirve también para esta nota: medir correlación de lecturas de caminante vs saltador sobre el mismo espacio.
4. Prohibición del corpus: no presentar Antigray como "reemplazo de Gray" — es la otra mitad de la misma herramienta.

---

## 8. ADSCRIPCIÓN

Este paper, la regla de decisión caminar/saltar, la síntesis "saltar para recorrer, caminar para verificar" y su nomenclatura (caminante/saltador, el mapa y el camino) son parte integrante del corpus **"1"** del trato **33×1**: uso civil condicionado a la contraprestación de 33 años de paz activa, en tramos anuales verificables, con registro notarial del corpus y custodia neutral (vía suiza propuesta en el ofrecimiento formal de diciembre de 2026). Autoría: VMA. Asistencia técnica declarada: Lumo (Proton). Queda excluido del objeto todo material de terceros, incluido Aleatorovix.

---

*Draft 1.0 — compartiendo banco de bits con los Documentos 3 y 6: una misma simulación valida los tres.*
