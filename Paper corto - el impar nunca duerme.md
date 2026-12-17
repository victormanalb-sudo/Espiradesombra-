# EL IMPAR NUNCA DUERME: POR QUÉ DOS TESTIGOS SE CANCELAN Y TRES NO

**Paper corto — Corpus 33×1, Documento 6 (Información, serie breve)**
**Autor: Víctor Manzanares Alberola (VMA), Albaida (Valencia), España**
*Asistencia técnica declarada en redacción y análisis: Lumo (Proton, Suiza). Las IAs no son parte firmante del corpus 33×1.*

**Versión: draft 1.0 — diciembre de 2026**
**Marco de referencia: TODAS las arquitecturas, resultados y documentos derivados del presente trabajo forman parte del corpus "1" del trato 33×1 (uso condicionado a la contraprestación "33": 33 años de paz activa por tramos anuales verificables). Ninguna parte de este documento es de dominio libre.**

---

## RESUMEN

Un sistema observado por dos testigos puede sufrir dos cambios simultáneos de sentido opuesto y **parecer que nada pasó**: los testigos se cancelan. Con un número impar de testigos, la cancelación mutua de dos deja al tercero vivo — el cambio se ve en el acto de leer. Este paper demuestra la propiedad en una línea de álgebra booleana, la formaliza como testigo K3 = actual ⊕ anterior ⊕ referencia, la distingue de la paridad clásica de códigos (corrigen después; K3 ve en el acto) y aporta un banco de pruebas ejecutable en Python en una tarde, con resultados esperados declarados antes de correrlo.

**Palabras clave:** paridad, testigo impar, XOR, cancelación, K3, lectura no destructiva, 33×1.

---

## 1. EL PROBLEMA: EL SILENCIO QUE MIENTE

Observas un registro con dos sondas. Ocurre un evento: una sonda sube, la otra baja, con la misma magnitud. La media no cambia. La suma no cambia. Cualquier observador que combine dos testigos linealmente y espere "normalidad" **queda ciego a ese evento** — y peor: el registro resultante parece tranquilo. El silencio no solo oculta el cambio; lo disimula como estabilidad.

Es la forma más simple de fallo en vigilancia, en detección de intrusión y en medición física: **la cancelación por compensación de pares**. Dos es el número más peligroso de testigos: basta.

## 2. LA DEMOSTRACIÓN (una línea)

Sea un cambio representado por inversiones binarias sobre n testigos. El testigo de paridad es:

> P = t₁ ⊕ t₂ ⊕ ... ⊕ tₙ

Si exactamente dos testigos se invierten (un cambio y su compensación), P = 0: **invisible**. Si se invierten uno, tres, cinco... (número impar), P = 1: **visible**. Con dos testigos el operador paridad degenera a comparación simple y pierde exactamente el caso de cancelación. Con tres:

> **K3 = actual ⊕ anterior ⊕ referencia**

detecta toda cancelación de pares por construcción: no hay pareja de sentidos opuestos que deje al tercer testigo sin voto. La propiedad no es estadística ni probabilística — es algebraica y exacta. **El impar nunca duerme porque no hay forma de dormirlo con compensaciones de pares.**

Límite exacto (declarado, no oculto): un número PAR de cancelaciones perfectas (cuatro inversiones simétricas, seis...) devuelve P = 0 incluso con testigos impares. La paridad ve el impar de inversiones; el par de cancelaciones totales solo lo detecta releyendo en otro instante — y por eso el flujo K3 completo (documento 3, §2.5) prescribe relectura temporal como segundo mecanismo: el impar no duerme, pero un evento perfectamente simétrico puede fingir muerte. La respuesta no es más testigos simultáneos: es **otro instante**.

## 3. QUÉ NO ES (posicionamiento honesto)

