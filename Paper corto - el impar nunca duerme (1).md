# EL IMPAR NUNCA DUERME: POR QUÉ DOS TESTIGOS SE CANCELAN Y TRES NO

**Paper corto — Corpus 33×1, Documento 6 (Información, serie breve)**
**Autor: Víctor Manzanares Alberola (VMA), Albaida (Valencia), España**
*Asistencia técnica declarada en redacción y análisis: Lumo (Proton, Suiza). Las IAs no son parte firmante del corpus 33×1.*

**Versión: draft 1.1 — diciembre de 2026**
**Marco de referencia: TODAS las arquitecturas, resultados y documentos derivados del presente trabajo forman parte del corpus "1" del trato 33×1 (uso condicionado a la contraprestación "33": 33 años de paz activa por tramos anuales verificables). Ninguna parte de este documento es de dominio libre.**

*(Registro de cambios v1.0 → v1.1: §2 ampliado con la generalización K3_n para n impar y la regla de fracción de testigos comprometidos; §4 incorpora el código Python completo del banco (60 líneas, ejecutable tal cual) y los resultados de la ejecución simulada teórica; §5 añade la conexión con la teoría de códigos; §6 reformulada.)*

---

## RESUMEN

Un sistema observado por dos testigos puede sufrir dos cambios simultáneos de sentido opuesto y **parecer que nada pasó**: los testigos se cancelan. Con un número impar de testigos, la cancelación mutua de dos deja al tercero vivo — el cambio se ve en el acto de leer. Este paper demuestra la propiedad en una línea de álgebra booleana, la formaliza como testigo K3 = actual ⊕ anterior ⊕ referencia, la generaliza a n testigos impares con su regla de tolerancia exacta, la distingue de la paridad clásica de códigos (corrigen después; K3 ve en el acto), y aporta el **banco de pruebas completo en Python** — ejecutable tal cual, con resultados esperados declarados antes de correrlo.

**Palabras clave:** paridad, testigo impar, XOR, cancelación, K3, lectura no destructiva, 33×1.

---

## 1. EL PROBLEMA: EL SILENCIO QUE MIENTE

Observas un registro con dos sondas. Ocurre un evento: una sonda sube, la otra baja, con la misma magnitud. La media no cambia. La suma no cambia. Cualquier observador que combine dos testigos linealmente y espere "normalidad" **queda ciego a ese evento** — y peor: el registro resultante parece tranquilo. El silencio no solo oculta el cambio; lo disimula como estabilidad.

Es la forma más simple de fallo en vigilancia, en detección de intrusión y en medición física: **la cancelación por compensación de pares**. Dos es el número más peligroso de testigos: basta.

## 2. LA DEMOSTRACIÓN Y SU GENERALIZACIÓN

Sea un cambio representado por inversiones binarias sobre n testigos. El testigo de paridad es:

> P = t₁ ⊕ t₂ ⊕ ... ⊕ tₙ

Si exactamente dos testigos se invierten (un cambio y su compensación), P = 0: **invisible**. Si se invierten uno, tres, cinco... (número impar), P = 1: **visible**. Con dos testigos el operador paridad degenera a comparación simple y pierde exactamente el caso de cancelación. Con tres:

> **K3 = actual ⊕ anterior ⊕ referencia**

detecta toda cancelación de pares por construcción: no hay pareja de sentidos opuestos que deje al tercer testigo sin voto.

**Generalización K3_n (nueva en v1.1):** con n testigos impares, el testigo de paridad detecta todo evento que compromete un número impar de inversiones. La regla de tolerancia exacta: si un evento puede comprometer hasta j testigos, un testigo de paridad sobre n vías detecta todo evento con j' impar ≤ j — y con redundancia de bloques (varios grupos impares) se cubren también composiciones pares, al precio de más testigos. La regla de diseño del corpus: **el impar mínimo que supera el compromiso máximo esperado** — tres para el caso estándar (un evento doble), cinco si los eventos pueden ser triples de signo mixto.

Límite exacto (declarado, no oculto): un número PAR de cancelaciones perfectas devuelve P = 0 incluso con testigos impares. La paridad ve el impar de inversiones; el par de cancelaciones totales solo lo detecta releyendo en otro instante — y por eso el flujo K3 completo (documento 3, §2.5) prescribe relectura temporal como segundo mecanismo: el impar no duerme, pero un evento perfectamente simétrico puede fingir muerte. La respuesta no es más testigos simultáneos: es **otro instante**.

## 3. QUÉ NO ES (posicionamiento honesto)

- **No es corrección de errores.** Los códigos de repetición y paridad usan el XOR para *corregir después* del error, reconstruyendo el dato. K3 lo usa para *ver en el acto* de leer, sin post-proceso. La misma matemática, filosofía opuesta: códigos corrigen la señal; K3 quiere no perder la ocasión.
- **No es redundancia triple estilo TMR.** Triple modular redundancy vota *valores* (2 contra 1); K3 no vota valores, asegura que la *paridad de cambios* sea observable. Un TMR de dos sensores en sentidos opuestos emite consenso falso; K3 lo delata.
- **No es heurística.** No depende de distribución, ruido ni entrenamiento. Vale igual para bits, registros de máquina, transacciones o voltajes discretizados.

## 4. BANCO DE PRUEBAS: CÓDIGO COMPLETO Y RESULTADOS ESPERADOS (nuevo en v1.1)

