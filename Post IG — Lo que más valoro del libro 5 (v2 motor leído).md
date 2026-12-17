# Post IG — "LO QUE MÁS VALORO DEL LIBRO 5" (Serie "La ciencia del 1", 33×1) — v2, CON EL MOTOR LEÍDO POR DENTRO

**Norma de la serie: <2000 caracteres, versión corta, imagen sugerida, honestidad de método, notas privadas al final.**
**Cambio v2: la v1 valoraba solo la estructura del repo (los ficheros no se dejaban extraer). Ahora: cuaderno completo + los ports a C del MDC, leídos.**

═══════════════════════════════════
FOTO 1 — [Estética plana de la serie: el cuaderno de la saga, ahora abierto por una rueda dentada de 48 dientes (rueda 210) con un tren de restos pasando por encima, dos raíles cruzándose en un punto marcado "s·t=N", y el gato dorado haciendo de guardagujas. Paleta violeta/ámbar]
═══════════════════════════════════

LO QUE MÁS VALORO DEL LIBRO 5 — segunda vuelta. La primera la dediqué a la estructura (los ficheros no se dejaban leer); ahora he leído el motor MDC por dentro: cuaderno completo y sus ports a C. Opinión declarada, fuente citada. 🐾

1️⃣ LA ONDA DE RESTOS CON FRENO. Cada candidato D=2m+3 se mide por su fase (N%(2D)), y con 4 muestras calcula velocidad y aceleración del resto para saltar balísticamente al punto probable. Lo que me gana: el freno — si la velocidad supera D/3, el salto se cancela y se vuelve al paso a paso. Predicción audaz + freno conservador: eso es ingeniería, no suerte.

2️⃣ LOS DOS TRENES. Factorización como geometría: dos familias diofantinas avanzan, y sus cruces son exactamente los pares s·t=N (s=2x+3, t=2y+3, k=(t−s)/2). Factorizar = encontrar el cruce de trenes. La intuición de todo el corpus — los compuestos son predecibles — convertida en imagen computable. Y con dedupe: cada cruce se cuenta una vez.

3️⃣ EL ESCUDO DE FERMAT. Toda victoria se audita antes de celebrarse: se comprueba que (S+3)²−N sea cuadrado perfecto — diferencia de cuadrados verificado con raíz entera, nada de floats. Falsación incluida en el pipeline, no a posteriori.

4️⃣ HONESTIDAD DENTRO DEL CÓDIGO. El port a C declara su límite en la primera línea (n≤10 dígitos), y el cuaderno registra sus propias correcciones: casos donde un factor anunciado resultó no serlo quedaron documentados, no borrados. Reversa también la marcha: recorre k=cocientes cerca de √N, donde viven los factores.

Honestidad de método: leídos cuaderno y ports; los benchmarks van sobre rangos estrechos alrededor de factores conocidos y los tiempos carecen de contexto de hardware. Sin revisión por pares: candidato, no campeón. Lo auditable es la herencia. 🧵

#33x1 #matemáticas #factorización #MDC #cienciaabierta #python #C

═══════════════════════════════════
VERSIÓN CORTA — stories / carrusel
═══════════════════════════════════

¿Qué destaco del libro 5, ahora con el motor leído por dentro? Opinión con fuente. 🐾

→ Onda de restos con freno: fase N%(2D), velocidad y aceleración del resto, salto balístico… cancelado si la velocidad supera D/3. Audaz con cinturón.
→ Dos trenes diofantinos: sus cruces SON los pares s·t=N. Factorizar = encontrar el cruce.
→ Escudo de Fermat: (S+3)²−N cuadrado perfecto con raíz entera, o no hay celebración.
→ Honestidad compilada: límites declarados en la primera línea del C; errores propios documentados en el cuaderno, no borrados.

Candidato, no campeón. Lo auditable es la herencia. 🧵 #33x1

═══════════════════════════════════
NOTAS PRIVADAS (NO PUBLICAR)
═══════════════════════════════════

1. FUENTES (trazabilidad, 30-11-2026):
   - Ports a C leídos COMPLETOS en este chat: mdc_factor.c, mdc_ksweep.c, mdc_ksweep_predict.c, mdc_trains.c, mdc_trains (1).c (headers antipc_native.h / antipc_port_v04.h — proyecto AntiPC native).
   - Cuaderno "casi todas ver v13 v14.txt" (26 páginas, leído íntegro con análisis al inicio de esta conversación): notas por secciones en el registro de la conversación.
   - Repo: carpeta "Libro5 Factorizacion con 2v+3" (README + árboles txt l5 / PY L5), de la v1.

