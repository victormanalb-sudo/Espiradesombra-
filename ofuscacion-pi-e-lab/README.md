# Ofuscador didáctico inspirado en π y e

Implementación pequeña, determinista y reversible que toma como inspiración
la propuesta de alterar π y e descrita en las notas de ofuscación 33×1. El
seed y los parámetros del algoritmo viajan en un **sidecar independiente
cifrado con AES-256-SIV**, bajo una frase secreta distinta. **La transformación
de bytes sigue siendo ofuscación, no cifrado: no protege la confidencialidad.**

## Alcance respecto al material existente

Las notas presentan la idea de cambiar π/e y revertir una fase geométrica,
pero no definen una especificación numérica completa con límites de error,
codificación inyectiva ni vectores verificables. El texto también advierte
que la ofuscación no debe sustituir a AES. Este laboratorio, por tanto, no
afirma reproducir el “perímetro de colapso” ni el backtracking descrito: es
una demostración nueva, precisa y mínima de una transformación reversible
inspirada en constantes alteradas. No se ejecutan los prototipos históricos.

## Transformación exacta

Se representan π y e como enteros de punto fijo a escala `10¹²`:

```text
π₀ = 3 141 592 653 590
e₀ = 2 718 281 828 459
π′ = π₀ + δπ
e′ = e₀ + δe
```

Los desplazamientos `δπ` y `δe` se derivan de la contraseña y del `seed`
público. No se usa coma flotante. Para cada posición `i`, la implementación
calcula un sesgo entero:

```text
faseᵢ = (π′(i+1) + e′(i+1)²) mod 256
sesgoᵢ = (u + v*i + faseᵢ) mod 256
cᵢ = a*xᵢ + sesgoᵢ mod 256
```

`a` es impar, por lo que existe `a⁻¹ mod 256`; la inversa recupera cada byte:

```text
xᵢ = a⁻¹(cᵢ - sesgoᵢ) mod 256
```

Esto da reversibilidad exacta y conserva la longitud. No da confidencialidad:
la transformación byte a byte es deliberadamente simple y no está diseñada
para resistir criptoanálisis.

## Uso

Requiere Python 3.10 o posterior y OpenSSL 3 con AES-256-SIV disponible; no
usa paquetes Python externos. El algoritmo AES-SIV lo proporciona la API EVP
de OpenSSL; el proyecto no implementa AES ni SIV.

```bash
openssl list -cipher-algorithms | grep -i 'AES-256-SIV'
```

```bash
python3 pi_e_obfuscator.py obfuscate entrada.bin salida.pie --seed 13
python3 pi_e_obfuscator.py deobfuscate salida.pie recuperado.bin
python3 -m unittest -v
```

Las rutas para enviar el sidecar por separado se pueden elegir así:

```bash
python3 pi_e_obfuscator.py obfuscate entrada.bin salida.pie \
  --params-output canal-separado.pieparams
python3 pi_e_obfuscator.py deobfuscate salida.pie recuperado.bin \
  --params-input canal-separado.pieparams
```

La ofuscación solicita dos frases secretas distintas: una para transformar y
autenticar la transformación y otra para el sidecar. La clave del sidecar
deriva una clave independiente con PBKDF2-HMAC-SHA-256 (300 000 iteraciones)
y cifra los parámetros con AES-256-SIV. El sidecar se crea por defecto como
`salida.pie.pieparams`; `--params-output` permite escoger otra ruta. Al
descifrar, se carga por defecto `entrada.pie.pieparams`, configurable con
`--params-input`.

Transporta el ciphertext ofuscado y el sidecar por rutas separadas, junto con
sus claves respectivas. AES-SIV cifra y autentica los parámetros; el token de
datos incluye el digest del sidecar y un HMAC-SHA-256 que liga el ciphertext y
su cabecera al sidecar. Las modificaciones, la clave de datos incorrecta, un
sidecar sustituido o una clave de parámetros incorrecta se rechazan. El
programa no implementa transporte de red ni gestión de secretos: esos canales
deben proporcionarlos el entorno que lo use.

La versión `PIEOBF2.` ya no expone el seed en el token. Es determinista:
repetir contenido, ambas claves y seed produce los mismos archivos, lo que
revela igualdad de entradas. El HMAC y el cifrado del sidecar no vuelven
secreta la transformación de bytes: **no usar como cifrador ni para proteger
información sensible**. Si no se especifica otra cosa, se rehúsa sobrescribir
salidas existentes; `--force` permite reemplazarlas. La entrada no se borra y
se rechazan rutas de salida iguales a la entrada o enlaces simbólicos. Máximo
de entrada: 8 MiB.

```python
from pi_e_obfuscator import (
    ObfuscationConfig,
    deobfuscate_text,
    obfuscate_text,
)

config = ObfuscationConfig(seed=2026)
token, parameter_sidecar = obfuscate_text(
    "π y e",
    "clave de ofuscación",
    config,
    parameter_password="otra clave para parámetros",
)
assert deobfuscate_text(
    token,
    "clave de ofuscación",
    parameter_sidecar,
    parameter_password="otra clave para parámetros",
) == "π y e"
```

## Pruebas ejecutadas

```bash
python3 -m unittest -v
```

**Resultado: 12 pruebas aprobadas, 0 fallidas.** La suite comprueba el vector
AES-256-SIV de OpenSSL, round-trip binario (incluidos datos vacíos y los 256
valores de byte), reversibilidad con distintos seeds, determinismo, texto
UTF-8, y validación de tokens. También verifica que el seed no aparece en
claro, el rechazo de claves erróneas y sidecars ausentes, alterados o
intercambiados, la conservación de la entrada, la escritura de CLI en dos
archivos y la prevención de resultados parciales si el sidecar ya existe.
Las pruebas validan el canal protegido y las propiedades declaradas, no
confidencialidad de la ofuscación ni equivalencia con la fórmula original.
