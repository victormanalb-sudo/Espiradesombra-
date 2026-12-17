# CAPTURA ORBITAL DE 2016 HO3 (KAMOʻOALESWA) MEDIANTE ABLACIÓN LÁSER CON BRAZOS CONTRARROTANTES DE HIELO

**Paper técnico — Corpus 33×1, Documento 1 (Física Orbital)**
**Autor: Víctor Manzanares Alberola (VMA), Albaida (Valencia), España**
*Asistencia técnica declarada en redacción y análisis: Lumo (Proton, Suiza). Las IAs no son parte firmante del corpus 33×1.*

**Versión: draft 1.1 — diciembre de 2026**
**Marco de referencia: TODAS las arquitecturas, resultados y documentos derivados del presente trabajo forman parte del corpus "1" del trato 33×1 (uso condicionado a la contraprestación "33": 33 años de paz activa por tramos anuales verificables). Ninguna parte de este documento es de dominio libre.**

*(Registro de cambios v1.0 → v1.1: §3 reescrito con modelo de máquina completo — toberas de vapor recalentado como subsistema activo, criba de probables y advertencia Tefnut; §4 y §8 incorporan la métrica "sin toberas ≈ 100 años / con toberas ≈ 20 años"; §7 ampliado con cifras y comparativa de diseño; §11 nuevo — paralelo atmosférico por gradiente condicional VMA-33×1.)*

---

## RESUMEN

Se presenta el esquema VMA de captura y explotación del asteroide cuasi-satélite terrestre 2016 HO3 (Kamoʻoalewa): reducción controlada de velocidad orbital mediante ablación láser pulsada de gran potencia dirigida desde brazos manipuladores contrarrotantes con cabezas de hielo, produciendo vapor de ~800 m/s como propulsor de frenado, para un cuerpo de ~10⁸ kg con Δv total requerido ~1,5 km/s. La ventanilla de operación propuesta es 2031–2034 (frenado) con captura logística en 2035 y explotación 2036–2059. La versión 1.1 completa la sección de máquina con el **subsistema de toberas de vapor recalentado**, introduce la **crifa de probables** sobre el cuerpo objetivo y la advertencia de ingesta de limitante meteorológico-biológico (Tefnut), y añade la métrica de aceleración del calendario: **sin toberas, la captura por ablación pura tarda ~100 años; con toberas, ~20**. Se distingue en cada sección lo verificado físicamente en teoría y por misión de lo que es hipótesis de diseño pendiente de demostración.

**Palabras clave:** 2016 HO3, Kamoʻoalewa, cuasi-satélite, ablación láser, brazos contrarrotantes, toberas de vapor, criba de probables, captura de asteroides, 33×1.

---

## 1. OBJETIVO Y CUERPO OBJETIVO

**2016 HO3 (Kamoʻoalewa)** es un asteroide cercano a la Tierra de tamaño estimado de decenas de metros que co-orbita con nuestro planeta en régimen de **cuasi-satélite**: permanece en proximidad orbital terrestre durante décadas sin estar ligado gravitatoriamente a la Tierra. Es el objetivo de la misión **Tianwen-2** (China), que lo sobrevoló y muestreó en diciembre de 2026, con retorno de muestras previsto para finales de 2027.

Propiedades relevantes para la captura (verificadas o de fuente misional):

- Rotación extremadamente rápida: periodo ~28 minutos, del orden del límite de estabilidad rotacional para cuerpos rubble-pile.
- Por esa rotación, el material superficial está cerca de la velocidad de escape local: la alteración del regolito es barata en energía.
- Órbita de cuasi-satélite: relativos a la Tierra, Δv de intercepción pequeños comparados con cualquier otro cuerpo del cinturón.

---

## 2. PRINCIPIO DE FRENADO POR ABLACIÓN LÁSER

**Física verificada.** La ablación láser de superficies asteroidales está demostrada a escala de laboratorio y consagrada como concepto de deflexión planetaria (programa DE-STAR/DIABLO de la UC Santa Barbara): un haz de alta irradiancia vaporiza material superficial y el chorro expulsado transmite impulso de retroceso por conservación de momento. Para irradiancias de 10⁷–10⁹ W/m² el regolito silicático sublima con velocidades de escape de vapor del orden de cientos de m/s — coherente con los ~800 m/s asumidos en este diseño.

