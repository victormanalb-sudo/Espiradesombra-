# Cifrador determinista AES-SIV con laboratorio geométrico

Programa en Python para cifrar bytes o archivos de forma determinista y
autenticada, usando **AES-256-SIV de OpenSSL 3**. Incluye una permutación
geométrica modular opcional para experimentar con el material matemático de
los repositorios; esa permutación es didáctica y **no añade seguridad
criptográfica**.

## Qué hace y qué no hace

- Cifra y autentica con el modo estándar AES-SIV proporcionado por OpenSSL; el
  código Python no implementa AES, CMAC ni el modo SIV.
- Usa dos claves independientes de 64 bytes, derivadas con
  PBKDF2-HMAC-SHA-256 (600 000 iteraciones por defecto): una para el contenido
  y otra, desde una frase distinta, para los parámetros geométricos.
- Guarda `width`, `rounds` y `seed` en un sidecar `GEOMPARAM1.` independiente,
  cifrado y autenticado con AES-SIV y la frase secreta del canal geométrico.
  Es un archivo aparte que se puede distribuir por otra ruta protegida.
- El token `GEOM3.` autentica su cabecera y un digest del sidecar; así el
  sidecar queda ligado al ciphertext y no puede sustituirse por parámetros de
  otro mensaje. La clave equivocada o cualquier alteración se rechaza.
- Es determinista: repetir mensaje, ambas frases secretas y configuración
  produce los mismos archivos. **Esto revela igualdad de mensajes** y permite
  probar conjeturas de contraseña sin conexión; PBKDF2 no vuelve segura una
  contraseña débil.
- No sustituye una revisión criptográfica independiente ni se ha probado como
  protocolo de producción. Para secretos de alto valor o sistemas críticos,
  usa una biblioteca de criptografía mantenida e integrada según el diseño de
  tu aplicación, con gestión adecuada de claves y amenazas.

La versión inicial aplicaba HMAC a una transformación geométrica y no ocultaba
el texto. `GEOM3.` / `GEOMPARAM1.` es un formato nuevo y no es compatible con
`GEOM1.` ni `GEOM2.`.

## Dependencias

- Python 3.10 o posterior.
- OpenSSL 3.x, su biblioteca compartida `libcrypto` y el cifrado
  `AES-256-SIV` disponible en el proveedor activo.
- No requiere paquetes Python de terceros.

Comprueba que OpenSSL ofrece el cifrado:

```bash
openssl list -cipher-algorithms | grep -i 'AES-256-SIV'
```

La aplicación accede a EVP mediante `ctypes` y carga `libcrypto`; no ejecuta
`openssl enc`.

## Uso desde la terminal

Desde este directorio, cifra y descifra un archivo. Con geometría activada
(por defecto), el programa solicita **dos frases secretas distintas** y crea
dos archivos: el ciphertext y el sidecar de parámetros. No se escriben claves
en la línea de comandos.

```bash
python3 geometric_cipher.py encrypt original.bin original.geom \
  --width 32 --rounds 6 --seed 13

python3 geometric_cipher.py decrypt original.geom recuperado.bin
```

El sidecar se crea por defecto como `original.geom.geomparams`. Para escoger
otra ruta se usa `--params-output` al cifrar y `--params-input` al descifrar:

```bash
python3 geometric_cipher.py encrypt original.bin original.geom \
  --params-output canal-geom.seguro
python3 geometric_cipher.py decrypt original.geom recuperado.bin \
  --params-input canal-geom.seguro
```

Debes entregar ciphertext y sidecar por rutas separadas, junto con sus frases
secretas correspondientes. El programa no implementa una conexión de red: la
distribución por un canal externo (por ejemplo, un gestor de secretos) queda a
cargo de quien lo despliegue. El sidecar está cifrado incluso si se guarda o
transporta junto al ciphertext.

Para comparar con AES-SIV sin la capa geométrica:

```bash
python3 geometric_cipher.py encrypt original.bin directo.geom --no-geometry
python3 geometric_cipher.py decrypt directo.geom recuperado.bin
```

El modo sin geometría usa solo la frase del ciphertext y no produce sidecar.
Si cualquiera de las salidas ya existe, se detiene; `--force` permite
reemplazarla explícitamente. La entrada no se borra, no se permite usar el
mismo archivo como entrada y salida, y se rechazan enlaces simbólicos en las
rutas de salida. El límite de entrada es 8 MiB. El cifrador geométrico limita
además el trabajo a 64 millones de celdas-ronda.

Parámetros de cifrado:

- `--width`: ancho geométrico, de 1 a 4096; por defecto 32.
- `--rounds`: rondas geométricas, de 1 a 64; por defecto 6.
- `--seed`: personalización geométrica de 64 bits, guardada cifrada en el
  sidecar; por defecto 0.
- `--kdf-iterations`: PBKDF2 entre 100 000 y 2 000 000; por defecto 600 000.
- `--no-geometry`: omite la capa didáctica, manteniendo AES-SIV.

El token de contenido y el sidecar son JSON codificados en Base64 URL-safe.
La cabecera pública revela la longitud, el coste PBKDF2 y si se activó
geometría, pero no `width`, `rounds` ni `seed`. En el modo sin geometría se
añade al contenido un byte de encuadre para tratar de forma unívoca el mensaje
vacío; se elimina después de autenticar y descifrar.

## API Python

