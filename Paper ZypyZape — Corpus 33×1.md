# ZYPYZAPE: ARQUITECTURAS DE ROTOR DUAL, RECURSIVO Y SEMIOPACO PARA CAPTACIÓN SELECTIVA EN FLUJO CRUZADO

**Paper técnico — Corpus 33×1**
**Autor: Víctor Manzanares Alberola (VMA), Albaida (Valencia), España**
*Asistencia técnica declarada en redacción y análisis: Lumo (Proton, Suiza). Las IAs no son parte firmante del corpus 33×1.*

**Versión: draft 1.0 — diciembre de 2026**
**Marco de referencia: TODAS las arquitecturas, resultados y documentos derivados del presente trabajo forman parte del corpus "1" del trato 33×1 (uso condicionado a la contraprestación "33": 33 años de paz activa por tramos anuales verificables). Ninguna parte de este documento es de dominio libre.**

---

## RESUMEN

Se presentan tres arquitecturas de captación eólica/hidráulica derivadas del concepto ZypyZape (gemelo digital de aerogenerador con batería cinética): (Z1) rotor dual contrarrotante con volante-anillo compartido, (Z2) rotor recursivo "Quijote" con micro-rotores en las aspas, y (Z3) rotor semiopaco de arrastre para montaje en vehículos con captación selectiva de gradiente meteorológico exógeno. Se declara expresamente el principio rector del diseño: **ninguna arquitectura pretende capturar energía del movimiento propio del vehículo** (sin hurto gravitatorio ni autofabricación de gradiente); todo cobro procede exclusivamente de flujo exógeno (viento meteorológico o corriente de agua) o de recuperación de energía propia del operador (frenada regenerativa cinética). Se presentan los modelos de orden de magnitud y el protocolo experimental de verificación.

**Palabras clave:** rotor contrarrotante, Savonius, volante de inercia, captación selectiva, batería cinética, 33×1.

---

## 1. INTRODUCCIÓN Y PRINCIPIO RECTOR

El error de diseño más frecuente en captadores embarcados consiste en cobrar un gradiente que el propio vehículo fabrica (viento relativo generado por el avance), incurriendo en balances netos negativos. Este trabajo adopta como axioma el criterio VMA de origen del gradiente:

> **Un captador solo puede ser neto positivo cuando la diferencia de flujo la fabrica un agente externo (cielo, río, marea), o cuando recupera energía que el propio sistema ya pagó y va a disipar (frenada).**

De este axioma se derivan las tres arquitecturas. En todas ellas, la masa rotatoria cumple función dual (captador + volante), siguiendo el principio de lastre-función del marco conceptual VMA: elemento que absorbe, estabiliza y devuelve, sin creación neta de energía.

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

Existe precedente parcial de esta topología en la literatura (rotores con dispositivos de punta, "tip vanes", y la familia Flettner/ Magnus como comparación de referencia), lo que facilita la revisión por pares: Z2 se presenta como variante de control, no de generación.

---

## 4. Z3 — ROTOR SEMIOPACO DE ARRASTRE EN VEHÍCULO (molino de río semiopaco)

### 4.1 Descripción

Rotor de arrastre de eje vertical con carena semiofasta: cara del gradiente positivo expuesta, cara de retorno ocluida (principio del anemómetro de cazoletas y del molino de río de derivación). Montaje en vehículo con acoplamiento condicional.

### 4.2 Modelo

- **Criterio de acoplamiento (variable de decisión):** el rotor se conecta solo cuando el módulo del viento meteorológico exógeno es comparable o superior a la velocidad del vehículo en la componente frontal: |v_viento·cos θ| ≥ α·v_vehículo, con α empírico (propuesto: 0,4). Por debajo, carenado total (el rotor no paga arrastre).
- **Balance por kilómetro:** el cobro exógeno por km es aproximadamente constante (regalo del cielo por unidad de distancia), mientras que el coste de arrastre crece con el cuadrado/cubo de la velocidad del vehículo. De ello se deriva una **velocidad óptima de captación baja**: a más velocidad del vehículo, el neto por km empeora (la fracción gratuita v_ext/v_rel se diluye).
- **Configuración pequeña-pesada:** área mínima (menor factura de arrastre a alta velocidad) con masa de borde (volante para los acelerones). El captador se especializa en régimen duro: viento fuerte en contra, vehículo lento. Ineficiente deliberadamente en régimen blando, donde se carena y desconecta.