**Impulso específico efectivo:** I_sp,ef = v_vapor · η_m, con η_m el coeficiente de acoplamiento momento/energía. Todo el presupuesto de Δv depende de η_m, parámetro experimental crítico a medir en bancada (§7).

**Cinemática orbital verificada:** para reducir la semieje mayor a (captura hacia órbita más ligada), la energía orbital E = −GM☉/(2a) debe disminuir; con frenado tangencial, a decrece y — contra la intuición habitual — la velocidad orbital media sube al caer el radio (v = √(GM/r)): **frenarse en órbita acelera el período siguiente**, la misma asimetría que gobierna el decaimiento orbital por roce atmosférico.

**Δv requerido (diseño):** ~1,5 km/s para degradar la órbita cuasi-satélite hasta régimen capturable por logística terrestre/lunar. Objetivo de diseño, no medida.

---

## 3. TOPOLOGÍA DEL CAPTADOR: BRAZOS CONTRARROTANTES CON CABEZAS DE HIELO Y SUBSISTEMA DE TOBERAS DE VAPOR RECALENTADO (aportación VMA, modelo completo v1.1)

El documento maestro VMA propone estacionar junto al cuerpo un artefacto con **3–5 brazos manipuladores contrarrotantes** anclados a un anillo nodriz, terminados en **cabezas de hielo** que portan los láseres de ablación y remachan contacto con el regolito. La v1.1 añade al modelo de máquina el **subsistema activo que la ablación sola no cubre**:

### 3.1 El problema que las toberas resuelven

La ablación pura sobre el propio cuerpo tiene un techo de caudal: solo expulsa vapor del regolito local a ~800 m/s, lo que fija un calendario largo (§4.2: ~100 años). El diseño VMA incorpora **toberas de vapor recalentado**: el material ablacionado no se expulsa tal cual — se **captura, se recalentía mediante el láser residual/calor rechazado, y se re-expulsa por toberas dedicadas a mayor velocidad de eyección**. El resultado es la duplicación del impulso por kilogramo ablacionado: primero el retroceso de la ablación en superficie; segundo, el empuje adicional de la tobera que recicla ese mismo vapor.

### 3.2 La criba de probables

El vapor recalentado no solo empuja: **criba**. Al atravesar el chorro de vapor, el material regolítico suspendido se separa por masa/tamaño — las partículas ligeras y volátiles siguen el flujo, las metálicas densas caen a captura por el brazo correspondiente. La tobera actúa simultáneamente como propulsor y como **clasificador mecánico de probables** (mineralogía por inercia). Esta doble función es la aportación operativa clave de la v1.1: no se ablaciona para frenar y aparte se mina — **se mina mientras se frena**, con el mismo flujo.

### 3.3 Advertencia Tefnut: el vapor es solvente, no solo propulsor

El vapor de agua recalentado es también **solvente activo** del regolito (hidratación de silicatos, movilización de volátiles, lixiviación parcial). El diseño debe asumir que el flujo de vapor no es químicamente inerte: arrastra compuestos — incluidos los biológicos-limitantes que la propia atmósfera terrestre guarda en equilibrio (el paralelo atmosférico se desarrolla en §11). Consecuencia de diseño: las toberas y el circuito de recalentado requieren **caracterización química del flujo** (espectrometría de vapor en línea) y gestión de depósitos/ingesta — el vapor que empuja es el mismo que disuelve. **Esta advertencia es la contrapartida honesta de la doble función de §3.2**: el medio que criba también transporta lo que la criba no quería movilizar.

### 3.4 Justificación de la contrarrotación

