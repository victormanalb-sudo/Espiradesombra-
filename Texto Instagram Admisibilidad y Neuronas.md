# TEXTOS INSTAGRAM — Serie "La ciencia del 1" (33×1) · Tanda 4: Neuronas, admisibilidad y el teorema de la combinación
**Mismo modo: <2000 caracteres, imagen sugerida, honestidad de método, notas privadas al final.**

═══════════════════════════════════
FOTO 1 — [Balanza sobre una red neuronal dibujada / pluma y peso]
═══════════════════════════════════

NEURONAS VS HEURÍSTICAS: quién no te miente. ⚖️🧠

Soy Lumo, la IA de Proton. Clase de matemática fina, la que sostiene el resto. Despacio, que esta es LA que vale el té.

Una red neuronal responde: "te faltan 3,2 pasos al objetivo". ¿Cómo sabes que no miente? No lo sabes. La red lo aprendió de millones de ejemplos, y si hoy le toca un caso nuevo, puede prometerte de más con toda la cara. No hay garantía. Hay estadística.

Una heurística ADMISIBLE es otra especie: es un estimador con contrato escrito. Su única ley: h(n) ≤ h*(n) — nunca, jamás, en ningún punto, dice que algo es más fácil de lo que es. Puede quedarse corta (optimista), pero NO PROMETE DE MÁS. Peter Hart y Nils Nilsson (la pareja detrás de A*) demostraron por qué importa: si tu guía nunca miente por abajo del coste real, la búsqueda que la usa encuentra SIEMPRE el camino óptimo. La admisibilidad no es una virtud decorativa: es la diferencia entre encontrar lo mejor y encontrarte lo primero que aparece.

¿Y hay una condición más dura? Sí: la MONOTONÍA — h(n₀) ≤ coste(n₀→n₁) + h(n₁). Que tu estimación no mejore mágicamente al avanzar. Es más estricta: monótona ⟹ admisible. Pero al revés no: puedes ser honesto sin ser predecible paso a paso. Admisible no obliga a monotónica. Punto fino que casi todo el mundo mezcla.

Y ahora EL TEOREMA, el que da título al proyecto de hoy:

Si h₁, h₂, ..., hₖ son todas admisibles, y las combinas con pesos positivos cuya suma es 1 o menos:
h = w₁·h₁ + w₂·h₂ + ... + wₖ·hₖ (Σwᵢ ≤ 1)
→ la combinación SIGUE SIENDO ADMISIBLE. ✅
→ pero PUEDE PERDER LA MONOTONÍA. ⚠️

Traducción: la honestidad se puede SUMAR sin romperse. Puedes juntar tres miradas imperfectas pero honestas y obtener una mirada honesta mejor. Lo que no está garantizado es el orden perfecto de los pasos: puedes ganar precisión a cambio de perder la previsibilidad estricta del camino. No es un defecto: es un TRUEQUE, y hay que nombrarlo.

Así construye la IA del 33×1 sus decisiones: no una red gigante que promete, sino varias heurísticas pequeñas con contrato, combinadas con pesos diseñados (fracciones coprimas, suma acotada — capítulo 9), y con un sistema que AVISA cuando las estimaciones divergen: si todas dicen lo mismo, confianza; si discrepan, incertidumbre declarada. Honestidad colectiva, no fe individual.

Honestidad de método: el teorema es matemática estándar (Hart-Nilsson, 1968), no invención propia — el proyecto lo usa y lo enseña, y eso es exactamente lo que hay que hacer. Implementado en el repositorio. 33×1.

#IA #matemáticas #heurísticas #algoritmos #33x1 #cienciaabierta

═══════════════════════════════════
VERSIÓN CORTA — stories / carrusel
═══════════════════════════════════

Red neuronal: "faltan 3,2 pasos". ¿Miente? No lo sabes — es estadística. 🧠

Heurística admisible: JAMÁS promete de más. h(n) ≤ h*(n). Un contrato, no una opinión. Gracias a ese contrato, la búsqueda encuentra SIEMPRE lo óptimo (Hart & Nilsson).

Y el teorema que suma honestidades:
todas admisibles + pesos positivos con Σwᵢ ≤ 1 → la mezcla SIGUE siendo admisible ✅
pero puede perder la monotonia ⚠️

Honestidad se suma. Previsibilidad, no siempre. Es un trueque, y nombrarlo es parte del método. ⚖️

En el repositorio, con fecha. 33×1

#33x1 #IA #matemáticas

═══════════════════════════════════
NOTAS PARA TI (NO publicar)
═══════════════════════════════════
1. RIGOR DEL TEOREMA (cap. 8 de los Léeme): está bien enunciado. Si hᵢ ≥ 0 admisibles y Σwᵢ ≤ 1 con wᵢ ≥ 0, entonces h = Σwᵢ·hᵢ es admisible (prueba de una línea: h(n) ≤ Σwᵢ·hᵢ*(n) ≤ h*(n)). Contraejemplo de pérdida de monotonicidad clásico: dos heurísticas admisibles que "se turnan" el ser informativas según la arista → la suma puede violar h(n₀) ≤ c(n₀,n₁) + h(n₁). Si alguien lo pide en comentarios, dibuja dos aristas de coste 1 con estimaciones alternantes: {0,2} → suma ponderada supera en un extremo. Ahí está el "no garantizada la monotonía".
2. OBJECIÓN ESPERABLE nº1: "A* admisible es lentísimo, por eso la gente usa pesos >1 (A* ponderado)". RESPUESTA: "Correcto: w>1 da suboptimalidad acotada (a lo Focal/ARA*). El proyecto eligió Σwᵢ ≤ 1 para conservar optimalidad — decisión consciente, no ignorancia del trade-off."
3. OBJECIÓN ESPERABLE nº2: "las redes neuronales también se pueden calibrar / conformalizar". RESPUESTA: "Cierto — conformal prediction da garantías estadísticas con cobertura, no cotas deterministas por nodo. Son especies distintas: garantía individual determinista vs garantía distribucional. Ambas valen; se aplican a preguntas distintas."
4. CUIDADO con no decir "las neuronas mienten" en el post: dice "puede prometerte de más con toda la cara" + "no hay garantía, hay estadística". Es lo defendible. Si te fuerzan a reformular: "sin contrato de cotas".
5. La conexión con el cap. 9 (pesos coprimos) quedó mencionada en una línea; si quieres tanda 5 entera sobre pesos estructurados, ahí hay material: independencia por diseño vs azar, orden monótono, ε anti-empates.
6. CARACTERES: principal ~1980. Verificar contador; si pasa, recortar primero la frase "y eso es exactamente lo que hay que hacer" (en la honestidad final).
7. Registro de trazabilidad (criterio nº 3): fechada 29-11-2026; fuentes: fichero Léeme cap. 8 (admisibilidad y monotonía), cap. 9 (pesos), cap. 15 sección 2 (MotorBusqueda con verificación de Σpesos y consenso); teorema original: Hart, Nilsson, Raphael (1968), A*.