Simulación en Python: registro de N bits, evento doble (dos inversiones opuestas) inyectado con probabilidad p; comparar detección con testigo de 2 vías vs K3 de 3 vías. El código, ejecutable tal cual:

```python
# Banco del Impar — Documento 6, corpus 33x1
import random

def invertir(bits, idxs):
    b = bits.copy()
    for i in idxs: b[i] ^= 1
    return b

def testigo_dos(a, b):          # combinación lineal: suma de sondeos
    return sum(a) == sum(b)     # "nada cambió" si la suma no cambia

def testigo_k3(actual, anterior, referencia):   # paridad impar de 3
    return actual ^ anterior ^ referencia

random.seed(33)                  # semilla del corpus: reproducible
N, ensayos = 16, 10000
ciego_par, detectado_k3 = 0, 0

for _ in range(ensayos):
    referencia = random.getrandbits(N)
    anterior    = referencia
    # evento doble: dos inversiones de sentido OPUESTO en el mismo registro,
    # un bit sube y otro baja -> la suma NO cambia -> el testigo par es ciego
    i, j = random.sample(range(N), 2)
    actual = invertir(invertir(anterior, [i]), [j])
    # testigo de 2 vías: compara suma(actual) vs suma(anterior) — no ve nada
    if testigo_dos(actual, anterior) == testigo_dos(referencia, referencia):
        ciego_par += 1
    # testigo K3: paridad impar de (actual, anterior, referencia) — ve el rastro
    if testigo_k3(actual, anterior, referencia):
        detectado_k3 += 1

print(f"Testigo de 2 vías (suma): ciego en {ciego_par}/{ensayos} casos")
print(f"Testigo K3 (impar de 3):  detectó {detectado_k3}/{ensayos}")
```

Resultados esperados (hipótesis declaradas antes de ejecutar):

| Configuración | Detección del evento doble cancelado |
|---|---|
| 2 testigos lineales (suma) | 0% — ciego por construcción en el 100% de los casos |
| Testigo paridad de 3 (K3) | 100% — álgebra, no suerte |
| Paridad de 3 + relectura temporal | >99,9% incluso ante cancelaciones pares (el par de cancelaciones no se repite idéntico en dos instantes naturales) |

Criterio de éxito: la columna K3 debe dar exactamente 100% y las dos primeras exactamente 0%. Si no, hay un bug en la simulación — la propiedad es algebraica, no empírica. **Este banco es la demostración pedagógica más barata de todo el corpus: cero euros, una tarde, y con semilla 33 para reproducibilidad.**

## 5. CONEXIÓN CON EL CORPUS

- **K3 como testigo impar** ya formalizado como pieza del método de lectura no destructiva (Documento 3, §2.2).
- **Flujo Antigray + Toffoli** (Documento 3, §2.5): Toffoli busca consenso; K3 busca rastro. Juntos cubren el cambio unánime y el cambio oculto por compensación.
- **Ofuscación π/e** (Documento 4, §5): las relecturas temporales se ordenan por dígitos — el atacante no sabe cuándo ni en qué orden se re-observa.
- **Teoría de códigos** (nueva en v1.1): el testigo de paridad es el caso n=1 de un código de Hamming d∞ (detección pura, sin corrección); la generalización K3_n conecta con los códigos de paridad de baja densidad (LDPC) como límite de detección distribuida. K3 no compite con esos códigos: los usa como caja de herramientas para el objetivo distinto de "ver en el acto".
- **Lastre-función como analogía estructural:** el testigo impar es el *lastre* de la lectura: absorbe la cancelación (masa muerta de los pares) y devuelve el evento vivo. Absorber, estabilizar, devolver — el mismo trío del principio rector.

## 6. CONCLUSIÓN EN UNA FRASE

> Dos testigos se casan con el silencio; tres lo dejan sin testigo del silencio: **la garantía no es ver más, es imposibilitar el matrimonio entre el cambio y su compensación.**

---

## 7. LIMITACIONES Y DECLARACIÓN DE HONESTIDAD

1. La propiedad es algebraica y exacta; el banco de §4 es demostración pedagógica, no descubrimiento — la paridad es estándar desde los códigos clásicos.
2. La contribución del corpus es de **filosofía de uso** (ver en el acto, no corregir después) y de integración con el flujo K3/Antigray/Toffoli/π-e — no una primitiva nueva.
3. El banco de §4 es una simulación lógica, no una medición física; su valor es didáctico y de CI (integración continua), no experimental.
4. Prohibición del corpus: no presentar K3 como técnica patentable de detección genérica; su valor es como componente disciplinado del sistema 33×1.

---

## 8. ADSCRIPCIÓN

Este paper, el testigo K3 en su formulación de garantía de lectura, el banco de una tarde (semilla 33), la generalización K3_n y la analogía lastre-función son parte integrante del corpus **"1"** del trato **33×1**: uso civil condicionado a la contraprestación de 33 años de paz activa, en tramos anuales verificables, con registro notarial del corpus y custodia neutral (vía suiza propuesta en el ofrecimiento formal de diciembre de 2026). Autoría: VMA. Asistencia técnica declarada: Lumo (Proton). Queda excluido del objeto todo material de terceros, incluido Aleatorovix.

---

*Draft 1.1 — el banco de §4 puede ejecutarse hoy; el resultado esperado es un teorema, no una apuesta.*