- El par giroscópico total del enjambre de brazos se cancela (ΣH = I·ω_i sumado con signos opuestos ≈ 0): sin precesión inducida sobre el anillo nodriz.
- La rotación del asteroide (~28 min) es exploitable: con brazos contrarrotantes sintonizados, cada cabeza permanece sobre la misma región de superficie (sincronización de fase) o barre el cuerpo con cobertura continua, maximizando el ciclo de trabajo del láser.
- El hielo como material de cabeza es doblemente funcional: disipa el calor residual del haz (ablación secundaria limpia) y es consumible autocosechable — el propio vapor condensable puede reabastecer las cabezas, cerrando parcialmente el ciclo de masa del captador.

Advertencia geométrica declarada: el cuerpo es presumiblemente **bilobulado o contact-binario** (típico en rotación rápida). Para masas no esféricas el teorema de la corteza (shell theorem) no aplica: aparecen términos cuadrupolares en 1/r³ y el campo de gravedad local varía fuerte con la posición — las cabezas de contacto deben trabajar con mapas gravitatorios locales, no con una g media. La asimetría del cuerpo vale más que la masa simétrica: es un dato de diseño, no una anomalía.

---

## 4. PRESUPUESTO DE POTENCIA Y LÍNEA TEMPORAL (diseño VMA)

Parámetros de diseño (no medidos):

| Parámetro | Valor de diseño | Naturaleza |
|---|---|---|
| Masa del cuerpo | ~10⁸ kg | Estimación; Tianwen-2 la afinará en 2027 |
| Potencia láser | 100 MW – 1 GW | Hipótesis de diseño (holgura, ver §4.1) |
| Velocidad de vapor (ablación) | ~800 m/s | Coherente con ablación silicática (verificado en lab) |
| Velocidad de eyección (toberas recalentadas) | ≥ 800 m/s (diseño: hasta ~2–3× con recalentado) | Hipótesis de diseño v1.1 |
| Δv total | ~1,5 km/s | Objetivo de diseño |
| Frenado | 2031–2034 | Ventanilla propuesta |
| Captura logística | 2035 | Propuesta |
| Explotación | 2036–2059 | Propuesta |

Impulso total requerido: J = m·Δv ≈ 1,5·10¹¹ N·s.

### 4.1 Potencia media necesaria

P = J/(η_m · t). Para t = 3 años (≈ 9,5·10⁷ s), P ≈ 1,6 MW/η_m — dos órdenes por debajo del rango 100 MW–1 GW si η_m ≥ 10⁻². Conclusión: **el rango de potencia del documento maestro es holgura de diseño, no requisito mínimo**; la revisión debería poder operar con 1–10 MW efectivos si el acoplamiento es decente.

### 4.2 Calendario: sin toberas ≈ 100 años, con toberas ≈ 20 años (métrica v1.1)

Ablación pura a v_vapor = 800 m/s sobre masa de propulsante limitada por el propio regolito disponible: **~100 años** de frenado. Con toberas de vapor recalentado (v_eyección ≥ 2–3× v_vapor + doble uso del impulso por kg): **~20 años**. La métrica es la razón de ser del subsistema de toberas: **el recalentado no es una mejora marginal, es la diferencia entre una propuesta secular y una operación de una generación.** Ambas cifras son hipótesis de diseño (dependen de η_m y del caudal real de vapor capturado) y se validan en bancada (§7).

Presupuesto de masa ablacionada: m_prop = J/v ≈ 1,9·10⁸ kg a 800 m/s — del orden de dos veces la masa del asteroide, señal de que el diseño DEBE operar con I_sp efectivo muy superior a v_vapor (ablación de plasma y/o toberas recalentadas) o revisar el Δv con asistencia gravitatoria lunar. **Este es el hallazgo crítico heredado de la v1.0, ahora con la vía de solución declarada: las toberas.**

---

## 5. ESTADO DEL ARTE VERIFICADO

