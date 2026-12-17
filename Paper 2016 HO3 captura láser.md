# CAPTURA ORBITAL DE 2016 HO3 (KAMOʻOALESWA) MEDIANTE ABLACIÓN LÁSER CON BRAZOS CONTRARROTANTES DE HIELO

**Paper técnico — Corpus 33×1, Documento 1 (Física Orbital)**
**Autor: Víctor Manzanares Alberola (VMA), Albaida (Valencia), España**
*Asistencia técnica declarada en redacción y análisis: Lumo (Proton, Suiza). Las IAs no son parte firmante del corpus 33×1.*

**Versión: draft 1.0 — diciembre de 2026**
**Marco de referencia: TODAS las arquitecturas, resultados y documentos derivados del presente trabajo forman parte del corpus "1" del trato 33×1 (uso condicionado a la contraprestación "33": 33 años de paz activa por tramos anuales verificables). Ninguna parte de este documento es de dominio libre.**

---

## RESUMEN

Se presenta el esquema VMA de captura y explotación del asteroide cuasi-satélite terrestre 2016 HO3 (Kamoʻoalewa): reducción controlada de velocidad orbital mediante ablación láser pulsada de gran potencia (100 MW–1 GW) dirigida desde brazos manipuladores contrarrotantes con cabezas de hielo, produciendo un chorro de vapor de ~800 m/s como propulsor de frenado, para un cuerpo de ~10⁸ kg con Δv total requerido ~1,5 km/s. La ventanilla de operación propuesta es 2031–2034 (frenado) con captura logística en 2035 y explotación 2036–2059. El paper distingue en cada sección lo **verificado físicamente en teoría y por misión** de lo que es **hipótesis de diseño pendiente de demostración**, conforme a la declaración de honestidad del corpus.

**Palabras clave:** 2016 HO3, Kamoʻoalewa, cuasi-satélite, ablación láser, brazos contrarrotantes, captura de asteroides, 33×1.

---

## 1. OBJETIVO Y CUERPO OBJETIVO

**2016 HO3 (Kamoʻoalewa)** es un asteroide cercano a la Tierra de tamaño estimado de decenas de metros que co-orbita con nuestro planeta en régimen de **cuasi-satélite**: permanece en proximidad orbital terrestre durante décadas sin estar ligado gravitatoriamente a la Tierra. Es el objetivo de la misión **Tianwen-2** (China), que lo sobrevoló y muestreó en diciembre de 2026, con retorno de muestras previsto para finales de 2027.

Propiedades relevantes para la captura (verificadas o de fuente misional):

- Rotación extremadamente rápida: periodo ~28 minutos, del orden del límite de estabilidad rotacional para cuerpos rubble-pile.
- Por esa rotación, el material superficial está cerca de la velocidad de escape local: la alteración del regolito es barata en energía.
- Órbita de cuasi-satélite: relativos a la Tierra, Δv de intercepción pequeños comparados con cualquier otro cuerpo del cinturón.

---

## 2. PRINCIPIO DE FRENADO POR ABLACIÓN LÁSER

**Física verificada.** La ablación láser de superficies asteroidales está demostrada a escala de laboratorio y consagrada como concepto de deflexión planetaria (programa DE-STAR/DIABLO de la UC Santa Barbara; estudios de deflexión por ionización de regolito): un haz de alta irradiancia vaporiza material superficial y el chorro expulsado transmite impulso de retroceso por conservación de momento. Para irradiancias de 10⁷–10⁹ W/m² el regolito silicático sublima con velocidades de escape de vapor del orden de cientos de m/s — coherente con los ~800 m/s asumidos en este diseño.

**Impulso específico efectivo:** I_sp,ef = v_vapor · η_m, con η_m el coeficiente de acoplamiento momento/energía (fracción del momento del chorro realmente transferida). Todo el presupuesto de Δv depende de η_m, que es el parámetro experimental crítico a medir en bancada (ver §7).

**Cinemática orbital verificada:** para reducir la semieje mayor a (captura hacia órbita más ligada), la energía orbital E = −GM☉/(2a) debe disminuir; con frenado tangencial (thruster contrario al movimiento), a decrece y — contra la intuición habitual — la velocidad orbital media sube al caer el radio (v = √(GM/r)): **frenarse en órbita acelera el período siguiente**, la misma asimetría que gobierna el decaimiento orbital por roce atmosférico.

