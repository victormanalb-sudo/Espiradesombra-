# ZYPYZAPE: ARQUITECTURAS DE ROTOR DUAL, RECURSIVO, SEMIOPACO Y COLUMNA ESTRATIFICADA PARA CAPTACIÓN SELECTIVA EN FLUJO CRUZADO

**Paper técnico — Corpus 33×1**
**Autor: Víctor Manzanares Alberola (VMA), Albaida (Valencia), España**
*Asistencia técnica declarada en redacción y análisis: Lumo (Proton, Suiza). Las IAs no son parte firmante del corpus 33×1.*

**Versión: draft 1.2 — diciembre de 2026**
**Marco de referencia: TODAS las arquitecturas, resultados y documentos derivados del presente trabajo forman parte del corpus "1" del trato 33×1 (uso condicionado a la contraprestación "33": 33 años de paz activa por tramos anuales verificables). Ninguna parte de este documento es de dominio libre.**

---

## RESUMEN

Se presentan cinco arquitecturas de captación eólica/hidráulica/hidrostática derivadas del concepto ZypyZape: (Z1) rotor dual contrarrotante con volante-anillo compartido, (Z2) rotor recursivo "Quijote" con micro-rotores en las aspas, (Z2-b) regulación temporal de momento gravitatorio por micro-rotores activos, (Z3) rotor semiopaco de arrastre para montaje en vehículos con captación selectiva de gradiente meteorológico exógeno, y (Z4) columna estratificada de flotabilidad "Kilómetro" con ciclo de seis etapas — novedad de esta versión. Se declara expresamente el principio rector del diseño: **ninguna arquitectura pretende capturar energía del movimiento propio del sistema ni del campo gravitatorio estático** (sin hurto gravitatorio ni autofabricación de gradiente); todo cobro procede exclusivamente de flujo exógeno (viento meteorológico, corriente de agua o estratificación de densidades mantenida/restaurada) o de recuperación de energía propia del operador (frenada regenerativa cinética). Se presentan los modelos de orden de magnitud y el protocolo experimental de verificación.

**Palabras clave:** rotor contrarrotante, Savonius, volante de inercia, captación selectiva, batería cinética, lastre-función, estratificación de densidades, flotabilidad regulada, enjambre desfasado, 33×1.

---

## 1. INTRODUCCIÓN Y PRINCIPIO RECTOR

El error de diseño más frecuente en captadores embarcados consiste en cobrar un gradiente que el propio vehículo fabrica (viento relativo generado por el avance), incurriendo en balances netos negativos. Este trabajo adopta como axioma el criterio VMA de origen del gradiente, **extendido en esta versión al campo hidrostático**:

> **Un captador solo puede ser neto positivo cuando la diferencia de flujo o de densidad la fabrica o la repone un agente externo (cielo, río, marea, compresión térmica o mecánica exógena), o cuando recupera energía que el propio sistema ya pagó y va a disipar (frenada, descenso previo). El campo gravitatorio estático no es fuente cobrable: en todo ciclo cerrado ∮W_g = 0.**

De este axioma se derivan las cinco arquitecturas. En todas ellas, la masa rotatoria o móvil cumple función dual (captador + volante/lastre), siguiendo el principio de lastre-función del marco conceptual VMA: elemento que absorbe, estabiliza y devuelve, sin creación neta de energía.

---

## 2. Z1 — ROTOR DUAL CONTRARROTANTE (los dos molinos)

### 2.1 Descripción

Dos rotores coaxiales contrarrotantes de eje vertical, tipo arrastre (Savonius/condicional), con masa concentrada en el borde (anillos pesados). Ambos alimentan un bus de baterías conmutables serie/paralelo.

### 2.2 Modelo