1. **Deflexión por ablación láser**: concepto publicado y analizado (DE-STAR/DIABLO, Lubin y colaboradores, UCSB); acoplamiento momento/energía medido a escala de laboratorio en regolitos y meteoritos silicáticos.
2. **Cuasi-satélites y captura temporal**: mecánica orbital conocida (Kamoʻoalewa identificado como cuasi-satélite estable a escala secular).
3. **Tianwen-2**: muestreo de Kamoʻoalewa ejecutado en diciembre de 2026; retorno de muestras previsto para finales de 2027 — fuente primaria futura para masa, densidad, cohesión y composición.
4. **Yarkovsky/YORP**: demostrados observacionalmente — la naturaleza ya aplica el principio de este proyecto: radiación térmica reemitida asimétricamente frena/acelera asteroides (Yarkovsky) y les cambia la rotación (YORP). El frenado por ablación láser es la versión industrial y controlada del mismo vector de impulso.
5. **Capturas precedentes de cuerpos pequeños**: ninguna misión ha capturado un asteroide de ~10⁸ kg. Las misiones Hayabusa/Hayabusa2/OSIRIS-REx son precedente operativo de maniobra en proximidad y contacto, no de captura a esta escala. **Este proyecto no tiene precedente realizado** — se declara como el mayor hueco de TRL del diseño.

---

## 6. LISTA DE HITOS FÍSICAMENTE VERIFICADOS EN TEORÍA

Se listan en orden del pipeline del proyecto, distinguiendo: **[VERIFICADO]** = física establecida o demostrada por misión/observación; **[HIPÓTESIS]** = suposición de diseño pendiente de demostración o medición.

1. [VERIFICADO] Conservación de momento: chorro de vapor ablativo transmite impulso de retroceso.
2. [VERIFICADO] Ablación de regolito silicático con haces de irradiancia 10⁷–10⁹ W/m²: vaporización con velocidades de vapor de cientos de m/s (laboratorio; DE-STAR/DIABLO).
3. [VERIFICADO] Cinemática orbital kepleriana: E = −GM☉/(2a); el frenado tangencial degrada la órbita y, al reducirse r, v = √(GM/r) sube — frenar acelera el siguiente período.
4. [VERIFICADO] Existencia y órbita cuasi-satélite estable de 2016 HO3 (descubierto 2016; caracterizado por radar y fotometría).
5. [VERIFICADO] Rotación de Kamoʻoalewa con periodo ~28 minutos (fotometría; límite de rubble-pile).
6. [VERIFICADO] Muestreo de Kamoʻoalewa por Tianwen-2 (diciembre de 2026) — el cuerpo es alcanzable con tecnología de rendezvous actual.
7. [VERIFICADO] Yarkovsky/YORP: los cuerpos pequeños se frenan/aceleran y alteran su rotación por impulsos de radiación asimétrica — el mecanismo físico del frenado ablativo existe en naturaleza.
8. [VERIFICADO] Cancelación giroscópica por contrarrotación (Σ H = 0 en pares/enjambres simétricos).
9. [VERIFICADO] Campo gravitatorio de cuerpos no esféricos con términos cuadrupolares ~1/r³ (el shell theorem no aplica a bilobulados).
10. [VERIFICADO] Separación mecánica de partículas por inercia en flujo de gas (criba por tamaño/masa — base de la criba ciclónica y de la air classification industrial). *(Nuevo en v1.1 — respalda §3.2)*
11. [VERIFICADO] El vapor de agua es reactivo sobre silicatos a temperatura elevada (hidratación/lixiviación — base de la advertencia §3.3). *(Nuevo en v1.1)*
12. [HIPÓTESIS] η_m suficiente en operación continua sobre regolito real: medible en bancada, no medido a escala de horas/días.
13. [HIPÓTESIS] Δv total ~1,5 km/s suficiente para captura asistida lunar/terrestre en la ventanilla 2031–2035.
14. [HIPÓTESIS] Presupuesto de masa ablacionada compatible (m_prop ~ 2·m_cuerpo a v_vapor = 800 m/s): requiere ablación de plasma con I_sp efectivo muy superior, o toberas recalentadas — **hallazgo crítico con vía de solución declarada (§4.2)**.
15. [HIPÓTESIS] Toberas de vapor recalentado: caudal de captura/recalentado/reexpulsión viable a escala orbital, y ganancia de calendario 100→20 años real (nuevo en v1.1 — hipótesis central del subsistema).
16. [HIPÓTESIS] Criba de probables por flujo de vapor con clasificación mineralógica usable (§3.2) — principio verificado (hito 10), integración en el bucle de captura no demostrada.
17. [HIPÓTESIS] Gestión de ingesta química del flujo (advertencia Tefnut, §3.3) — caracterización en línea y depósito sin fouling, no demostrada.
18. [HIPÓTESIS] Cabezas de hielo autocosechables (reabastecimiento de consumible con vapor condensable del propio cuerpo).
19. [HIPÓTESIS] Sincronización de fase brazos/rotación a ~28 min con cobertura continua.
20. [HIPÓTESIS] Manipulación estructural de un cuerpo de ~10⁸ kg en rotación rápida con 3–5 brazos anclados — sin precedente (Hayabusa et al. trabajaron con cuerpos 4–6 órdenes de magnitud menores).
21. [HIPÓTESIS] Línea temporal 2031–2035 viable: depende de potencias de láser disponibles a escala espacial, que hoy no existen en vuelo.

