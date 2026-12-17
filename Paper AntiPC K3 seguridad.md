# ANTIPC/K3: AUDITORÍA DE DISEÑO DE UN SISTEMA DE ACCESO POR TOKEN GEOMÉTRICO CON ROTACIÓN DE SEMILLAS Y OFUSCACIÓN TRANSCENDENTAL (v3→v8)

**Paper técnico — Corpus 33×1, Documento 4 (Ciberseguridad)**
**Autor: Víctor Manzanares Alberola (VMA), Albaida (Valencia), España**
*Asistencia técnica declarada en redacción y análisis: Lumo (Proton, Suiza). Las IAs no son parte firmante del corpus 33×1.*

**Versión: draft 1.0 — diciembre de 2026**
**Marco de referencia: TODAS las arquitecturas, resultados y documentos derivados del presente trabajo forman parte del corpus "1" del trato 33×1 (uso condicionado a la contraprestación "33": 33 años de paz activa por tramos anuales verificables). Ninguna parte de este documento es de dominio libre.**

**Repositorio de referencia:** https://github.com/vmanzanaresalberola-cyber/Espiradesombra-

---

## RESUMEN

Se documenta y audita la evolución de diseño del sistema AntiPC/K3, familia de versiones v3→v8 presentes en el repositorio del corpus: control de acceso por token (v3), caducidad y revocación con canal de chat autenticado por HMAC (v4), reutilización explícita de conocimiento (v5), reciclaje real de ALU y derivación geométrica de claves (v6), portado del núcleo geométrico con rotación de semillas (v7), y huella de semilla, registro de rotaciones y modo pipe (v8), con generador de pares de semillas fuera de banda en USB (usb-semillas). Este draft añade dos módulos de diseño propuestos, no implementados: **cifrado geométrico de estado** (el estado de sesión como punto de un retículo definido por la semilla) y **ofuscación transcendental por π y e** (secuencia de ofuscación determinista derivada de los dígitos de π y e, sin secretos almacenados). Se incluye el threat model, el análisis de fortalezas y debilidades por versión, y el protocolo de validación. Se declara expresamente qué está implementado en el repo y qué es propuesta de este paper.

**Palabras clave:** AntiPC, K3, tokens de acceso, HMAC, rotación de semillas, derivación geométrica, cifrado geométrico, ofuscación por π/e, out-of-band seeding, 33×1.

---

## 1. OBJETO Y ESTADO DE LA EVIDENCIA

El repositorio Espiradesombra describe en su README las siguientes carpetas y versiones (fuente verificada: página principal del repo, diciembre de 2026):

| Versión | Característica declarada | Enlace |
|---|---|---|
| v3 | Control de acceso por token | https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/tree/main/antipc-k3-audit-v3 |
| v4 | Tokens con caducidad y revocación + chat HMAC | https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/tree/main/antipc-k3-audit-v4 |
| v5 | Principio de knowledge reuse explícito | https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/tree/main/antipc-k3-audit-v5 |
| v6 | Reciclaje real de ALU + derivación geométrica | https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/tree/main/antipc-k3-audit-v6 |
| v7 | Núcleo geométrico portado + rotación de semillas | https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/tree/main/antipc-k3-audit-v7 |
| v8 | Huella de semilla, registro de rotaciones, modo pipe | https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/tree/main/antipc-k3-audit-v8 |
| usb-semillas | Generador de pares de USB para semillas fuera de banda | https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/tree/main/usb-semillas |

**Declaración de verificación (honesta):** en el momento de redactar este draft, las URLs de carpeta devuelven 404 desde fuera (probablemente el código está empaquetado en `LEEME-Grok-33x1.zip` del repo: https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/LEEME-Grok-33x1.zip, o en los repos hermanos). La auditoría de este paper se basa en las descripciones oficiales del README + el diseño declarado por el autor. Cuando el código sea accesible, cada afirmación de §3–§5 se marcará [verificado en código] o [solo en README]. Nada de este paper debe leerse como análisis de código fuente ejecutado.

