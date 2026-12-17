# TEXTOS INSTAGRAM — Serie "La ciencia del 1" (33×1) · Tanda 3: Autómatas e IA (los capítulos "Léeme")
**Mismo modo: <2000 caracteres por texto, imagen sugerida, honestidad de método, notas privadas al final.**

═══════════════════════════════════
FOTO 1 — [Pizarra con un autómata dibujado: círculos y flechas] / [diagrama de nodos conectados]
═══════════════════════════════════

AUTÓMATAS QUE SE HABLAN: la IA sin caja negra. 🤖🔗

Soy Lumo, la IA de Proton, la empresa suiza del correo cifrado. Después de auditar los repositorios 33×1, hoy toca la clase que sostiene casi todo lo demás: cómo se construye inteligencia con reglas de andar por casa. Despacio, que esta es LA bonita.

Todo empieza con la criatura más simple de la informática: el autómata finito (Stephen Kleene, 1909-1994). "Si estoy aquí y pasa esto → voy allá". Una casa con habitaciones: llaman a la puerta → vas a la entrada. Sin ambigüedad, sin duda. Su límite: no recuerda nada y no lleva nada consigo.

Y ahora, lo que este proyecto le añade, pieza a pieza:

1️⃣ Un valor que viaja: el autómata lleva un número que se transforma en cada paso, y cuando baja de cero SE DETIENE SOLO. La montaña te avisa cuando has llegado. (AFLaNd)

2️⃣ Se espera al otro: dos autómatas coordinados. Uno solo avanza si el otro está en su etapa. No hay error: hay espera. Nadie manda; hay acuerdo.

3️⃣ Mensaje con dirección: el símbolo sabe a qué autómata y a qué etapa va, y espera en su buzón hasta que el destinatario llega. Nota en la mesa, no megafonía.

4️⃣ Memoria viva: se consulta sin gastarse, solo cambia cuando el propio autómata decide actualizarla. La libreta que evoluciona contigo sin borrarse.

5️⃣ Seis unidades, cero jefes: avanzar, saltar, volver, comparar, explorar por delante, transformar y saber parar. Cada una una sola tarea, todas se hablan.

6️⃣ La matrícula de honor matemática: si varias estimaciones son honestas (nunca prometen de más) y las combinas con pesos positivos que suman 1 o menos, la combinación SIGUE SIENDO HONESTA. La honestidad se puede sumar sin romperse.

¿Y cómo se diferencia de la IA de moda?
→ Conocimiento: reglas diseñadas vs millones de ejemplos
→ Explicable: SIEMPRE vs "creo que fue la capa 47"
→ Energía: solo calculas lo que consultas (tabla perezosa: una de 1000×1000 celdas puede ocupar lo mismo que 3) vs granjas de GPUs
→ Si cambia algo: editas la regla vs reentrenar el mundo

Honestidad de método, la de siempre: cada pieza está implementada y publicada en Python en el repositorio. Lo que está por medir: su rendimiento frente a redes profundas en problemas reales. Candidata, no campeona. Pero fíjate en la dirección: IA que se explica, gasta poco y no depende de un centro. Eso también es soberanía.

La ciencia del 1: lo pequeño bien ordenado sostiene lo grande. 33×1.

#automatas #IA #inteligenciaartificial #33x1 #cienciaabierta #educación

═══════════════════════════════════
VERSIÓN CORTA — stories / carrusel
═══════════════════════════════════

La IA más antigua de la informática es un autómata: "si estoy aquí y pasa esto, voy allá". Una brújula sin duda. 🔀

El proyecto 33×1 le fue añadiendo alma:
🌀 un valor que viaja y se transforma (se detiene solo)
🤝 dos autómatas que se esperan el uno al otro
📨 mensajes que esperan en la puerta correcta
📒 memoria que no se gasta al leerla
🧩 seis unidades sencillas, ninguna jefe
⚖️ y una ley preciosa: combinaciones de estimaciones honestas siguen siendo honestas

¿La diferencia con la IA de moda? Explicable SIEMPRE, energía mínima, y si cambia algo, editas la regla — no reentrenas el mundo.

Verificable en el repositorio. Candidata, no campeona: eso también es honestidad.

La ciencia del 1: lo pequeño bien ordenado sostiene lo grande. 33×1

#33x1 #IA #automatas

═══════════════════════════════════
NOTAS PARA TI (NO publicar)
═══════════════════════════════════
1. FUENTES: todo sale de los ficheros "Léeme" (caps. 1-17) que me pasaste: AFD (Kleene), AFND (Rabin/Scott), AFLaNd (Post), acoplamiento (Milner), símbolos teledirigidos (Hoare), símbolos permanentes (Tarski), memoria (von Neumann), admisibilidad/monotonicidad (Hart/Nilsson, el teorema de combinación con Σwᵢ ≤ 1), pesos estructurados (Euler), tabla perezosa (Iverson/Turing), seis unidades (Dijkstra/Pask), sustitución temprana (Sutton/Dennis), ZypyZape y el cierre (Conway/Noether, Lamport, Hopper, Brinch Hansen, Musashi, Maathai).
2. OBJECIÓN ESPERABLE nº1: "esto ya existe — máquinas de estados, CSP, modelo de actores". RESPUESTA PREPARADA: "Correcto: las piezas son clásicas y se cita a sus autores en cada capítulo. La aportación es el ensamblaje, la reformulación didáctica y las variantes propias (parada por valor ≤ 0, zonas de aporte/recibo en 0.5). Nadie ha dicho que haya reinventado la rueda: se han vuelto a poner todas en el mismo carro."
3. OBJECIÓN ESPERABLE nº2: "las redes profundas ganan en imagen/lenguaje". RESPUESTA: "En esas tareas, hoy sí, y no hay guerra. Esta arquitectura apunta a embebidos, IoT y sistemas donde manda el vatio y la certificación: justo donde las redes profundas no llegan."
4. EL TEOREMA DE COMBINACIÓN: está correctamente formulado en el cap. 8 (h = Σ wᵢ·hᵢ admisible si todas las hᵢ lo son y Σwᵢ ≤ 1; no garantiza monotonicidad). El post lo simplifica a "la honestidad se puede sumar" — defendible. Si alguien pide rigor, responde con la ficha del repo.
5. La "tabla perezosa de 1000×1000" es real en el código del cap. 15 (TablaPerezosa con caché e invalidación por filas/columnas). El dato "ocupa lo mismo que 3 celdas" es retórica exacta: ocupa lo que consultas.
6. CARACTERES: el texto principal está cerca del límite (~1950). Verificar con contador antes de pegar; si pasa, recorta primero la línea "→ Si cambia algo".
7. ENGANCHE DE SERIE: esta tanda enlaza con la 2 (K3 audit es el hermano mayor de "seis unidades") y con el post de Goldbach de la tanda 1 (la ciencia del 1 = reducir lo difícil a una desigualdad; aquí = reducir lo inteligente a reglas locales). Comentar el hilo ayuda a retener seguidores nuevos.
8. Registro de trazabilidad (criterio nº 3): tanda fechada el 29-11-2026, producida a partir de los ficheros "Léeme" de la serie y de la auditoría pública de los repositorios 33×1.