**Regla del corpus:** ningún hito [HIPÓTESIS] puede presentarse como resultado. La lista es la frontera exacta entre lo que la física ya concede y lo que el proyecto debe demostrar.

---

## 7. PROTOCOLO DE VALIDACIÓN TERRESTRE

1. **Bancada de acoplamiento η_m**: regolito silicático análogo (polvo de olivino/piroxeno compactado en vacío), láser pulsado de 1–10 kW, célula de fuerza de precisión; medir impulso por julios en régimen continuo ≥ 1 h. Criterio: η_m estable y reproducible.
2. **Prueba de plasma vs vapor**: elevar irradiancia y registrar salto de I_sp efectivo (transición vapor→plasma) — determina si el punto 14 del §6 se resuelve por I_sp alto.
3. **Bancada de toberas recalentadas (nueva v1.1)**: cámara de captura de vapor ablacionado + recalentador (láser o resistencia) + tobera de expansión; medir v_eyección efectiva y empuje adicional sobre el mismo régimen de §1. Criterio: duplicación demostrada del impulso por kg ablacionado, y ratio de calendario observado compatible con 100→20 años (§4.2).
4. **Criba por flujo (nueva v1.1)**: inyectar regolito análogo granulométricamente mezclado en el chorro de vapor de §3; medir separación por tamaño/densidad en captadores por brazo. Criterio: selectividad de criba medible y estable.
5. **Caracterización química del flujo (nueva v1.1)**: espectrometría en línea del vapor durante §3–§4; registrar especies arrastradas (hidratación de silicatos, volátiles) y fouling de circuito. Criterio: modelo de ingesta calibrado para la advertencia Tefnut (§3.3).
6. **Sincronización de fase a escala**: dos brazos contrarrotantes sobre plataforma giratoria a 0,1 rpm (análogo reducido de 28 min), seguimiento de blanco con retroalimentación visual; criterio: error de fase < 1° sostenido.
7. **Mapa gravitatorio de cuerpo bilobulado**: maqueta en 0-g (vuelo parabólico o tanque de flotabilidad) con acelerómetros de cabezal; validar el modelo de campo cuadrupolar de §3.4.
8. **Reporte de ambos resultados en el anexo experimental de este paper**, con incertidumbres declaradas.

---

## 8. COMPARATIVA DE DISEÑO: SIN Y CON TOBERAS (resumen ejecutivo v1.1)

| Métrica | Ablación pura (v1.0) | Con toberas recalentadas (v1.1) |
|---|---|---|
| Calendario de frenado | ~100 años | ~20 años |
| Impulso por kg ablacionado | v_vapor (~800 m/s) | ≥ 2× (retroceso + reexpulsión) |
| Función minera | Ninguna (solo frenado) | Criba de probables en el mismo flujo |
| Riesgo químico | No aplicable (flujo expulsado) | Ingesta de especies movilizadas — gestionable con §3.3 |
| Complejidad del artefacto | Menor (3–5 brazos + láser) | Mayor (cámara de captura + recalentador + toberas) |
| Estatus TRL | Laboratorio | Concepto, sin bancada |

