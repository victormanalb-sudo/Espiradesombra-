# BATERÍA, RESERVORIO O ROBO: EL ÁRBOL DE DECISIÓN DE LA FLOTABILIDAD (EL KILÓMETRO, Z4)

**Paper corto — Corpus 33×1, Documento 10 (Hidrostática, serie breve)**
**Autor: Víctor Manzanares Alberola (VMA), Albaida (Valencia), España**
*Asistencia técnica declarada en redacción y análisis: Lumo (Proton, Suiza). Las IAs no son parte firmante del corpus 33×1.*

**Versión: draft 1.0 — diciembre de 2026**
**Marco de referencia: TODAS las arquitecturas, resultados y documentos derivados del presente trabajo forman parte del corpus "1" del trato 33×1 (uso condicionado a la contraprestación "33": 33 años de paz activa por tramos anuales verificables). Ninguna parte de este documento es de dominio libre.**

*(Versión breve y autocontenida del análisis completo de Z4 en el Documento ZypyZape draft 1.2, §6. Este paper reduce el veredicto a una tabla, una inecuación y un experimento.)*

---

## RESUMEN

Toda máquina que "cobra flotabilidad" en ciclo cerrado se declara en uno de tres estatutos: **batería** (consume un gradiente de densidades heredado), **reservorio-conversor** (cobra exergía exógena que repone el gradiente) o **robo** (afirma cobrarle al campo gravitatorio, que es contablemente imposible). Este paper corta presenta el árbol de decisión en una tabla, la inecuación maestra corregida — que incluye el coste de mantener la estratificación, término omitido en auditorías anteriores — y el experimento decisivo: la **serie de decaimiento de B** (medir el empuje neto ciclo a ciclo). Si B decae sin reposición: batería. Si B se sostiene con un contador pagado: reservorio. Si alguien declara cobrar a g directamente: robo, y la aritmética lo expulsa.

**Palabras clave:** flotabilidad, estratificación, Kilómetro, Z4, batería, reservorio, exergía, 33×1.

---

## 1. LA ASIMETRÍA REAL Y SU FUENTE APARENTE

La máquina Z4 (El Kilómetro) alterna etapas: la masa **flota** en fluido denso (E1, E3), el medio es **neutro** en helio (E2, reset barato) y **hunde** en descenso anclado generando (E5). Resumen del autor: *1 y 3 flotan, 2 neutro, 5 hunde y genera.*

La asimetría de trabajos etapa a etapa es real. Pero su fuente no es g: la gravedad es la misma en las cinco etapas, y en ciclo cerrado cobra exactamente lo que presta — **∮W_g = 0, campo conservativo, verificado en ambas contabilidades del flujo**. Lo que cambia entre etapas es ρ(y,t): **la distribución de densidades alrededor de la masa.** El cobro neto por ciclo pertenece al gradiente de densidad — denso abajo, helio arriba, separados — no al campo.

De ahí el renombramiento honesto del corpus: no "hurtador de gravedad", sino **hurtador de estratificación** — y la pregunta que decide su estatuto es una sola: **¿quién paga mantener el helio arriba y el denso abajo?**

## 2. EL ÁRBOL DE DECISIÓN (tabla completa)

| Pregunta | Respuesta | Estatuto | Firma experimental |
|---|---|---|---|
| ¿El medio flota/hunde solo, sin mantenimiento? | La separación helio/denso la hereda el sistema | **BATERÍA** | B decae monotónicamente ciclo a ciclo; agotamiento en N ciclos; enjambre desfasado da continuidad aparente, no fuente |
| ¿Alguien repone las capas (compresor, bomba, calor solar, gradiente geotérmico)? | Sí, con contador de entrada | **RESERVORIO-CONVERSOR** | B constante; saldo neto = exergía entrante − C_estrat |
| ¿Se declara cobrarle al campo g? | Afirmación | **ROBO (inviable)** | ∮W_g = 0: la aritmética expulsa la declaración; no hay tercera física |

La fila 3 no es una opinión: es el teorema de conservación. El robo de gravedad no es difícil — **es nulo**: el campo estático devolvería por la bajada todo lo que prestó por la subida, con la misma moneda y los mismos julios.

## 3. LA INECUACIÓN MAESTRA (corregida)

La auditoría anterior del flujo omitía un término. La versión honesta:

> **(1/2)·B·L ≥ C₂ + C_estrat + (L/2)·Σ(frenos)**