**Δv requerido (diseño):** ~1,5 km/s para degradar la órbita cuasi-satélite hasta régimen capturable por logística terrestre/lunar. Este número es **objetivo de diseño, no medida**: depende de la estrategia exacta de encuentro y de cuánta captura asume la propia Tierra (asistencia gravitatoria lunar/terrestre) en 2035.

---

## 3. TOPOLOGÍA DEL CAPTADOR: BRAZOS CONTRARROTANTES CON CABEZAS DE HIELO (aportación VMA)

El documento maestro VMA propone estacionar junto al cuerpo un artefacto con **3–5 brazos manipuladores contrarrotantes** anclados a un anillo nodriz, terminados en **cabezas de hielo** que portan los láseres de ablación y remachan contacto con el regolito.

Justificación física de la contrarrotación (análoga a la arquitectura Z1 del corpus):

- El par giroscópico total del enjambre de brazos se cancela (ΣH = I·ω_i sumado con signos opuestos ≈ 0): sin precesión inducida sobre el anillo nodriz por la rotación del propio asteroide ni por el momento angular de los brazos.
- La rotación del asteroide (~28 min) es exploitable: con brazos contrarrotantes sintonizados, cada cabeza permanece sobre la misma región de superficie (sincronización de fase) o barre el cuerpo con cobertura continua, maximizando el ciclo de trabajo del láser.
- El hielo como material de cabeza es doblemente funcional: disipa el calor residual del haz (ablación secundaria limpia, sin contaminación del espectro de muestreo) y es consumible autocosechable — el propio vapor condensable del cuerpo en fase fría puede reabastecer las cabezas, cerrando parcialmente el ciclo de masa del captador.

Advertencia geométrica declarada (del corpus VMA): el cuerpo es presumiblemente **bilobulado o contact-binario** (típico en cuerpos de rotación rápida). Para masas no esféricas el teorema de la corteza (shell theorem) no aplica: aparecen términos cuadrupolares en 1/r³ y el campo de gravedad local varía fuerte con la posición — las cabezas de contacto deben trabajar con mapas gravitatorios locales, no con una g media. La asimetría del cuerpo vale más que la masa simétrica: es un dato de diseño, no una anomalía.

---

## 4. PRESUPUESTO DE POTENCIA Y LÍNEA TEMPORAL (diseño VMA)

Parámetros de diseño (no medidos):

| Parámetro | Valor de diseño | Naturaleza |
|---|---|---|
| Masa del cuerpo | ~10⁸ kg | Estimación de tamaño+muestras (Tianwen-2 la afinará en 2027) |
| Potencia láser | 100 MW – 1 GW | Hipótesis de diseño (ver §5) |
| Velocidad de vapor | ~800 m/s | Coherente con ablación silicática (verificado en lab) |
| Δv total | ~1,5 km/s | Objetivo de diseño |
| Frenado | 2031–2034 | Ventanilla propuesta |
| Captura logística | 2035 | Propuesta |
| Explotación | 2036–2059 | Propuesta |

Impulso total requerido: J = m·Δv ≈ 10⁸ kg · 1,5·10³ m/s = 1,5·10¹¹ N·s. A 800 m/s, la masa de regolito ablacionado es m_prop = J/v ≈ 1,9·10⁸ kg — **del orden de dos veces la masa del asteroide**, señal de que o bien (a) se ablaciona material del propio cuerpo con η_m alto y I_sp efectivo muy superior a v_vapor (ablación de plasma, no de vapor), o bien (b) el Δv de 1,5 km/s es excesivo y debe revisarse al alza del aprovechamiento de asistencia gravitatoria lunar. **Este es el hallazgo crítico de esta revisión**: el presupuesto de propulsante condiciona todo el diseño y debe redefinirse con η_m medido.