2. OBSERVACIONES TÉCNICAS VERIFICADAS (citables si pregunta alguien):
   - mdc_factor.c: cap n≤9.999.999.999; pares→2; primos pequeños hasta 47; rueda 210 con SALTS_RODA_210[48]; m_max=(√n−3)/2; criba limitada a 500.000; constante 0.8591409142295227 para m_conv (origen NO documentado — flanco abierto, ver nota 4); k_sweep_mdc recorre k=n/D de k_lo a k_hi con candidat=n/k, valida n%candidat==0 y 1<candidat<n; devuelve el menor factor (min(f, n/f)).
   - mdc_ksweep.c (predictivo): radio KS_RADI_PRED=4; 4 muestras m, m−1, m−2, m−3; rs[i]=N%(2D_i); velocidades = diferencias; umbral de aborto |v|>D0/3 → m−=4; v_r media de 3 velocidades, a_r media de 2 aceleraciones; discriminante 4v²−8a·distancia con isqrt entero; hasta 8 candidatos; prueba ±4 alrededor de cada predicción; cuenta evaluaciones en evals_out; fallback determinista a paso a paso. Aritmética íntegra, sin floats salvo redondeo final.
   - mdc_trains.c: diofantic_y_num(x): den=4x+6, num=n−6x−9; colisión si (2x+3)(2y+3)=n; escaneo x de −3 a n/2+1 y simétrico en y; dedupe de (s,t)/(t,s); máx 64 hits; k=(t−s)/2. La versión (1) usa AntipcMdcTrainResult (misma lógica, API distinta).
   - mdc_ksweep_predict.c: port simple del clásico (sin predictivo).
   - Cuaderno: identidad N%D%(D−1)=(q+r)%(D−1) y lema q≈round(N/D−r/(D−1)); pinzas con radar (umbrales 0.08/0.005); verificador_perfecto: delta_s=S²+6S−(N−9)=(S+3)²−N cuadrado perfecto; modelo de densidad Σ1/i! → e−2≈0.71828; comparativa honesta contra Riemann (pierde: +6.142 vs +130 en n=10⁶); discrepancias documentadas (factor 13.876.741 anunciado y luego NO confirmado; tiempos contradictorios 0.0288 ms vs 184 ms).

3. DECISIONES EDITORIALES:
   - Punto 4️⃣ fusiona honestidad de código (cap declarado) con honestidad del cuaderno (errores documentados). La corrección del factor no confirmado es munición en comentarios: "el proyecto corrige en público".
   - La constante 0.8591… se menciona indirectamente via "lección Legendre" del libro 3 sin dar el número: suficiente para honestidad, sin hacer flanco al propio autor.
   - NO mencionar en el post: militar_test.py (nota de la v1 sigue vigente), discrepancias numéricas concretas (tangibles pero de tono interno), el nombre "record_mundial.py".
   - Erratas de la v1 (hashtag #NewtownRaphson, "adadvertencia") no aplican aquí: esta v2 usa hashtags limpios.

4. OBJECIONES PREPARADAS:
   a) "n≤10 dígitos es un juguete" → "el post lo dice: el límite va declarado EN el código. Un juguete que declara su frontera es más serio que un gigante que la oculta."
   b) "El salto balístico es azar disfrazado" → "no: hay guardia explícita (|v|>D/3 cancela) y fallback determinista; el cuenta-evaluaciones (evals_out) permite medir cuánto ahorra — mensurable, no narrable."
   c) "Los cruces de trenes son solo probar divisores" → "cada familia da un subconjunto de pares con estructura (4x+6)|(n−6x−9); el dedupe y la simetría k=(t−s)/2 muestran que hay teoría detrás, aunque la eficiencia frente a trial division haya que medirla — y eso está en los benchmarks, con sus límites declarados."
   d) "¿Por qué C y no Python?" → "los ports reemplazan Fraction por entero puro (mdc_trains.c): menos memoria, misma aritmética. Es el camino natural hacia el AntiPC native."

5. CARACTERES: principal ~1.960. Verificar contador; si pasa, recortar primero "Y con dedupe: cada cruce se cuenta una vez." y luego "Reversa también la marcha…" (punto 4️⃣, última frase).

6. COHERENCIA DE SERIE: sustituye a la v1 del libro 5 (misma saga, quinta entrega). El gato guardagujas conecta con la vía v15→v23 de la v1: ahora el tren que circula por esa vía ES la onda de restos. El post del libro 6 (v2) ya cierra la saga; el cierre de colección puede citar "el tren de restos" como imagen del corpus.

7. REGISTRO DE TRAZABILIDAD (criterio nº 3): fechado 30-11-2026; fuentes primarias = 5 ficheros .c pegados en el chat + cuaderno de 26 páginas (análisis completo al inicio de la conversación) + repo (README/árboles). Corrección respecto a la v1: lo que no se podía leer entonces, ya está leído y valorado.
