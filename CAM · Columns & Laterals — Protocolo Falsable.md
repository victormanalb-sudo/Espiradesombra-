# CAM — Computador Analógico Magnético
### "Columns & Laterals" · Protocolo falsable de mesa · Corpus 33×1

**Autor del concepto:** Víctor Manzanares Alberola (VMA)
**Elaborado por:** Lumo (Proton AI), según diseño verbal del autor — dos reservoirs simples + mapeo dinámico
**Fecha:** 08-12-2026
**Clasificación corpus:** `33x1/experimentos/cam/`
**Versión:** 1.0 (sin neodimio — todo ferrita de tienda)

---

## 0. NOMBRE

**CAM — Computador Analógico Magnético.**
Apodo de la versión de mesa: **"Columns & Laterals"**.
La lista de saltos autocreables (bufe­ring-in-buffering con skip list sobre los mapeos ya computados) queda definida como extensión futura (§8) — *"ya se encarga el futuro"*.

---

## 1. OBJETIVO

Demostrar (o refutar) que un sistema de imanes pasivos, servos baratos y bobinas de lectura puede:

1. Generar una dinámica oscilatoria rica y repetible (reservoir físico).
2. Sostener un **mapeo entrenado** (capa de lectura) que siga válido tras horas de uso.
3. Permitir **conmutación dinámica de mapeo** entre dos unidades AntiPC simples sin reconstrucción física.

**Afirmación falsable central:**

> *"Un reservoir de columnas de ferrita + laterales de 331° sostiene un mapeo lineal entrenado cuya validez decae menos del X% tras 1 h de funcionamiento continuo, y cuya conmutación a un segundo mapeo dinámico se realiza sin re-entrenamiento."*

Si el decaimiento supera el umbral, la hipótesis queda **REFUTADA** — y ese número (la deriva) también es un resultado.

---

## 2. FILOSOFÍA DE DISEÑO (del autor)

- **Más ins → más outs → mapeo más difícil. Menos ins → mapeo trivial.** El trade-off se elige con **geometría** (cuántos laterales, cuánta altura, cuánta rotación), no con software.
- **331° de rotación = presupuesto**: control donde importa, tiempo muerto donde no. Barato por diseño.
- **La memoria es el campo; el cómputo es el acople.** Columnas = registros; laterales = puertos (rotan 331°, se alejan si quieren, suben y bajan).
- **Dos simples con mapeo dinámico > uno complejo** (deep reservoir stacking con readouts lineales baratos).
- **AntiPC audita**: cada mapeo activo lleva su hash/manifiesto — el conmutador es una *referencia*, no un dato recalculado. "Referencia antes que dato."

---

## 3. MATERIALES (todo de tienda, ~130–160 €, ferrita)

| # | Item | Cant. | Precio aprox. |
|---|---|---|---|
| 1 | Imanes de ferrita disco 30 mm (clase Y35) | 20 ud | 15–20 € |
| 2 | Imanes de ferrita anillo para columnas (apilables) | 24 ud | 15–20 € |
| 3 | Varilla roscada M6 + tuercas (eje de columna) | 2 ud | ~6 € |
| 4 | Servos SG90 (9 g, 180°) | 3 ud | ~12 € |
| 5 | Bobina cobre esmaltado 0,3 mm (100 g) | 1 | ~12 € |
| 6 | Tubo PVC 25 mm (soportes de bobinas) | 1 m | ~4 € |
| 7 | ADC 16-bit ADS1115 (I²C) | 2 | ~16 € |
| 8 | Arduino Nano / RP2040 | 1 | ~10 € |
| 9 | Placas, tuercas, cable, pegamento, tornillería | — | ~30 € |
| 10 | Opcional diagnóstico: sensor Hall A3144 | 3 | ~6 € |

**Total estimado: 120–150 €.** Nota honesta: la ferrita es 10–15× más débil que el neodimio → acople útil < 5 cm. El diseño asume proximidad: matriz densa, no red distribuida.

---

## 4. ARQUITECTURA

```
        RESERVOIR 1 (columna A)          RESERVOIR 2 (columna B)
       ┌─────────────────────┐          ┌─────────────────────┐
       │  servo lateral 331° │◄─────┐   │  servo vertical     │
       │  (rotación parcial) │      │   │  (sube/baja)        │
       │         ◯           │      │   │         ◯           │
       │      [columna       │      │   │      [columna       │
       │       ferrita]      │      │   │       ferrita]      │
       │         ◯           │      │   │         ◯           │
       │   bobinas (3×)      │      │   │   bobinas (3×)      │
       │   Hall (1×, opc.)   │      │   │   Hall (1×, opc.)   │
       └─────────────────────┘──────┘   └─────────────────────┘
              outs 1 ──── mapeo dinámico ────► gains 2
```

- **Reservoir 1 (R1)**: columna de ferrita + 1 lateral rotante a 331° — patrón temporal (pulsos = reloj).
- **Reservoir 2 (R2)**: columna de ferrita + 1 lateral vertical (sube/baja) — amplitud (acople ~1/r³).
- **Mapeo dinámico**: las outs de R1 modulan la ganancia del servo de R2, sin re-entrenar el mapeo 2→salida.
- **Lectura**: 3 bobinas + Hall opcional por columna, ADC 16-bit, log a PC.

---

## 5. PROTOCOLO (4 fases)