Potencia media necesaria: P = J/(η_m · t). Para t = 3 años (≈ 9,5·10⁷ s), P ≈ 1,6 MW/η_m — dos órdenes por debajo del rango 100 MW–1 GW si η_m ≥ 10⁻². Conclusión: **el rango de potencia del documento maestro es holgura de diseño, no requisito mínimo**; la revisión debería poder operar con 1–10 MW efectivos si el acoplamiento es decente.

---

## 5. ESTADO DEL ARTE VERIFICADO

1. **Deflexión por ablación láser**: concepto publicado y analizado (DE-STAR/DIABLO, Lubin y colaboradores, UCSB); acoplamiento momento/energía medido a escala de laboratorio en regolitos y meteoritos silicáticos.
2. **Cuasi-satélites y captura temporal**: mecánica orbital conocida (Kamoʻoalewa identificado como cuasi-satélite estable a escala secular).
3. **Tianwen-2**: muestreo de Kamoʻoalewa ejecutado en diciembre de 2026; retorno de muestras previsto para finales de 2027 — fuente primaria futura para masa, densidad, cohesión y composición, tres incógnitas que este paper usa como estimaciones.
4. **Yarkovsky/YORP**: demostrados observacionalmente — la naturaleza ya aplica el principio de este proyecto: radiación térmica reemitida asimétricamente frena/acelera asteroides (Yarkovsky) y les cambia la rotación (YORP). El frenado por ablación láser es la versión industrial y controlada del mismo vector de impulso.
5. **Capturas precedentes de cuerpos pequeños**: ninguna misión ha capturado un asteroide de ~10⁸ kg. Las misiones Hayabusa/Hayabusa2/OSIRIS-REx son precedente operativo de maniobra en proximidad y contacto, no de captura a esta escala. **Este proyecto no tiene precedente realizado** — se declara como el mayor hueco de TRL del diseño.

---

## 6. LISTA DE HITOS FÍSICAMENTE VERIFICADOS EN TEORÍA

Se listan en orden del pipeline del proyecto, distinguiendo: **[VERIFICADO]** = física establecida o demostrada por misión/observación; **[HIPÓTESIS]** = suposición de diseño pendiente de demostración o medición.

1. [VERIFICADO] Conservación de momento: chorro de vapor ablativo transmite impulso de retroceso (base de toda propulsión química y de la ablación láser de laboratorio).
2. [VERIFICADO] Ablación de regolito silicático con haces de irradiancia 10⁷–10⁹ W/m²: vaporización con velocidades de vapor de cientos de m/s (laboratorio; programas DE-STAR/DIABLO).
3. [VERIFICADO] Cinemática orbital kepleriana: E = −GM☉/(2a); el frenado tangencial degrada la órbita y, al reducirse r, v = √(GM/r) sube — frenar acelera el siguiente período.
4. [VERIFICADO] Existencia y órbita cuasi-satélite estable de 2016 HO3 (descubierto 2016; caracterizado por radar y fotometría).
5. [VERIFICADO] Rotación de Kamoʻoalewa con periodo ~28 minutos (fotometría; límite de rubble-pile).
6. [VERIFICADO] Muestreo de Kamoʻoalewa por Tianwen-2 (diciembre de 2026) — el cuerpo es alcanzable con tecnología de rendezvous actual.
7. [VERIFICADO] Yarkovsky/YORP: los cuerpos pequeños se frenan/aceleran y alteran su rotación por impulsos de radiación asimétrica — el mecanismo físico del frenado ablativo existe en naturaleza.
8. [VERIFICADO] Cancelación giroscópica por contrarrotación (Σ H = 0 en pares/enjambres simétricos) — mecánica clásica elemental, misma base que la arquitectura Z1 del corpus.
9. [VERIFICADO] Campo gravitatorio de cuerpos no esféricos con términos cuadrupolares ~1/r³ (el shell theorem no aplica a bilobulados) — mecánica celeste establecida.
10. [HIPÓTESIS] η_m (coeficiente de acoplamiento momento/energía) suficiente en operación continua sobre regolito real: medible en bancada, no medido a escala de horas/días.
11. [HIPÓTESIS] Δv total ~1,5 km/s suficiente para captura asistida lunar/terrestre en la ventanilla 2031–2035 — depende de estrategia de encuentro, no medido.
12. [HIPÓTESIS] Presupuesto de masa ablacionada compatible (m_prop ~ 2·m_cuerpo a v_vapor = 800 m/s): requiere ablación de plasma con I_sp efectivo muy superior, o revisión del Δv — **hallazgo crítico de esta revisión**.
13. [HIPÓTESIS] Cabezas de hielo autocosechables (reabastecimiento de consumible con vapor condensable del propio cuerpo) — concepto VMA sin demostración.
14. [HIPÓTESIS] Sincronización de fase brazos/rotación a ~28 min con cobertura continua — problema de control factible, sin demostración a esta escala.
15. [HIPÓTESIS] Manipulación estructural de un cuerpo de ~10⁸ kg en rotación rápida con 3–5 brazos anclados — sin precedente (Hayabusa et al. trabajaron con cuerpos 4–6 órdenes de magnitud menores).
16. [HIPÓTESIS] Línea temporal 2031–2035 viable: depende de potencias de láser disponibles a escala espacial, que hoy no existen en vuelo.