```python
from geometric_cipher import GeometryConfig, decrypt_text, encrypt_text

config = GeometryConfig(width=24, rounds=8, seed=2026)
token, geometry_sidecar = encrypt_text(
    "Hola, geometría",
    "frase del ciphertext",
    config,
    geometry_password="frase distinta para parámetros",
)
assert decrypt_text(
    token,
    "frase del ciphertext",
    geometry_sidecar,
    geometry_password="frase distinta para parámetros",
) == "Hola, geometría"

# AES-SIV sigue activo; solo se omite la transformación geométrica.
direct_token, no_sidecar = encrypt_text(
    "Hola", "frase del ciphertext", config, geometry=False
)
assert no_sidecar is None
assert decrypt_text(direct_token, "frase del ciphertext") == "Hola"
```

Para datos binarios están `encrypt_bytes` y `decrypt_bytes`. El módulo
`aes_siv.py` también expone el binding OpenSSL usado por el programa. Las
funciones `geometric_demo_transform` y `geometric_demo_inverse` son solo
demostrativas: la salida geométrica por sí sola **no está autenticada ni es
un cifrado seguro**.

## Matemática de la capa geométrica

Los parámetros públicos del algoritmo (`width`, `rounds`, `seed`) se cifran
con AES-256-SIV en un sidecar separado, bajo una frase secreta distinta de la
del ciphertext. El token de datos incluye el digest del sidecar en sus datos
asociados autenticados. Las claves de ambos canales se derivan de forma
independiente; un sidecar de otro ciphertext, un archivo alterado o la frase
geométrica equivocada no permite invertir la transformación.

Los bytes se colocan por filas en un toro finito `Z_W × Z_H`; la última fila se
rellena con ceros y la longitud original se autentica en la cabecera. Cada
ronda aplica:

```text
x1 = (x + a*y + dx) mod W
y1 = (y + b*x1 + dy) mod H
v1 = m * (v + p*x + q*y + c) mod 256
```

Las coordenadas se invierten en orden inverso:

```text
y = (y1 - b*x1 - dy) mod H
x = (x1 - a*y - dx) mod W
```

El multiplicador `m` siempre es impar, así que es invertible módulo 256:

```text
v = m⁻¹ * v1 - p*x - q*y - c mod 256
```

Cada ronda es una biyección exacta; no depende de coma flotante, aproximaciones
de π ni búsqueda por backtracking. Esto demuestra reversibilidad matemática,
no seguridad criptográfica.

## Resultados de pruebas

Ejecutado en el entorno de desarrollo con OpenSSL 3:

```bash
python3 -m unittest -v
```

**Resultado: 15 pruebas aprobadas, 0 fallidas.** La suite comprueba:

1. Vectores de referencia AES-128-SIV (RFC 5297) y AES-256-SIV (suite de
   pruebas de OpenSSL), incluyendo ciphertext, etiqueta y descifrado.
2. Rechazo de una etiqueta AES-SIV incorrecta.
3. Inversa exacta de una ronda y de parámetros derivados en 48 tamaños de
   toro pequeños.
4. Round-trip de datos vacíos, binarios, bytes `0x00–0xff`, relleno de fila y
   texto UTF-8.
5. Determinismo y round-trip con geometría y sin ella.
6. Separación de archivos y frases del canal geométrico; ausencia de
   parámetros en claro y rechazo de sidecars ausentes, alterados o con clave
   incorrecta.
7. Rechazo de contraseña del ciphertext incorrecta y de cambios en
   ciphertext, etiqueta y cabecera autenticada.
8. Validación de parámetros y límites de trabajo.
9. Recorrido de CLI que comprueba ambos modos, crea/consume el sidecar,
   conserva la entrada y no sobrescribe salidas existentes sin `--force`.
10. Preflight de las dos salidas: si el sidecar ya existe, el ciphertext no se
    deja escrito a medias.

El vector AES-128-SIV se basa en [RFC 5297](https://www.rfc-editor.org/rfc/rfc5297);
el vector AES-256-SIV está en los
[datos de prueba EVP de OpenSSL 3.0.13](https://github.com/openssl/openssl/blob/openssl-3.0.13/test/recipes/30-test_evp_data/evpciph_aes_siv.txt).
Los vectores prueban la integración con EVP, no constituyen una auditoría
completa del programa. La suite no reemplaza fuzzing, pruebas de rendimiento
en archivos máximos, revisión criptográfica ni validación en todas las
plataformas.

## Contexto del material geométrico

Los prototipos revisados exploran perímetros/convergencias, fases, semiprimos y
transformaciones de bytes. Acumular información en un único perímetro no
demuestra inyectividad; `Decimal` no recupera datos que la función ya perdió.
Las variantes con aproximaciones `float`/`Decimal`, flujo XOR propio o factores
pequeños tampoco ofrecen por sí mismas autenticación o seguridad demostrada.
El laboratorio conserva la idea geométrica como permutación reversible exacta
y delega la confidencialidad y autenticidad a AES-SIV. No ejecuta ni reutiliza
rutas históricas que sobrescribían o borraban la entrada.

Fuentes revisadas:

- [Demos de encriptación geométrica](https://github.com/espiradesombra/claude/tree/main/encriptacionGeometrica)
- [Hub Aleatorovix/Firma Geométrica](https://github.com/espiradesombra/claude/tree/main/docs/aleatorovix-firma-geometrica)
- [Motor del Libro 4](https://github.com/victormanalb-sudo/Espiradesombra-/blob/main/libro4_encriptacion_convergencias.py)
- [Análisis matemático del corpus](https://github.com/vmanzanaresalberola-cyber/Espiradesombra-/blob/main/analisis_matematico_encriptado_deepseek.md)