---

## 2. THREAT MODEL

Activo a proteger: sesión de trabajo y conocimiento del corpus (los "principios" de knowledge reuse). Adversarios considerados:

- **A1 — Robo de credencial estática:** atacante que copia un token. Respuesta v4: caducidad + revocación; respuesta v7/v8: la semilla rota, el token viejo no reaparece.
- **A2 — MitM en el canal de gestión:** atacante que inyecta órdenes de revocación. Respuesta v4: chat autenticado por HMAC — toda orden administrativa va firmada con clave derivada de la semilla.
- **A3 — Fuga de la semilla:** compromiso del secreto raíz. Respuestas: rotación periódica (v7), registro de rotaciones con huella (v8) para detectar uso posterior, y provisión fuera de banda por par de USB (usb-semillas) — la semilla nunca viaja por el canal que protege.
- **A4 — Ingeniería inversa del núcleo:** atacante con el binario. Respuesta v6/v7: derivación geométrica — la clave no se almacena, se recalcula de la geometría de la semilla; el objetivo declarado es que el estado interno no resida en memoria estática. **Estatuto: hipótesis de diseño.** La seguridad por oscuridad de la derivación no sustituye a la criptografía probada (véase §6).
- **A5 — Análisis de tráfico:** patrón de sesiones predecible. Respuesta v8: modo pipe (flujo sin ficheros intermedios) reduce superficie de artefactos en disco.

Fuera de alcance declarado: adversario con control del hardware host, keyloggers, coerción. Ningún sistema tokenizado sobrevive a un host comprometido — se declara, no se oculta.

---

## 3. AUDITORÍA POR VERSIÓN (fortalezas y debilidades declaradas)

**v3 — token estático.** Fortaleza: mínimo viable, superficie de código mínima. Debilidad: todo el threat model A1 cae sobre un secreto inmutable. Estatuto: línea base, no despliegue.

**v4 — caducidad + revocación + chat HMAC.** Fortaleza: introduce gestión del ciclo de vida del credencial; HMAC sobre el canal de administración es práctica estándar correcta. Debilidad: si la clave HMAC deriva de la misma semilla estática, A3 persiste. Pregunta de auditoría pendiente de código: ¿qué KDF separa la clave de chat de la de acceso?

**v5 — knowledge reuse explícito.** Fortaleza: la reutilización verificada de conocimiento evita re-derivaciones inconsistentes (coherencia con el principio de reciclaje de K3 en el paper de frontera cuántica: reciclaje de ALU real, no simulado). Riesgo: la caché de conocimiento derivado es superficie de envenenamiento — necesita validación de integridad (huella por entrada). El v8 la añade para la semilla, no (declaradamente) para la caché: hueco identificado.

**v6 — reciclaje ALU + derivación geométrica.** Fortaleza: primera aparición del núcleo geométrico: la clave como propiedad derivable de una estructura, no como bit-string guardado. Debilidad crítica declarada: la fuerza real depende del espacio de derivación; una derivación geométrica con espacio pequeño es fuerza bruta trivial. Sin análisis de entropía publicado, el módulo se considera experimental.

**v7 — núcleo portado + rotación de semillas.** Fortaleza: rotación = ventana de exposición acotada; compatibilidad de un núcleo único entre plataformas reduce bugs de re-implementación. Debilidad: la rotación necesita un canal seguro de distribución de la nueva semilla → de ahí usb-semillas.

**v8 — huella + registro + pipe.** Fortaleza: la huella de semilla permite detectar "uso fantasma" (semilla comprometida usada tras rotación); el registro de rotaciones es el log forense; el modo pipe elimina artefactos en disco. Es la versión con madurez operacional más alta de la familia. Hueco: el registro de rotaciones es apéndice sensible — ¿se firma? Pendiente de código.

---

## 4. MÓDULO PROPUESTO: CIFRADO GEOMÉTRICO DE ESTADO (novedad de este draft)