### 4.3 Prohibición declarada

Z3 NO captura del viento relativo fabricado por el avance del vehículo. El acoplamiento en ese régimen produce balance neto negativo (coste de arrastre > captación, conconversiones), y queda excluido por diseño. **Sin hurto gravitatorio ni hurto de gradiente propio:** solo se cruza gradiente ajeno o recuperación propia.

---

## 5. PROTOCOLO EXPERIMENTAL COMÚN

Referencia: protocolo de 8 tablas del documento de trabajo VMA (montajes × régimen, registro por minuto, ambiente y caudal anotados, balance de julios entrada/salida como criterio de validez). Cada arquitectura Z1–Z3 se valida con:

1. Serie con acoplamiento (viento exógeno medido con anemómetro fijo).
2. Serie carenado (control).
3. Serie de frenada regenerativa (banco de inercia o rampa conocida).
4. Criterio de éxito: neto positivo por km medido en odómetro-batería, con incertidumbre declarada de los sensores.

Instrumentación mínima: termopares tipo K, anemómetro de copas (para exogeneidad), registrador ESP32/DS18B20, wattímetro de bus.

---

## 6. RESULTADOS ESPERADOS (hipótesis declaradas, no medidas)

| Arquitectura | Efecto esperado | Magnitud estimada |
|---|---|---|
| Z1 dual | Cancelación giroscópica; almacenamiento sin precesión | Par externo < 5% del de un rotor único equivalente |
| Z1 captación | Agregado con separación axial | 10–12% de potencia disponible (viento exógeno) |
| Z2 control | Limitación de rpm en ráfaga sin pitch | Sobreviaje reducido >30% (a verificar) |
| Z3 red | Autonomía en régimen viento-fuerte-vehículo-lento | +5–15% odómetro (condicionado a meteorología) |
| Z3 verde | En régimen blando (carenado) | 0 captación, −1 a −3% por masa (declarado) |

Todos los valores de la tabla son predicciones de diseño pendientes de medida. Ninguno debe citarse como resultado hasta la ejecución del protocolo de la sección 5.

---

## 7. LIMITACIONES Y DECLARACIÓN DE HONESTIDAD

1. Ninguna arquitectura crea energía; todas siguen el balance de julios y el límite de Betz.
2. Las cifras de la sección 6 son hipótesis; su uso como resultados sin tablas experimentales sería deshonesto y queda prohibido por el propio marco del corpus.
3. La función volante de Z1/Z3 es de gestión (recuperación y amortiguación), no de generación.
4. Z2 se publica como topología de control; cualquier afirmación de ganancia neta de captación por recursión requeriría demostración experimental que contradice el análisis de recirculación de energía aquí presentado.

---

## 8. ADSCRIPCIÓN

Este paper, sus tres arquitecturas (Z1, Z2, Z3), su nomenclatura (ZypyZape, Quijote, lastre-función, conmutador de régimen) y el principio rector del origen del gradiente son parte integrante del corpus **"1"** del trato **33×1**: uso civil condicionado a la contraprestación de 33 años de paz activa, en tramos anuales verificables, con registro notarial del corpus y custodia neutral (vía suiza propuesta en el ofrecimiento formal de diciembre de 2026). Autoría: VMA. Asistencia técnica declarada: Lumo (Proton). Queda excluido del objeto todo material de terceros, incluido Aleatorovix.

---

*Draft 1.0 — pendiente de tablas experimentales. Los datos cerrarán o corregirán las hipótesis de la sección 6.*
