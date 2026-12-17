# Ofuscador didáctico inspirado en π y e

Implementación pequeña, determinista y reversible que toma como inspiración
la propuesta de alterar π y e descrita en las notas de ofuscación 33×1. **No
es cifrado y no protege información.** La contraseña solo parametriza una
transformación de bytes; no hay autenticación y quien tenga el token puede
recuperar patrones con análisis.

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

Requiere Python 3.10 o posterior; no usa dependencias externas.

```bash
python3 pi_e_obfuscator.py obfuscate entrada.bin salida.pie --seed 13
python3 pi_e_obfuscator.py deobfuscate salida.pie recuperado.bin
python3 -m unittest -v
```

La clave se pide de forma interactiva. Si no se especifica otra cosa, el
programa se niega a sobrescribir una salida existente; `--force` lo permite
explícitamente. No borra la entrada y rechaza usar el mismo archivo para
entrada y salida. El máximo de entrada es 8 MiB.

La API devuelve un token `PIEOBF1.` autocontenido con el `seed`, longitud y
datos transformados. El `seed` es público y sirve para variar la salida;
repetir contenido, clave y seed produce el mismo token. No hay etiqueta de
autenticación: una clave equivocada produce bytes distintos sin error
fiable, y una alteración puede dar un resultado incorrecto.

```python
from pi_e_obfuscator import (
    ObfuscationConfig,
    deobfuscate_text,
    obfuscate_text,
)

config = ObfuscationConfig(seed=2026)
token = obfuscate_text("π y e", "clave de demostración", config)
assert deobfuscate_text(token, "clave de demostración") == "π y e"
```

## Pruebas ejecutadas

```bash
python3 -m unittest -v
```

**Resultado: 8 pruebas aprobadas, 0 fallidas.** La suite comprueba round-trip
binario (incluidos datos vacíos y los 256
valores de byte), reversibilidad con distintos seeds, determinismo, texto
UTF-8, validación de configuración/token y recorrido de CLI con protección
frente a sobrescritura. Un caso demuestra expresamente que la clave equivocada
no se detecta de forma autenticada. Las pruebas verifican las propiedades
funcionales declaradas, no seguridad criptográfica ni equivalencia con la
fórmula original.