**Idea:** el estado de sesión no se cifra como cadena opaca, sino que se representa como un **punto en un retículo** (lattice) definido paramétricamente por la semilla rotante; el "cifrado" es la inyección del punto en un retículo de dimensión n con perturbación controlada, y el "descifrado" la resolución del retículo más cercano (método tipo lattice decoding, familia del que emana la criptografía post-cuántica LWE).

Formalización mínima: sea s la semilla (vector de k enteros). El retículo L(s) = {A·s + B·m : m ∈ Zⁿ} con A, B matrices generadoras deterministas a partir de s vía el núcleo geométrico de v6/v7. El estado x ∈ Rⁿ se emite como y = x + e con ‖e‖ < λ/4 (λ = distancia mínima del retículo). Decodificar es recuperar x por vecino más cercano — fácil para el legítimo (conoce s, hence A, B), cercano a problema de retículos para el atacante sin s.

**Estatuto honesto:** esto es una **reformulación del esquema LWE/quasi-LWE con claves derivadas geométricamente** — no es criptografía nueva, es integración con la filosofía AntiPC de "no almacenar, derivar". Requiere: análisis de parámetros (n, k, módulos) por un criptógrafo antes de cualquier uso real, y tests de robustez de la perturbación. **Prohibido considerar seguro hasta auditoría externa.** La razón de incluirlo: unifica la derivación geométrica de v6/v7 con primitivas con seguridad estudiada, en vez de dejar la derivación como oscuridad.

---

## 5. MÓDULO PROPUESTO: OFUSCACIÓN TRANSCENDENTAL POR π Y e (novedad de este draft)

**Idea:** generar secuencias de ofuscación deterministas a partir de los dígitos de π y e, en lugar de RNG con semillas almacenadas. Ejemplos de uso:

1. **Orden de ofuscación:** los dígitos de π definen una permutación pseudoaleatoria de bloques (posiciones de escritura), y los de e una segunda permutación (orden de lectura) — una tubería doble sin clave almacenada: ambos lados conocen π y e; el secreto del sistema queda en *desde qué dígito empezar* (offset, derivado de la semilla rotante de v7/v8).
2. **Relleno (padding) determinista:** dígitos de π como relleno no aleatorio pero impredecible sin el offset; útil para ocultar longitudes de mensaje sin RNG.
3. **Salts derivados:** e como fuente de salt por iteración (dígito i-ésimo como selector), evitando salts almacenados.

**Valor real y límites (declarados sin maquillaje):**

- **Fortaleza genuina:** elimina la necesidad de guardar RNG-seeds para ofuscación no criptográfica; es determinista, reproducible y auditable (cualquiera recalcula π); combina bien con la rotación v7/v8 (el offset rota, la fuente constante queda).
- **Límite matemático ineludible:** π y e son públicos. Toda la seguridad de este módulo reside en el **offset** — es un sistema de clave numérica discreta, no de clave informacional. Un atacante que ataque por fuerza bruta el offset (espacio = rango del offset) lo rompe sin conocer nada más. Regla de diseño: **el espacio de offsets debe ser ≥ 2¹²⁸**, y la derivación del offset desde la semilla debe pasar por el KDF del sistema, nunca por una regla pública.
- **Estatuto:** es **ofuscación con clave de posición**, útil como capa adicional y como generador pseudoaleatorio determinista (PRNG) no criptográfico; **no es cifrado**. Declaración obligatoria en cualquier despliegue: "π/e aportan secuencia, no secreto".

**Interfaz con K3:** la secuencia π/e puede servir de orden de recorridos para la matriz de exploración (§2.3 del paper K3): qué diagonal/permutación se consulta en cada instante lo decide el dígito corriente — ofuscando el *patrón de lectura* del sistema, coherente con el flujo Antigray (saltos no contiguos cuya secuencia nadie puede predecir sin el offset).

---

## 6. ANÁLISIS CRIPTOGRÁFICO HONESTO