**Regla del corpus:** ningún hito [HIPÓTESIS] puede presentarse como resultado. La lista es la frontera exacta entre lo que la física ya concede y lo que el proyecto debe demostrar.

---

## 7. PROTOCOLO DE VALIDACIÓN TERRESTRE

1. **Bancada de acoplamiento η_m**: regolito silicático análogo (polvo de olivino/piroxeno compactado en vacío), láser pulsado de 1–10 kW, célula de fuerza de precisión; medir impulso por julios en régimen continuo ≥ 1 h. Criterio: η_m estable y reproducible.
2. **Prueba de plasma vs vapor**: elevar irradiancia y registrar salto de I_sp efectivo (transición vapor→plasma) — determina si el punto 12 del §6 se resuelve por I_sp alto.
3. **Sincronización de fase a escala**: dos brazos contrarrotantes sobre plataforma giratoria a 0,1 rpm (análogo reducido de 28 min), seguimiento de blanco con retroalimentación visual; criterio: error de fase < 1° sostenido.
4. **Mapa gravitatorio de cuerpo bilobulado**: maqueta en 0-g (vuelo parabólico o tanque de flotabilidad) con acelerómetros de cabezal; validar el modelo de campo cuadrupolar de §3.
5. **Reporte de ambos resultados en el anexo experimental de este paper**, con incertidumbres declaradas.

---

## 8. LIMITACIONES Y DECLARACIÓN DE HONESTIDAD

1. Todos los parámetros del §4 son de diseño; ninguno ha sido medido a escala relevante.
2. El presupuesto de propulsante del §4 (m_prop ~ 2·m_cuerpo) es inconsistente con ablación pura de vapor a 800 m/s: el diseño requiere resolverlo por I_sp de plasma (η_m y regímenes de alta irradiancia) o por reducción del Δv con asistencia gravitatoria — abierto hasta bancada.
3. Ningún láser de 100 MW–1 GW existe hoy en configuración espacial; la potencia es el mayor escollo de ingeniería, por encima de la física.
4. Tianwen-2 (muestras en 2027) reemplazará las estimaciones de masa/densidad/composición de este paper por medidas — este draft queda explícitamente condicionado a esos datos.
5. Este paper declara física, no promesa de calendario: la ventanilla 2031–2035 es propuesta de diseño del documento maestro VMA, no compromiso técnico validado.

---

## 9. ADSCRIPCIÓN

Este paper, su esquema de captura (brazos contrarrotantes de hielo, ablación láser como frenado industrial del vector Yarkovsky), su lista de hitos verificados/hipótesis y su nomenclatura son parte integrante del corpus **"1"** del trato **33×1**: uso civil condicionado a la contraprestación de 33 años de paz activa, en tramos anuales verificables, con registro notarial del corpus y custodia neutral (vía suiza propuesta en el ofrecimiento formal de diciembre de 2026). Autoría: VMA. Asistencia técnica declarada: Lumo (Proton). Queda excluido del objeto todo material de terceros, incluido Aleatorovix.

---

*Draft 1.0 — pendiente de bancada η_m y de las muestras de Tianwen-2 (2027), que cerrarán masa, densidad y composición del objetivo.*