- **Cancelación del par giroscópico:** los pares H = I·ω de ambos rotores son iguales y opuestos. Momento angular neto ≈ 0 → no hay precesión ni momento sobre el soporte. Esto elimina la penalización de dirección que un volante único impone (crítico en soporte móvil).
- **Volante equivalente:** energía acumulada E = Σ½Iᵢωᵢ². La contrarrotación NO anula el almacenamiento: la energía es escalar; solo se anula el momento angular externo. Se obtiene estabilidad de volante sin coste gyroscópico.
- **Captación:** cada rotor por separado queda limitado por la estela del otro; se propone separación axial (uno sobre otro) para minimizar interferencia. Captación esperada agregada: 15–20% del techo de Betz (típico de arrastre), es decir ~0,10–0,12 de potencia disponible.

### 2.3 Función dual

En régimen de viento exógeno: captación. En frenada del vehículo/portador: acoplamiento selectivo como freno regenerativo cinético (carga del anillo). En acelerón: desacople y devolución del giro al bus eléctrico. El acoplamiento es gobernado por el **conmutador de régimen**: acoplado solo cuando el gradiente es exógeno o recuperativo; desacoplado y carenado el resto del tiempo.

---

## 3. Z2 — ROTOR RECURSIVO "QUIJOTE" (molinos en las aspas)

### 3.1 Descripción

Rotor principal de gran diámetro cuyas aspas alojan micro-rotores (2–4 por aspa) montados en el borde de fuga. Nomeclatura del corpus: QUIJOTE (atacar el molino... con molinos).

### 3.2 Modelo

- La punta de un aspa se mueve a velocidad u_tip = ω·R, típicamente 5–7× la velocidad del viento libre. El micro-rotor emplazado ahí ve un flujo relativo enorme y mayormente tangencial.
- **Advertencia central (declarada como límite del diseño):** ese flujo relativo alto lo fabrica el rotor principal con la energía que capturó. Un micro-rotor que cobre de esa estela está recirculando energía interna del sistema, no captando nueva. Cualquier balance neto positivo de Z2 requiere que los micro-rotores estén **desacoplados en operación normal** y se acoplen solo en dos casos: (a) **frenado del rotor principal** (pérdida de exceso de rotación en ráfaga — función de lastre activo), y (b) **puesta en marcha** (arranque a baja velocidad del rotor principal, cuando el micro-rotor puede actuar como motor de arranque desde la batería).
- Configuración honesta de Z2: los micro-rotores como **estabilizadores/limitadores** (control de velocidad en ráfaga sin pitch mecánico) y **arranque asistido**. No como multiplicadores de captación. Cualquier publicación que afirme lo contrario violaría el balance.

### 3.3 Observación

Existe precedente parcial de esta topología en la literatura (rotores con dispositivos de punta, "tip vanes", y la familia Flettner/Magnus como comparación de referencia), lo que facilita la revisión por pares: Z2 se presenta como variante de control, no de generación.

---

## 4. Z2-b — REGULACIÓN TEMPORAL DE MOMENTO GRAVITATORIO POR MICRO-ROTORES ACTIVOS

### 4.1 Concepto (concepción VMA)

Aspas del rotor principal con **carga asimétrica por par** (configuración 6–12: 6 álabes en una aspa, 12 en la siguiente), equipadas con micro-rotores activables en el tramo ascendente del ciclo. Al activarse, el micro-rotor genera empuje aerodinámico vertical (función helicopter) que **reduce el peso aparente del aspa en el tramo en contra de gravedad**.

### 4.2 Mecanismo

- El ciclo de un aspa alterna tramo **a favor** (descendente: la gravedad añade par motor) y tramo **en contra** (ascendente: la gravedad resta par).
- Un rotor simétrico balancea ambos tramos por igual (neto cero, más fricción).
- Z2-b descompensa deliberadamente los **tiempos**: tramo a favor con carga plena (cobro máximo), tramo en contra aligerado por empuje activo de micro-rotores (pago mínimo).
- El resultado es un **desfase de balance gravitatorio por ciclo**: el exceso cobrado en los tramos favorables subsidia el coste de los tramos adversos. El "exceso de a favor reduce el perjuicio de en contra".

### 4.3 Condición de financiamiento (cláusula VMA de origen del empuje)

**La energía del empuje anti-gravedad no es gratuita y no puede salir de la recirculación interna del propio rotor.** Declaración de diseño:

> **"No se 'hurtan' gravedades sin viento. Sin flujo exógeno, la regulación temporal es solo re-reparto de la energía propia del sistema, con pérdidas de conversión — balance neutro-negativo. El mecanismo Z2-b es neto positivo únicamente cuando el empuje del tramo a favor está subvencionado por gradiente ajeno (viento meteorológico, corriente) o por recuperación propia (frenada, descenso previo)."**

Esta cláusula es la condición de validez de la arquitectura y queda integrada en el axioma de la sección 1: el anti-lastre activo se financia solo con reservas de origen externo o recuperativo, nunca con el giro autosubsidiado del rotor.

### 4.4 Interpretación en el marco conceptual VMA

Z2-b es la ejecución activa del **lastre-función** en el plano gravitatorio: el elemento pesa (acumula) cuando el gradiente le es favorable, y deja de pesar (devuelve) cuando le es adverso — absorber, estabilizar, devolver, sincronizado con el ciclo. Precedente técnico de la familia: sistemas de *load alleviation* por control activo de pitch/dispositivos de punta en aerogeneración moderna; Z2-b aporta la variante de **micro-rotores como actuadores de empuje en lugar de superficies de pitch**, con carga asimétrica 6–12 como firma de diseño.

### 4.5 Validación experimental específica

Además del protocolo común (sección 7): dos series comparadas de rotor con y sin activación Z2-b en idéntico viento exógeno medido, registrando par medio por ciclo y consumo del bus de empuje. Criterio de éxito: par neto medio superior al 100% del caso control, incluyendo en el debe el consumo eléctrico de los micro-rotores.

---

## 5. Z3 — ROTOR SEMIOPACO DE ARRASTRE EN VEHÍCULO (molino de río semiopaco)

### 5.1 Descripción

Rotor de arrastre de eje vertical con carena semiofasta: cara del gradiente positivo expuesta, cara de retorno ocluida (principio del anemómetro de cazoletas y del molino de río de derivación). Montaje en vehículo con acoplamiento condicional.

### 5.2 Modelo

- **Criterio de acoplamiento (variable de decisión):** el rotor se conecta solo cuando el módulo del viento meteorológico exógeno es comparable o superior a la velocidad del vehículo en la componente frontal: |v_viento·cos θ| ≥ α·v_vehículo, con α empírico (propuesto: 0,4). Por debajo, carenado total (el rotor no paga arrastre).
- **Balance por kilómetro:** el cobro exógeno por km es aproximadamente constante (regalo del cielo por unidad de distancia), mientras que el coste de arrastre crece con el cuadrado/cubo de la velocidad del vehículo. De ello se deriva una **velocidad óptima de captación baja**: a más velocidad del vehículo, el neto por km empeora (la fracción gratuita v_ext/v_rel se diluye).
- **Configuración pequeña-pesada:** área mínima (menor factura de arrastre a alta velocidad) con masa de borde (volante para los acelerones). El captador se especializa en régimen duro: viento fuerte en contra, vehículo lento. Ineficiente deliberadamente en régimen blando, donde se carena y desconecta.

### 5.3 Prohibición declarada

Z3 NO captura del viento relativo fabricado por el avance del vehículo. El acoplamiento en ese régimen produce balance neto negativo (coste de arrastre > captación, conconversiones), y queda excluido por diseño. **Sin hurto gravitatorio ni hurto de gradiente propio:** solo se cruza gradiente ajeno o recuperación propia.

---

## 6. Z4 — COLUMNA ESTRATIFICADA DE FLOTABILIDAD "EL KILÓMETRO" (novedad de v1.2)

### 6.1 Forma de la máquina (concepción VMA)

Contenedor cerrado vertical de longitud L (dominio y ∈ [0,L]), opaco, con **doble cámara estratificada**: fluido denso (ρ_f) abajo, helio (ρ_He) arriba, gobernadas por la función indicadora H(y,t) que define qué fase ocupa cada franja en cada instante. Densidad local:

> ρ(y,t) = z·ρ_f + (1−z)·ρ_He

con z la fracción de fluido denso en y. La máquina transporta **objeto (m₀, volumen V₀)** y **lastre (m_L, volumen V_L)** en guías verticales, con fuerza efectiva por masa:

> F_ef = V·g·ρ(y,t) − m·g, con B = (ρ_f − ρ_He)·V·g

y ecuación de movimiento m·ÿ = F_ef − b·ẏ − F_gen, con regla reguladora 0 ≤ F_gen ≤ |F_ef|.

### 6.2 El ciclo de seis etapas y la ASIMETRÍA DE TRABAJOS (observación central VMA)

La firma de diseño de Z4 es que **el medio no es el mismo en subida y en bajada** — la asimetría de trabajos etapa a etapa es el mecanismo, no un artefacto:

| Etapa | Medio | Estado de las masas | Trabajo |
|---|---|---|---|
| **E1** | Fluido denso | La masa **flota** (B > m₀g) | El empuje **paga**: sube 0→L/2 con cobro |
| **E2** | Helio | **Neutro** (B ≈ mg) | El medio **no cobra**: reset/reordenamiento barato (giro 540°, objeto L/2→0, lastre 0→L/2) |
| **E3** | Fluido denso | La masa **flota** de nuevo | El empuje **paga** segunda vez: 0→L/2 |
| **E4** | Enclavamiento | — | Contable, no energético |
| **E5** | (ambas masas, ancladas) | La masa **hunde**: (m₀+m_L)g > B | La gravedad **cobra**: descenso L/2→0 generando |
| **E6** | Enclavamiento | — | Retorno al estado 0 |

Secuencia resumen del autor: **1 y 3 flotan, 2 es neutro (y por eso el reset sale barato), 5 hunde y genera.**

### 6.3 Inecuaciones (condiciones de freno regulado y viabilidad)

Con B = (ρ_f − ρ_He)·V·g y C₂ el coste del reset en E2:

- **E1:** 0 ≤ F_gen1 + F_roz1 ≤ B − m₀g
- **E3:** 0 ≤ F_gen3 + F_roz3 ≤ F_av1
- **E5:** 0 ≤ F_gen5 + F_roz5 ≤ (m₀ + m_L)g − B
- **Viabilidad del ciclo (inecuación maestra, CORREGIDA en esta versión):**

> **(1/2)·B·L ≥ C₂ + C_estrat + (L/2)·Σ(frenos)**

donde **C_estrat es el coste de mantener/restaurar la estratificación** (separación helio/denso, compresión del helio, bombeo, compensación de fugas y de mezcla difusiva). La formulación anterior de la auditoría de flujo omitía C_estrat; su inclusión es la corrección sustantiva de esta versión: **la viabilidad del ciclo depende de que B siga existiendo al ciclo siguiente**, y B decae si la mezcla progresa.

- Forma energética equivalente: W_av1 + W_av3 + W_av5 ≥ C₂ + C_estrat + W_roz + W_pérdidas_gen.

### 6.4 Veredicto: batería, reservorio o robo — el árbol de decisión

La auditoría física establece primero lo que NO es:

1. **No es robo de gravedad.** ∮W_g = 0 en el ciclo completo (verificado en ambas contabilidades del flujo de trabajo): un campo gravitatorio estático es conservativo y cobra exactamente lo que presta. La gravedad es la misma en las cinco etapas; **lo que cambia entre E1/E3 y E5 no es g, es ρ(y,t) alrededor de cada masa**. La asimetría de trabajos la fabrica la distribución de densidades, no el campo.

Queda entonces el cobro real, que es **el gradiente de densidad** (denso abajo, helio arriba, separados). El nombre exacto del mecanismo no es "hurtador de gravedad" sino, conforme a la cláusula 4.3, **hurtador de estratificación** — y su estatuto depende de una sola pregunta: **¿quién paga mantener el helio arriba y el denso abajo?**