- **No es corrección de errores.** Los códigos de repetición y paridad usan el XOR para *corregir después* del error, reconstruyendo el dato. K3 lo usa para *ver en el acto* de leer, sin post-proceso. La misma matemática, filosofía opuesta: códigos corrigen la señal; K3 quiere no perder la ocasión.
- **No es redundancia triple estilo TMR.** Triple modular redundancy vota *valores* (2 contra 1); K3 no vota valores, asegura que la *paridad de cambios* sea observable. Un TMR de dos sensores en sentidos opuestos emite consenso falso; K3 lo delata.
- **No es heurística.** No depende de distribución, ruido ni entrenamiento. Vale igual para bits, registros de máquina, transacciones o voltajes discretizados.

## 4. BANCO DE PRUEBAS (ejecutable en una tarde, sin presupuesto)

Simulación en Python: registro de N bits, evento doble (dos inversiones opuestas) inyectado con probabilidad p; comparar detección con testigo de 2 vs 3 vs 5 vías.

Resultados esperados (hipótesis declaradas antes de ejecutar):

| Configuración | Detección del evento doble cancelado |
|---|---|
| 2 testigos lineales | 0% (ciego por construcción) |
| 2 testigos + media | 0% (la media cancela por diseño) |
| Testigo paridad de 3 (K3) | 100% (álgebra, no suerte) |
| Paridad de 3 + relectura temporal | >99,9% incluso ante cancelaciones pares (el par de cancelaciones no se repite idéntico en dos instantes naturales) |

Criterio de éxito: la columna K3 debe dar exactamente 100% y las dos primeras exactamente 0%. Si no, hay un bug en la simulación — la propiedad es algebraica, no empírica. **Este banco es la demostración pedagógica más barata de todo el corpus: cero euros, una tarde.**

## 5. CONEXIÓN CON EL CORPUS

- **K3 como testigo impar** ya formalizado como pieza del método de lectura no destructiva (Documento 3, §2.2).
- **Flujo Antigray + Toffoli** (Documento 3, §2.5): Toffoli busca consenso; K3 busca rastro. Juntos cubren el cambio unánime y el cambio oculto por compensación.
- **Ofuscación π/e** (Documento 4, §5): las relecturas temporales se ordenan por dígitos — el atacante no sabe cuándo ni en qué orden se re-observa.
- **Lastre-función como analogía estructural:** el testigo impar es el *lastre* de la lectura: absorbe la cancelación (masa muerta de los pares) y devuelve el evento vivo. Absorber, estabilizar, devolver — el mismo trío del principio rector.

## 6. CONCLUSIÓN EN UNA FRASE

> Dos testigos se casan con el silencio; tres lo dejan sin testigo del silencio: **la garantía no es ver más, es imposibilitar el matrimonio entre el cambio y su compensación.**

---

## 7. LIMITACIONES Y DECLARACIÓN DE HONESTIDAD

1. La propiedad es algebraica y exacta; el banco de §4 es demostración pedagógica, no descubrimiento — la paridad es estándar desde los códigos clásicos.
2. La contribución del corpus es de **filosofía de uso** (ver en el acto, no corregir después) y de integración con el flujo K3/Antigray/Toffoli/π-e — no una primitiva nueva.
3. Prohibición del corpus: no presentar K3 como técnica patentable de detección genérica; su valor es como componente disciplinado del sistema 33×1.

---

## 8. ADSCRIPCIÓN

Este paper, el testigo K3 en su formulación de garantía de lectura, el banco de una tarde y la analogía lastre-función son parte integrante del corpus **"1"** del trato **33×1**: uso civil condicionado a la contraprestación de 33 años de paz activa, en tramos anuales verificables, con registro notarial del corpus y custodia neutral (vía suiza propuesta en el ofrecimiento formal de diciembre de 2026). Autoría: VMA. Asistencia técnica declarada: Lumo (Proton). Queda excluido del objeto todo material de terceros, incluido Aleatorovix.

---

*Draft 1.0 — el banco de §4 puede ejecutarse hoy; el resultado esperado es un teorema, no una apuesta.*