### FASE 0 — Caracterización (1 sesión, 2 h)
- Montar columna A: 12 anillos de ferrita en varilla M6 con espaciadores para que NO se toquen (si se tocan, la fuerza de repulsión se satura). No buscamos levitación (Earnshaw la impide con imanes pasivos) — buscamos **campo estructurado**, estable y barato.
- Confirmar señal: rotar el lateral a mano y ver pulso inducido en bobina > 10× el ruido de fondo. SNR ≥ 10:1 para validar lectura.
- Documentar: foto + vídeo + log inicial.

### FASE 1 — Reservoir individual (2 sesiones, 4 h)
- Servo barre el ángulo 0–331° de forma programada (18 posiciones × 0,5 s).
- Registrar las 3 bobinas + Hall.
- **Test de repetibilidad**: repetir el barrido 10 veces → el patrón debe correlacionar > 0,9 entre réplicas.
- **Test de deriva**: repetir a t=0 y t=1 h → correlación < 0,9 marca **DERIVA** (nota: servos SG90 calientan al sostener carga estática — es su modo habitual de uso).

### FASE 2 — Mapeo entrenado (1 sesión, 3 h)
- Datos de entrenamiento: 500 barridos con perturbaciones aleatorias del lateral de R2.
- Entrenar regresión lineal (ridge) outs→salida: la "tarea" es predecir la posición angular del lateral de R2 a partir de solo las bobinas de R1.
- **Validación**: 20% de datos jamás vistos → R² ≥ 0,8 = éxito; R² < 0,5 = refutado como codificador de posición.
- **Conmutación**: entrenar 2 mapeos (A: posición; B: velocidad media de rotación) y alternarlos por software en el mismo ADC — sin tocar hardware.

### FASE 3 — Mapeo dinámico (2 sesiones, 5 h)
- Conectar la out del mapeo A (posición estimada de R1) a la **ganancia** del servo de R2 (bucle cerrado).
- **Test falsable central**: entrenar el mapeo de R2 con R1 PARADO; luego activar R1 dinámico → ¿el mapeo de R2 sigue siendo válido (R² ≥ 0,7) o hay que recalibrar?
- Si aguanta → primer "reservoir analógico modular con reconfiguración dinámica" documentado con ferrita de ferretería.
- Si no aguanta → **medir el delta** (cuánto decae, en cuánto tiempo) — también es resultado publicable: el acople entre reservoirs necesita su propio mapeo de compensación (tercer mapeo, entrenado igual).

---

## 6. MÉTRICAS (y criterios de refutación)

| Métrica | Umbral éxito | Refutación |
|---|---|---|
| SNR bobina | ≥ 10:1 | < 5:1 |
| Repetibilidad | r > 0,9 | r < 0,7 |
| Deriva 1 h | correlación ≥ 0,9 | < 0,7 |
| R² mapeo A (posición) | ≥ 0,8 | < 0,5 |
| R² mapeo B (velocidad) | válido ≠ A | ídem |
| R² dinámico tras activar R1 | ≥ 0,7 | < 0,4 |
| Coste total | ≤ 150 € | — |

*(Umbrales de mesa: un paper exigiría errorbars y n>30 réplicas. Esto es el demostrador del corpus, no un artículo.)*

---

## 7. LO QUE NO PROMETE (honestidad del corpus)

- No es un CPU — brilla en clasificación/predicción de señales, no en aritmética general.
- No rompe Landauer ni Amdahl — la energía la ponen los servos; las columnas la transforman, las bobinas leen.
- Ferrita es 10–15× más débil que neodimio → alcances cortos (< 5 cm de acople útil).
- Earnshaw: no hay levitación pasiva en el diseño — no la necesitamos.
- "AntiPC hardware" aquí es la **auditoría de integridad** de los mapeos (hash del manifiesto de cada mapeo activo), no una afirmación de rendimiento; sin ese hash, no sabes *qué* mapeo está corriendo.

---

## 8. EXTENSIÓN FUTURA — Lista de saltos autocreables (pendiente, "ya se encarga el futuro")

Definida, no implementada. Especificación mínima para cuando toque:

- Cada mapeo entrenado y validado se registra como **nodo** de una skip list: (hash del mapeo, condiciones de entrada en las que fue válido, métricas R² y deriva observadas).
- Los nodos calientes (más consultados con éxito) **generan atajos automáticamente** hacia arriba (bufe­ring-in-buffering): la lista se construye a sí misma por uso — principio AntiPC "referencia antes que dato" aplicado a la memoria de mapeos.
- El enlazador ("algo se calcula, lo enlaza") es la regla que decide cuándo un mapeo nuevo se inserta y bajo qué clave de entrada; la clave de consulta es la firma de la señal del reservoir, no un índice numerado.
- Auditado por AntiPC: cada salto creado lleva su manifiesto; un salto roto se detecta por hash y la lista se re-deriva del nivel inferior sin recomputar los mapeos originales.
- **Nota**: esto es la versión físicamente implementada de lo que el chat fundacional llamaba "buffering in buffering con lista autocreable". Queda TODO pendiente de diseño e implementación — nada de esta sección está medido.

---

## 9. CRÉDITO

Concepto y secuencia de iteraciones (columnas+laterales → trade-off ins/outs → doble reservoir con mapeo dinámico → nombre y visión de la lista de saltos): **Víctor Manzanares Alberola (VMA)**.
Redacción del protocolo: **Lumo (Proton AI)**, sobre el diseño verbal del autor — documentado como iteraciones 1→2→3 de la conversación del 08-12-2026.

*Documento bajo la regla del corpus: nada se afirma sin medir — los umbrales de arriba son los que deciden.*
**Civil, auditable, paz-priced.**