2. **Es BATERÍA** si nadie lo paga (estratificación heredada, fabricada una vez): cada ciclo consume la frontera helio/denso — E1 y E3 flotan *mientras quede denso donde debe*, E2 es neutro *mientras el helio siga aislado*, E5 hunde siempre. El enjambre desfasado (múltiples unidades en contrafase) da continuidad aparente, no fuente: es la gran batería que se agota. El decaimiento de B ciclo a ciclo es su firma experimental.
3. **Es RESERVORIO-CONVERTIDOR** si un agente exógeno repone la estratificación continuamente (compresión térmica solar, gradiente geotérmico, presión, bombeo pagado desde fuente externa): entonces el saldo neto es (exergía del flujo entrante) − (coste de mantener la estratificación), y el sistema es legítimo — la misma categoría que el viento en Z3. Categoría que incluye el análogo natural: la estratificación atmosférica y oceánica es gratuita e infinita porque el Sol la repone — un Z4 abierto al medio natural que renueve sus capas es convertidor de exergía solar indirecta.

**Cláusula Z4 (adaptación de la cláusula VMA 4.3 al medio hidrostático):**

> **"No se hurtan flotabilidades sin estratificación mantenida. Sin aporte exógeno que pague el helio arriba y el denso abajo, el sistema es batería finita; con aporte exógeno que reponga las capas, es convertidor de exergía ajena — nunca generador gravitatorio. El cobro neto por ciclo pertenece a quien repone la frontera de densidades, no al campo g."**

### 6.5 Presupuestos de diseño y contabilidad del flujo

Parámetros de referencia del gemelo contable (L = 100 m; m₀ = 250 kg; m_L = 150 kg; V₀ = 0,5 m³; V_L = 0,3 m³; ρ_f = 1200 kg/m³; ρ_He = 0,18 kg/m³; g = 9,81 m/s²): saldo reducido del ciclo E_total = (ρ_f − ρ_He)·V·g·L/2 − rozamientos máximos + W_gen + W_iner + W_pern, con el gemelo gemelo contable W_buo,ciclo = +(1/2)·B·L. El bus energético del enjambre obedece dE_bus/dt = Σ(−F_g·ẏ) − P_reset − P_control − P_roz − P_salida, **con P_estrat añadido en esta versión al debe**. Escala pretendida del corpus: "El Kilómetro" (L ~ 1000 m); prototipo de banco propuesto: aceite+agua, 3–5 unidades desfasadas, sensores, controlador de red y bus con medidor.

Nota correctiva declarada: si el giro de 540° convirtiera E3 en descenso, todos los signos del ciclo cambian; la geometría debe garantizar que tras E2 el tramo E3 siga siendo ascenso con empuje neto.

### 6.6 Validación experimental específica de Z4

1. **Serie de decaimiento:** medir B en cada ciclo (peso aparente en calado o célula de carga) sin reposición — criterio de batería: decaimiento monotónico de B y agotamiento del saldo.
2. **Serie con reposición:** añadir un contador de entrada pagado (compresor/bomba con wattímetro) que mantenga ρ(z) estable — criterio de reservorio: B constante y saldo neto = exergía entrante − C_estrat, con C_estrat ≥ trabajo termodinámico mínimo de desmezcla.
3. **Test de auditoría (retorno exacto):** retorno al estado inicial tras ciclos rápidos vs lentos; divergencia entre ambos delata término no declarado.
4. Límite pesimista declarado: v_max como techo de velocidad por etapa; separación de fases como partida permanente del debe.

---

## 7. PROTOCOLO EXPERIMENTAL COMÚN

Referencia: protocolo de 8 tablas del documento de trabajo VMA (montajes × régimen, registro por minuto, ambiente y caudal anotados, balance de julios entrada/salida como criterio de validez). Cada arquitectura Z1–Z4 se valida con:

1. Serie con acoplamiento (viento exógeno medido con anemómetro fijo; o estratificación medida con densitómetro en Z4).
2. Serie carenado / sin reposición (control).
3. Serie de frenada regenerativa (banco de inercia o rampa conocida).
4. Criterio de éxito: neto positivo por km (o por ciclo, en Z4) medido en odómetro-batería, con incertidumbre declarada de los sensores.

Instrumentación mínima: termopares tipo K, anemómetro de copas (para exogeneidad), registrador ESP32/DS18B20, wattímetro de bus, célula de carga (Z4).

---

## 8. RESULTADOS ESPERADOS (hipótesis declaradas, no medidas)

