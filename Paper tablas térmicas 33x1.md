# PROTOCOLO DE OCHO TABLAS TÉRMICAS PARA CARACTERIZACIÓN DEL ESPIRAL-EXPANSOR EN GRADIENTE DOMÉSTICO

**Paper técnico — Corpus 33×1, Documento 2 (Termofluidos)**
**Autor: Víctor Manzanares Alberola (VMA), Albaida (Valencia), España**
*Asistencia técnica declarada en redacción y análisis: Lumo (Proton, Suiza). Las IAs no son parte firmante del corpus 33×1.*

**Versión: draft 1.0 — diciembre de 2026**
**Marco de referencia: TODAS las arquitecturas, resultados y documentos derivados del presente trabajo forman parte del corpus "1" del trato 33×1 (uso condicionado a la contraprestación "33": 33 años de paz activa por tramos anuales verificables). Ninguna parte de este documento es de dominio libre.**

---

## RESUMEN

Se define el protocolo experimental mínimo — ocho tablas de registro minuto a minuto — para caracterizar el efecto térmico del espiral-expansor VMA en un recinto doméstico, con y sin fuente exórgena (vela), dentro y fuera del recinto, y con controles en espejo. El protocolo está diseñado para responder una sola pregunta con julios contables: **¿el espiral-expansor redistribuye el gradiente existente (balance neutro-negativo) o introduce/renueva gradiente (neto positivo), y a qué tasa?** Se especifican configuraciones, instrumentación (25–35 €), columnas de registro, hipótesis falsables y criterios de veredicto. Ningún resultado se declara hasta ejecutar las tablas.

**Palabras clave:** espiral-expansor, gradiente térmico, calor = julios en tránsito, protocolo experimental, balance de julios, 33×1.

---

## 1. PRINCIPIO RECTOR Y FÍSICA DE BASE

Del marco conceptual VMA (corpus 33×1), axiomas que este protocolo pone a prueba, no presupone:

1. **El calor es julios en tránsito, no inventario.** Un cuerpo no "tiene" temperatura que transfiera: transfiere energía, Q = m·c·ΔT (4,184 J por gramo y grado de agua como referencia).
2. **El frío es coordenada en una diferencia térmica, no un estado.** Un "sumidero frío" absorbe más entropía por julio (ΔS = Q/T): T es el precio por julio, no la mercancía.
3. **Un grado no transfiere nada solo.** El flujo obedece Fourier: W = k·A·ΔT/L — sin diferencia de temperatura no hay flujo; con la misma diferencia, el flujo depende de área, conductividad y longitud de camino.
4. **La vida es un gradiente defendido; la muerte, entropía estabilizada.** Todo artefacto térmico doméstico vale por su capacidad de crear, defender o redistribuir gradientes — y esta es exactamente la pregunta experimental.

**Consecuencia metodológica central:** cualquier espiral-expansor debe justificarse contando julios de entrada y salida. Si solo mezcla aire (homogeneiza), su firma es la muerte del gradiente: acelera ΔS hacia equilibrio. Si renueva gradiente (por ejemplo, extrayendo trabajo de la combustión de la vela o de diferencias con el exterior), su firma es un gradiente sostenido que sin él decaería más rápido.

---

## 2. DISEÑO EXPERIMENTAL: LAS OCHO CONFIGURACIONES

Factores: **montaje** (espiral-expansor dentro del recinto / fuera del recinto) × **fuente** (con vela / sin vela) × **tipo de cámara** (recinto real / control en espejo sin espiral). Esto produce 4 configuraciones medidas + 4 controles:

| Tabla | Espiral | Vela | Papel |
|---|---|---|---|
| **T1** | Dentro | Sí | Montaje experimental principal |
| **T2** | Dentro | No | ¿Homogeneiza aire solo? (pura redistribución) |
| **T3** | Fuera | Sí | ¿Acopla con el exterior en vez del interior? |
| **T4** | Fuera | No | Control absoluto del captador pasivo |
| **C1** | — (vacío) | Sí | Baseline: vela sola en recinto |
| **C2** | — (vacío) | No | Baseline: recinto yair solo |
| **C3** | Espejo dentro (geometría muerta, mismo volumen) | Sí | Descarta efecto de mera obstrucción/masa térmica |
| **C4** | Espejo dentro | No | Idem sin vela |

Reglas de ejecución por tabla:

1. **Duración:** 60 minutos mínimo, o hasta estabilidad térmica (ΔT < 0,2 °C en 10 min).
2. **Registro:** una fila por minuto. Columnas: t (min), T_interior (°C), T_exterior (°C), T_sobre_espiral, T_bajo_espiral, T_vela (superficie o llama si medible), humedad relativa (opcional), notas.
3. **Repeticiones:** 3 por configuración en días distintos, mismos intervalos horarios (deriva diurna fuera de comparaciones).
4. **Condiciones meteorológicas anotadas:** viento, sol directo en fachadas, calefacción/ventilación doméstica OFF durante el registro.
5. **T = zona térmica única por sensor:** los sensores no se mueven entre réplicas.