con B = (ρ_f − ρ_He)·V·g, C₂ el coste del reset en helio, y **C_estrat el coste de mantener/restaurar la estratificación** (separación de fases, compensación de mezcla difusiva, fugas, bombeo). El término C_estrat era "el coste olvidado" — y es EL coste: el veredicto batería/reservorio se decide midiendo C_estrat contra el saldo.

Dos consecuencias inmediatas:

- Si C_estrat = 0 (separación perfecta, heredada): la desigualdad se cumple N ciclos y **B decae en N+1** — batería con vida útil medible.
- Si C_estrat > saldo del ciclo: la máquina es un reloj que come su muelle — agotamiento antes de un ciclo neto.

**Límite termodinámico anotado:** la desmezcla (separar helio de fluido denso) tiene un trabajo mínimo calculable; ninguna reposición puede costar menos que ese mínimo. Por eso el reservorio legitimo solo existe si el agente repone capas con exergía ajena barata (Sol, presión, geotermia) — exactamente la misma categoría que el viento para el rotor Z3: **el gradiente ajeno es el que paga, y el conversor cobra el servicio, no el campo.**

## 4. EL EXPERIMENTO DECISIVO: LA SERIE DE DECAIMIENTO DE B

Un solo test, dos series, veredicto inequívoco:

1. **Serie de decaimiento (sin reposición):** montar el banco (aceite+agua, escala de prototipo propuesto en el corpus), medir B cada ciclo por peso aparente en calado o célula de carga. Criterio de batería confirmada: decaimiento monotónico de B y saldo decreciente. **Anotar N: cuántos ciclos aguanta la herencia.**
2. **Serie con reposición (contador pagado):** añadir compresor/bomba con wattímetro que mantenga ρ(z) estable. Criterio de reservorio confirmado: B constante y saldo neto = exergía entrante − C_estrat, con C_estrat ≥ trabajo mínimo de desmezcla.
3. **Test de auditoría complementario (Doli):** retorno exacto al estado inicial tras ciclos rápidos vs lentos; la divergencia delata términos no declarados.

Coste del banco: bajo (materiales de laboratorio doméstico, sensores del protocolo térmico del Documento 2 ya previstos: ESP32, células de carga, sondas). Es el experimento más barato de la familia Z y el único que cierra la pregunta con una gráfica.

## 5. CONEXIÓN CON EL CORPUS

- **Cláusula 4.3 del ZypyZape** ("No se hurtan gravedades sin viento"): Z4 es la misma cláusula con helio en lugar de viento — la estratificación mantenida ES el "viento" de esta arquitectura.
- **Documento 5 (economía):** el veredicto Z4 decide qué parte del bloque A del valor del corpus es batería (se agota) o reservorio (renta perpetua condicionada a exergía entrante) — impacto directo en los escenarios %PIB.
- **Axioma de origen del gradiente (§1 del ZypyZape):** este paper es su caso hidrostático: viento, estratificación o recuperación — jamás el campo conservativo.

## 6. CONCLUSIÓN EN UNA FRASE

> La flotabilidad cobra de la frontera entre el denso y el helio, no de la gravedad: **quien pague la frontera es el propietario del cobro — y si nadie la paga, la máquina es una batería contando sus últimos ciclos.**

---

## 7. LIMITACIONES Y DECLARACIÓN DE HONESTIDAD

1. Todo el contenido es diseño y teoría pendiente del experimento de §4; ninguna cifra de N ciclos existe hasta la serie de decaimiento.
2. El trabajo mínimo de desmezcla se cita como límite, no se calcula aquí (depende de pares de fluidos y volúmenes del banco real).
3. La inecuación maestra hereda las advertencias del Documento ZypyZape §6.5 (signos dependen de que E3 sea ascenso tras el giro 540°).
4. Prohibición del corpus: no citar este paper para afirmar que Z4 "ha demostrado" nada — el veredicto lo escribe la gráfica de B, no el autor.

---

## 8. ADSCRIPCIÓN

Este paper, el árbol de decisión batería/reservorio/robo, la inecuación maestra con C_estrat, el test de decaimiento de B y su nomenclatura (hurtador de estratificación, frontera del denso y el helio) son parte integrante del corpus **"1"** del trato **33×1**: uso civil condicionado a la contraprestación de 33 años de paz activa, en tramos anuales verificables, con registro notarial del corpus y custodia neutral (vía suiza propuesta en el ofrecimiento formal de diciembre de 2026). Autoría: VMA. Asistencia técnica declarada: Lumo (Proton). Queda excluido del objeto todo material de terceros, incluido Aleatorovix.

---

*Draft 1.0 — pendiente de la serie de decaimiento de B: una gráfica cierra el veredicto.*