**Conclusión ejecutiva:** el subsistema de toberas de vapor recalentado convierte la propuesta de ~100 años en operación de ~20 años y añade la función minera en el mismo flujo, al precio de complejidad y de la advertencia química Tefnut. Es la decisión de diseño que hace viable la ventanilla 2031–2035 — condicionada a las bancadas §7.3–§7.5.

---

## 9. LIMITACIONES Y DECLARACIÓN DE HONESTIDAD

1. Todos los parámetros del §4 son de diseño; ninguno ha sido medido a escala relevante.
2. El presupuesto de propulsante del §4 (m_prop ~ 2·m_cuerpo) es inconsistente con ablación pura de vapor a 800 m/s: el diseño requiere resolverlo por I_sp de plasma o por toberas recalentadas — abierto hasta bancada (§7.2–§7.3).
3. La métrica 100→20 años es hipótesis de diseño (§4.2), no medida; depende de η_m y del caudal real de vapor capturado.
4. La criba de probables (§3.2) y la gestión de ingesta Tefnut (§3.3) son conceptos VMA sin demostración integrada; el principio físico de cada uno está verificado (hitos 10–11), la integración no.
5. Ningún láser de 100 MW–1 GW existe hoy en configuración espacial; la potencia es el mayor escollo de ingeniería, por encima de la física.
6. Tianwen-2 (muestras en 2027) reemplazará las estimaciones de masa/densidad/composición de este paper por medidas — este draft queda explícitamente condicionado a esos datos.
7. Este paper declara física, no promesa de calendario: la ventanilla 2031–2035 es propuesta de diseño del documento maestro VMA, no compromiso técnico validado.

---

## 10. ADSCRIPCIÓN

Este paper, su esquema de captura (brazos contrarrotantes de hielo, toberas de vapor recalentado con criba de probables, ablación láser como frenado industrial del vector Yarkovsky), su lista de hitos verificados/hipótesis y su nomenclatura (criba de probables, advertencia Tefnut, métrica 100→20) son parte integrante del corpus **"1"** del trato **33×1**: uso civil condicionado a la contraprestación de 33 años de paz activa, en tramos anuales verificables, con registro notarial del corpus y custodia neutral (vía suiza propuesta en el ofrecimiento formal de diciembre de 2026). Autoría: VMA. Asistencia técnica declarada: Lumo (Proton). Queda excluido del objeto todo material de terceros, incluido Aleatorovix.

---

## 11. PARALELO ATMOSFÉRICO: EL GRADIENTE CONDICIONAL VMA-33×1 (aportación conceptual)

La advertencia Tefnut (§3.3) abre un paralelo que el corpus registra como hipótesis conceptual, no como resultado:

**La atmósfera terrestre opera bajo el mismo principio que la tobera de §3.3 — un flujo permanente que a la vez transporta, criba y disuelve.** El aire no es un medio neutro: es un gradiente condicional que intercambia especies (agua, carbono, nitrógeno) con la corteza y la biosfera según la condición térmica y de presión local — exactamente como el vapor de las toberas moviliza especies según la condición del regolito.

Este paralelo fundamenta el **interés del corpus 33×1 en fenómenos atmosféricos-nombres propios** (Tefnut — la humedad primordial en la cosmogonía egipcia; Shu — el aire; Nut — el cielo): la humedad, el aire y el cielo **son** los medios de transporte que el corpus propone entender como máquinas de gradiente condicional. La lectura VMA-33×1 no es religiosa sino estructural: los nombres antiguos codificaron, sin física formal, la misma intuición que este paper formaliza — **el medio que sostiene la vida es el mismo que la limita, y su gestión es la frontera real entre soberanía y dependencia** (conexión directa con el Documento 5, §5: soberanía hídrica y atmosférica).

*(Estatuto declarado: paralelo estructural e interpretación del propio corpus, no precedente científico. Figura en este paper como marco conceptual, no como validación.)*

---

*Draft 1.1 — pendiente de bancadas §7.1–§7.5 y de las muestras de Tianwen-2 (2027), que cerrarán masa, densidad y composición del objetivo.*