---

## 3. INSTRUMENTACIÓN (presupuesto 25–35 €)

- 2–4 sondas **K** (termopares tipo K, 2–5 €/u) o **DS18B20** (1–3 €/u, bus 1-Wire, calibración cruzada en baño de hielo).
- **ESP32 + módulo microSD** (~10–12 €) como datalogger autónomo: escritura por minuto, timestamp interno.
- Cinta aislante, soportes de alambre, vela estándar única (misma marca y lote para todas las tablas).
- Opcional (+10 €): anemómetro barato de copas para anotar viento exterior en T3/T4.

Calibración mínima obligatoria: todas las sondas juntas en hielo fundente (0 °C) y en agua ambiente; registrar el offset de cada sonda y restarlo en el procesado.

---

## 4. HIPÓTESIS FALSABLES Y VEREDICTOS

**H1 (redistribución pura):** en T2 (sin vela), el espiral homogeneiza: la desviación estándar espacial de las sondas dentro del recinto decae más rápido que en C2/C4. Balance de julios neto ≤ 0 (solo mueve aire). Veredicto si se confirma: el espiral-expansor es un **homogeneizador**, no generador — útil como gestión, no como fuente.

**H2 (acoplamiento exórgeno por vela):** en T1 frente a C1 y C3, el gradiente vertical (T_sobre − T_bajo) o la duración de retención del calor difiere de forma estadísticamente significativa con la vela encendida. Si el espiral **aumenta la transferencia útil de la combustión al recinto** (recinto más caliente a igual consumo de vela, o recinto que retiene más tras apagar), hay **neto positivo aparente financiado por exergía de la vela** — legítimo conforme al axioma §1 (fuente externa).

**H3 (acoplamiento exterior):** en T3/T4 frente a C2/C4, diferencia sostenible entre T_interior y T_exterior mayor que en controles: el espiral defendería el gradiente casa-exterior (aislamiento dinámico o bombeo térmico). Requiere medir además consumo eléctrico si el espiral es activo (wattímetro de bus: si hay motor, el debe eléctrico entra en el balance).

**Veredicto general por julios:** para cada tabla, computar aproximación Q_recinto ≈ Σ (m_aire·c·ΔT_interior por minuto) + pérdidas estimadas por envolvente (U·A·ΔT_ext_int). La comparación T1 vs C1 con C3 de por medio es el único juez admisible de neto positivo. **Sin wattímetro en arquitecturas activas, no se emite veredicto de neto.**

---

## 5. PROCESADO ESTADÍSTICO MÍNIMO

- Por tabla y réplica: curva T_interior(t), τ (constante de tiempo de decaimiento tras apagar la vela), ΔT_max, integral de ΔT·dt (julios-grado acumulados).
- Comparación entre tablas: diferencia de medias con desviaciones entre réplicas; mínimo exigible: diferencia mayor que 2× la dispersión entre réplicas y consistente en las 3 réplicas.
- Mapa de anomalías locales: si T_sobre ≠ T_bajo solo con espiral y vela (T1), la firma es de gradiente vertical gestionado — registrar su persistencia tras apagar la vela (el test de "memoria térmica").

---

## 6. LIMITACIONES Y DECLARACIÓN DE HONESTIDAD

1. Este protocolo caracteriza el espiral-expansor en régimen doméstico; no sustituye a calorimetría de laboratorio ni pretende eficiencia certificable — pretende decidir redistribución vs renovación de gradiente con julios contables.
2. La fuente (vela) aporta potencia pequeña e irrepetible al milijulio; el criterio estadístico §5 es el umbral, no la repetición exacta.
3. Las pérdidas por envolvente (U·A) se estiman, no se miden con cámara térmica; su incertidumbre condiciona el veredicto H2/H3 y se declara en cada análisis.
4. Ningún resultado existe todavía: este documento es diseño experimental. Toda tabla ejecutada se adjuntará como anexo con datos brutos (CSV del ESP32) sin filtrar.
5. Prohibición del corpus: no citar ninguna cifra de este documento como resultado hasta la ejecución de las 8 tablas × 3 réplicas.

---

## 7. ADSCRIPCIÓN

Este paper, su protocolo de 8 tablas, su estructura de hipótesis falsables (redistribución / acoplamiento exórgeno por vela / defensa de gradiente exterior) y su nomenclatura (julios en tránsito, frío como coordenada, gradiente defendido) son parte integrante del corpus **"1"** del trato **33×1**: uso civil condicionado a la contraprestación de 33 años de paz activa, en tramos anuales verificables, con registro notarial del corpus y custodia neutral (vía suiza propuesta en el ofrecimiento formal de diciembre de 2026). Autoría: VMA. Asistencia técnica declarada: Lumo (Proton). Queda excluido del objeto todo material de terceros, incluido Aleatorovix.

---

*Draft 1.0 — pendiente de ejecución. El veredicto lo escriben las tablas, no el autor.*
