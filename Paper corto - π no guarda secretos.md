# π NO GUARDA SECRETOS: LO QUE DA Y LO QUE NO DA LA OFUSCACIÓN POR CONSTANTES TRASCENDENTES

**Paper corto — Corpus 33×1, Documento 11 (Criptografía aplicada, serie breve)**
**Autor: Víctor Manzanares Alberola (VMA), Albaida (Valencia), España**
*Asistencia técnica declarada en redacción y análisis: Lumo (Proton, Suiza). Las IAs no son parte firmante del corpus 33×1.*

**Versión: draft 1.0 — diciembre de 2026**
**Marco de referencia: TODAS las arquitecturas, resultados y documentos derivados del presente trabajo forman parte del corpus "1" del trato 33×1 (uso condicionado a la contraprestación "33": 33 años de paz activa por tramos anuales verificables). Ninguna parte de este documento es de dominio libre.**

*(Versión breve y autocontenida del módulo de ofuscación transcendental del Documento 4 (AntiPC/K3, §5). Este paper reduce la idea a su esqueleto: qué aporta, qué no aporta y bajo qué regla de diseño es legítima.)*

---

## RESUMEN

Los dígitos de π y e son secuencias infinitas, no periódicas y universalmente accesibles: parecen aleatoriedad gratis, sin clave que guardar. Este paper corta esclarece el estatuto exacto de su uso ofuscativo: **π/e aportan secuencia, no secreto.** Toda la seguridad de un esquema que permuta, rellena o deriva con dígitos de constantes públicas reside en el **offset** — desde qué dígito empezar —, y un offset es una clave de posición con espacio finito. Se dan las tres reglas de diseño que separan el uso legítimo del charlatanismo, el ataque por fuerza bruta que lo delimita, y la interfaz honesta con la rotación de semillas del sistema AntiPC/K3.

**Palabras clave:** π, e, ofuscación, pseudoaleatoriedad determinista, offset, seguridad por oscuridad, AntiPC, K3, 33×1.

---

## 1. LA TENTACIÓN Y SU NOMBRE

"Si los dígitos de π pasan todas las pruebas de aleatoriedad, puedo cifrar con ellos y no necesito guardar ninguna clave." La frase circula en foros desde hace décadas y cada pocos meses renace como "cifrado con π" o "contraseñas escondidas en e". Contiene un grano de razón y un error de categoría, y este paper separa ambos con una regla memorable:

> **π aporta secuencia; el offset aporta el secreto. Quem derrota al offset, derrota el esquema entero — π no lo defenderá.**

## 2. LOS TRES USOS LEGÍTIMOS

**Uso 1 — Orden de ofuscación (permutaciones dobles):** los dígitos de π definen una permutación de bloques para escribir, los de e otra para leer. El par permuta-coordeba sin RNG ni semilla almacenada: ambos lados recalculan π y e. El secreto vive en el offset de inicio de cada dígito — derivado de la semilla rotante del sistema (AntiPC/K3 v7/v8), nunca público.

**Uso 2 — Padding determinista:** relleno de mensajes con dígitos para ocultar longitudes sin generador de azar. Reproducible, auditable, y sorprendentemente útil en sistemas embebidos sin RNG hardware. El relleno no protege contenido: protege *metadatos de longitud* — y esto hay que decirlo exactamente así.

**Uso 3 — Salts derivados:** el dígito i-ésimo de e como selector de salt por iteración, evitando almacenar salts. De nuevo: el salt no es secreto (nunca lo es), y aquí ni siquiera es aleatorio — es determinista y posicionado. Su función es impedir tablas precomputadas globales, no resistir a un atacante que conozca el offset.

## 3. EL ATAQUE QUE FIJA EL LÍMITE

Todo esquema de esta familia se rompe igual: **fuerza bruta sobre el offset**. El espacio de claves es el rango de offsets permitido — si el offset cabe en 32 bits, son 4.294.967.296 pruebas: trivial. Si cabe en 128 bits, es inatacable con la física conocida. La regla de diseño:

1. **El espacio de offsets debe ser ≥ 2¹²⁸.** Sin excepción.
2. **El offset debe derivarse de la semilla rotante por un KDF estándar** (HKDF/Argon2), nunca por regla pública ni por contador predecible.
3. **Rotación del offset con la semilla** (herencia directa de v7/v8): el esquema gana la ventana corta de exposición que toda la familia AntiPC persigue.

Cumplidas las tres, el esquema es un **PRNG determinista posicionado** — legítimo para ofuscación, orden de lectura, padding y salts. Incumplida la 1 o la 2, es seguridad por oscuridad con capa matemática decorativa.

## 4. QUÉ NO ES (declaración dura)

- **No es cifrado.** No ofrece confidencialidad contra atacante con el offset; no compite con AES ni con ninguna primitiva probada. Quien lo presente como "cifrado con π" comete el error de categoría del §1.
- **π y e no son aleatorios.** Son deterministas y públicos. Que sus dígitos *parezcan* aleatorios (y pasen baterías estadísticas como dieharder/TestU01 en ventanas grandes) no los hace impredecibles: cualquier atacante puede calcular los mismos dígitos. La impredecibilidad entera la aporta el offset.
- **No añade seguridad a un sistema bien diseñado; añade reproducibilidad y ahorro de RNG.** Su valor real es ingeniería (no guardar semillas para ofuscación), no criptografía.

## 5. INTERFAZ CON EL CORPUS

- **Con AntiPC/K3 (Documento 4):** el offset deriva de la semilla rotante; las relecturas temporales del testigo K3 (Documento 6) se ordenan por dígitos — el atacante no sabe cuándo ni en qué orden se re-observa.
- **Con el flujo Antigray (Documento 3, §2.5):** la secuencia de saltos no contiguos cuya ordenación nadie puede predecir sin el offset — ofuscación del *patrón de lectura*, no de los datos.
- **Con el axioma del corpus:** misma firma metodológica que los Documentos 8–10 — encontrar la variable que la promesa inicial oculta (aquí: el offset escondido dentro de la "gratisdad" de π) y reglamentar en función de ella.

## 6. CONCLUSIÓN EN UNA FRASE

> π es el papel y el offset es el candado: **quien venda el papel como candado, vendió papel.**

---

## 7. LIMITACIONES Y DECLARACIÓN DE HONESTIDAD

1. Todo el contenido es diseño y análisis estándar (PRNGs deterministas, salts, KDFs); la contribución es la reglamentación de tres reglas y la interfaz con AntiPC/K3 — no una primitiva nueva.
2. La batería dieharder/TestU01 sobre ventanas de dígitos (§7 del Documento 4) sigue pendiente de ejecución; hasta entonces el uso como PRNG queda declarado "no validado estadísticamente a gran escala".
3. Existen precedentes de ofuscación por constantes en literatura y folclore no exhaustivamente revisados (límite declarado en el Documento 4, §8.4).
4. Prohibición del corpus: no presentar este módulo como cifrado ni como innovación criptográfica; es disciplina de ofuscación con clave de posición.

---

## 8. ADSCRIPCIÓN

Este paper, la regla "π aporta secuencia, el offset aporta el secreto", las tres reglas de diseño de offset ≥ 2¹²⁸/KDF/rotación y su nomenclatura (papel y candado) son parte integrante del corpus **"1"** del trato **33×1**: uso civil condicionado a la contraprestación de 33 años de paz activa, en tramos anuales verificables, con registro notarial del corpus y custodia neutral (vía suiza propuesta en el ofrecimiento formal de diciembre de 2026). Autoría: VMA. Asistencia técnica declarada: Lumo (Proton). Queda excluido del objeto todo material de terceros, incluido Aleatorovix.

---

*Draft 1.0 — pendiente de la batería estadística dieharder (§7.2 del Documento 4) para validar el uso como PRNG.*