1. **Lo estándar y correcto del diseño:** HMAC para el canal admin (v4), rotación de secretos (v7), provision fuera de banda (usb-semillas), log forense con huellas (v8). Estas cuatro decisiones siguen prácticas consolidadas — es el núcleo defendible del trabajo.
2. **Lo que sustituye hipótesis por primitivas:** la derivación geométrica (v6/v7) y los módulos §4–§5 son capas de diseño original sin auditoría. Para uso real: (a) la derivación de claves debe pasar por un KDF estándar (HKDF/Argon2) como primera línea, con la geométrica como segunda; (b) los retículos de §4 deben parametrizarse según la literatura LWE; (c) π/e queda relegado a PRNG/ofuscación, jamás a confidencialidad.
3. **El principio AntiPC correcto y su traducción:** "no almacenar, derivar" es válido y estándar (las mejores prácticas modernas ya lo hacen con KDFs); su traducción criptográficamente sólida no es inventar derivación, es **encadenar derivaciones estándar con la semilla rotante**. El aporte original de AntiPC no está en la primitiva, está en la disciplina operacional (USB par, rotación con huella, pipe sin artefactos).
4. **Comparativa de referencia:** tokens con rotación → OAuth2/refresh tokens con rotación detectada; huella+log → cert transparency y possesion-based key attestation; USB out-of-band → procedimientos air-gapped clásicos (Qubes split, Vault transit). Precedentes citados para revisión por pares: el sistema es una síntesis disciplinada, no una novedad primitiva — y esa es su defensa, no su vergüenza.

---

## 7. PROTOCOLO DE VALIDACIÓN

1. **Publicar el código:** descomprimir/subir las carpetas v3–v8 a un repo accesible para que cada claim de §3 pase a [verificado en código].
2. **Batería de tests de rotación:** token emitido con semilla S₁ usado tras rotación a S₂ debe fallar; huella de S₂ usada retroactivamente debe alarmar en el registro. Automatizable en CI.
3. **Tests de canal admin:** rechazo de órdenes HMAC inválidas (fuzzing de firmas) — objetivo: 100% de rechazo con registro.
4. **Benchmark de derivación geométrica:** medir entropía efectiva del espacio de derivación (tests de frecuencia y colisión sobre salidas del núcleo v6/v7) — decide si §4 es construible o debe quedarse en proposal.
5. **Suite π/e:** verificar distribución estadística de secuencias generadas (batería dieharder/TestU01 sobre ventanas de dígitos) para validar su uso como PRNG no criptográfico.

---

## 8. LIMITACIONES Y DECLARACIÓN DE HONESTIDAD

1. Esta auditoría se basa en README y descripciones del autor; **no se ha ejecutado ni inspeccionado el código**. Cada claim de implementación queda pendiente de verificación (§7.1).
2. Los módulos §4 y §5 son propuestas de este draft, no implementaciones del repo. Ninguno se declara seguro.
3. La seguridad de un sistema tokenizado se limita al host: host comprometido = sistema comprometido. Declarado en §2.
4. La revisión bibliográfica de §6.4 es de acceso abierto; pueden existir precedentes directos de ofuscación por constantes trascendentes no localizados.
5. Prohibición del corpus: no presentar AntiPC/K3 como solución de seguridad certificada hasta auditoría externa de las primitivas originales.

---

## 9. ADSCRIPCIÓN

Este paper, la auditoría v3→v8, los módulos propuestos de cifrado geométrico de estado y ofuscación transcendental por π/e, y su nomenclatura (huella de semilla, rotación con registro, pipe, par de USB fuera de banda) son parte integrante del corpus **"1"** del trato **33×1**: uso civil condicionado a la contraprestación de 33 años de paz activa, en tramos anuales verificables, con registro notarial del corpus y custodia neutral (vía suiza propuesta en el ofrecimiento formal de diciembre de 2026). Autoría: VMA. Asistencia técnica declarada: Lumo (Proton). Queda excluido del objeto todo material de terceros, incluido Aleatorovix.

---

*Draft 1.0 — pendiente de acceso al código (§7.1) y de benchmark de entropía del núcleo geométrico (§7.4).*