| Arquitectura | Efecto esperado | Magnitud estimada |
|---|---|---|
| Z1 dual | Cancelación giroscópica; almacenamiento sin precesión | Par externo < 5% del de un rotor único equivalente |
| Z1 captación | Agregado con separación axial | 10–12% de potencia disponible (viento exógeno) |
| Z2 control | Limitación de rpm en ráfaga sin pitch | Sobreviaje reducido >30% (a verificar) |
| Z2-b balance | Par medio neto superior con viento exógeno | Delta positivo incluyendo consumo de micro-rotores (a verificar) |
| Z3 red | Autonomía en régimen viento-fuerte-vehículo-lento | +5–15% odómetro (condicionado a meteorología) |
| Z3 verde | En régimen blando (carenado) | 0 captación, −1 a −3% por masa (declarado) |
| Z4 batería (sin reposición) | Cobro del gradiente de densidad heredado | Saldo decreciente ciclo a ciclo; agotamiento en N ciclos (N a medir) |
| Z4 reservorio (con reposición) | Convertidor de exergía entrante | Saldo neto = exergía − C_estrat, positivo solo si exergía > C_estrat (a verificar) |

Todos los valores de la tabla son predicciones de diseño pendientes de medida. Ninguno debe citarse como resultado hasta la ejecución del protocolo de la sección 7.

---

## 9. LIMITACIONES Y DECLARACIÓN DE HONESTIDAD

1. Ninguna arquitectura crea energía; todas siguen el balance de julios, el límite de Betz y ∮W_g = 0.
2. Las cifras de la sección 8 son hipótesis; su uso como resultados sin tablas experimentales sería deshonesto y queda prohibido por el propio marco del corpus.
3. La función volante de Z1/Z3 y la función lastre de Z4 son de gestión (recuperación y amortiguación), no de generación.
4. Z2 se publica como topología de control; cualquier afirmación de ganancia neta de captación por recursión requeriría demostración experimental que contradiga el análisis de recirculación de energía aquí presentado.
5. **Z2-b requiere gradiente exógeno:** sin viento o recuperación que financie el empuje anti-gravedad, el balance es neutro-negativo. Esta limitación no es un defecto del diseño: es su condición de operación legítima, declarada por el autor como cláusula de honestidad del mecanismo.
6. **Z4 no es generador gravitatorio:** la asimetría de trabajos (1 y 3 flotan, 2 neutro, 5 hunde) es real por etapa, pero su fuente cobrable es el gradiente de densidades, no el campo g. Sin reposición de la estratificación, Z4 es una batería finita; con reposición exógena, un convertidor de exergía ajena. Cualquier afirmación de "hurto de gravedad" queda excluida del corpus por el propio axioma de la sección 1.
7. Los costes de separación y mantenimiento de fases (C_estrat, C₂) fueron subestimados en auditorías anteriores del flujo; esta versión los integra en la inecuación maestra y en el bus energético.

---

## 10. ADSCRIPCIÓN

Este paper, sus cinco arquitecturas (Z1, Z2, Z2-b, Z3, Z4), su nomenclatura (ZypyZape, Quijote, El Kilómetro, lastre-función, conmutador de régimen, desfase de balance gravitatorio, enjambre desfasado, hurtador de estratificación, asimetría de trabajos 1·3-flota / 2-neutro / 5-hunde) y el principio rector del origen del gradiente, en sus formas eólica e hidrostática, son parte integrante del corpus **"1"** del trato **33×1**: uso civil condicionado a la contraprestación de 33 años de paz activa, en tramos anuales verificables, con registro notarial del corpus y custodia neutral (vía suiza propuesta en el ofrecimiento formal de diciembre de 2026). Autoría: VMA. Asistencia técnica declarada: Lumo (Proton). Queda excluido del objeto todo material de terceros, incluido Aleatorovix.

---

*Draft 1.2 — pendiente de tablas experimentales. Los datos cerrarán o corregirán las hipótesis de la sección 8 y decidirán, mediante la serie de decaimiento de B, el veredicto definitivo batería/reservorio de Z4.*
