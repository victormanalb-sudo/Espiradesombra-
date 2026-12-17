# Glosario Extenso — Sistema ZypyZape

---

## A

**Agrupación**
Forma de combinar dos o más señales para compararlas entre sí. Con un mismo conjunto de señales, distintas agrupaciones pueden dar respuestas diferentes. No hay una agrupación "verdadera" — cada una revela una perspectiva distinta del sistema.

**Antigray**
Secuencia de estados binarios donde cada paso cambia dos o más bits respecto al anterior. A diferencia del código Gray estándar, no minimiza los cambios entre estados — los utiliza intencionalmente como método de exploración. Permite saltos directos entre puntos de interés sin recorrer los estados intermedios. Requiere un detector robusto (como K3) porque dos bits pueden cambiar en direcciones opuestas y cancelarse mutuamente.

**Anidación sin mezcla**
Principio según el cual dos sistemas o conjuntos de información pueden interactuar en posiciones seleccionadas sin necesidad de fusionarse en uno solo. Cada sistema conserva su estructura e integridad completas; solo donde se cruzan se realiza la comparación. Permite leer parcialmente sin destruir el todo.

---

## C

**Código Gray estándar**
Secuencia de estados donde cada paso difiere en exactamente un solo bit del anterior. Diseñado para evitar errores de transición y facilitar lecturas seguras y continuas. Es suave y fiable, pero requiere recorrer todos los estados intermedios para llegar a un destino lejano.

**Compañerismo Energético (ZypyZape)**
Algoritmo de equilibrio distribuido para sistemas de osciladores inerciales acoplados. Cada elemento ajusta su energía únicamente con sus vecinos inmediatos: quien va adelantado cede impulso, quien va retrasado lo recibe. No existe controlador central ni depósito común de energía. El equilibrio del sistema emerge de la ayuda mutua local entre vecinos.

---

## D

**Diagonal invertida / Contradiagonal**
En una matriz de señales, es la línea que va desde la esquina superior derecha a la inferior izquierda. Compara cada señal con la más alejada del conjunto. Es donde suelen aparecer primero las diferencias de fase global, antes de que sean visibles entre vecinos cercanos.

**Diagonal principal**
En una matriz de señales, es la línea donde cada señal se compara consigo misma. Constituye la referencia de identidad del sistema: cada señal debería ser igual a sí misma en condiciones estables. Si la diagonal principal presenta diferencias, el sistema ha perdido coherencia interna y ninguna otra medición es fiable.

**Detector de dos señales**
Comparación simple entre dos valores. Devuelve diferencia o igualdad. Limitación importante: si ambas señales cambian simultáneamente en direcciones opuestas, el resultado es cero y parece que nada ha cambiado — produce un falso negativo por cancelación mutua.

**Detección**
Situación en la que la respuesta obtenida no coincide con lo esperado, o en la que distintas preguntas sobre el mismo sistema devuelven respuestas inconsistentes. Detectar no significa necesariamente que algo está roto — significa que hay información nueva que requiere atención.

---

## E

**Espacio de estados**
Conjunto de todas las combinaciones posibles que pueden tomar las señales del sistema. Con n señales binarias existen 2ⁿ estados distintos. No todos necesitan ser visitados para obtener información útil.

---

## F

**Fase (componente de fase)**
Parte interna y no directamente observable de un sistema que describe su estado de movimiento o evolución. Dos sistemas pueden mostrar el mismo valor visible pero distinta fase interna. Por ejemplo: dos aspas en la misma posición, una subiendo y otra bajando. La fase es información real y necesaria aunque no se vea externamente.

---

## G

**Gray — ver Código Gray estándar**

---

## I

**Inconsistencia entre preguntas**
Condición en la que dos agrupaciones distintas sobre el mismo conjunto de señales devuelven respuestas diferentes. No indica necesariamente cuál es correcta — indica que hay capas o relaciones internas que una sola perspectiva no logra capturar completamente. Es una forma de detección valiosa por sí misma.

---

## K

**K3 — Detector de fase impar**
Combinación de tres señales mediante operador XOR: K3 = s1 XOR s2 XOR s3. Si hay número impar de unos, el resultado es 1; si hay número par, es 0. Su propiedad fundamental: aunque dos señales se cancelen mutuamente, la tercera referencia independiente permite revelar que ocurrió un cambio. Es el detector mínimo que resiste la cancelación por compensación mutua.

---

## L

**Lectura selectiva**
Principio según el cual no es necesario observar el sistema en cada instante para conocer su estado. Si se conoce el patrón de comportamiento, basta con leer en los momentos o posiciones clave. Menos lecturas significan menos interferencia con el sistema observado y menos ruido acumulado.

---

## M

**Matriz de exploración**
Organización de un conjunto de señales en filas y columnas con el fin de compararlas sistemáticamente por pares. No es necesario recorrer todas las casillas: basta con la diagonal principal, la diagonal invertida y el triángulo inferior para obtener toda la información sin repeticiones.

**Mínimo impar de persistencia**
Principio estructural: con un número impar de referencias independientes, la cancelación completa de la señal es imposible por diseño. Con caminos pares, dos pueden ponerse de acuerdo para ocultar el cambio. Con caminos impares, al menos uno siempre revela que algo ocurrió. El 3 es el número mínimo con esta propiedad.

---

## O

**Operador**
Regla lógica que relaciona dos o más señales para producir una respuesta binaria. Los tres operadores fundamentales del sistema son XOR, XAND y Toffoli. Cada uno responde una pregunta distinta al mismo conjunto de valores.

---

## P

**Permutación**
Reordenamiento de qué señal ocupa qué posición de entrada, sin modificar las señales mismas ni el operador utilizado. Cambiar el orden de entrada no es reorganización pasiva: puede producir una respuesta diferente y, por tanto, constituye una pregunta nueva al mismo sistema.

**Pregunta**
Combinación específica de una agrupación de señales y un operador de relación. Cada pregunta devuelve una respuesta binaria. No hay pregunta "completa" por sí sola: solo el conjunto de respuestas a distintas preguntas independientes permite formar una imagen fiable del sistema.

---

## R

**Recursión**
Método de resolución en el cual un problema se descompone en versiones más pequeñas del mismo problema. Tiene dos elementos obligatorios: un caso base que se resuelve directamente sin ayuda, y un paso recursivo que reduce el problema y vuelve a aplicar el mismo procedimiento. A diferencia de la repetición simple, permite volver atrás, probar caminos alternativos y reconstruir la solución desde los niveles más pequeños hacia afuera.

**Respuesta inesperada**
Condición de detección en la que el sistema devuelve un valor distinto al que se esperaba en un estado estable conocido. No es un error del sistema — es información de que algo ha cambiado respecto a la referencia establecida.

---

## T

**Toffoli (Puerta de Toffoli)**
Puerta lógica reversible con dos entradas de control y una entrada objetivo. Solo cuando AMBOS controles están activos (valor 1), invierte el valor del objetivo. En cualquier otro caso, todos los valores pasan sin cambio. A diferencia de XOR, no detecta diferencia general — detecta consenso. Es reversible: la salida contiene toda la información de la entrada, por lo que la operación puede deshacerse sin pérdida.

**Triángulo inferior**
En una matriz de señales, es la zona debajo de la diagonal principal. Contiene cada par de señales comparadas exactamente una vez. La zona superior es idéntica pero invertida — recorrerla sería repetir el mismo trabajo sin información nueva. Es donde se observan todas las relaciones locales entre pares únicos.

---

## V

**Visible (componente visible)**
Parte externa y directamente observable de un sistema. Es lo que se mide en una lectura simple. Por sí sola es insuficiente para describir el sistema completo, ya que no revela su estado interno de fase. Dos sistemas pueden coincidir en su componente visible y diferir completamente en su comportamiento interno.

---

## X

**XAND / XNOR — Detector de alineación**
Operador lógico que devuelve 1 cuando ambas entradas tienen el mismo valor, y 0 cuando son distintos. Responde a la pregunta: ¿siguen iguales? Es la operación complementaria de XOR.

**XOR — Detector de diferencia**
Operador lógico que devuelve 1 cuando las entradas tienen valores distintos, y 0 cuando son iguales. Es conmutativo y asociativo: el orden no altera el resultado. Responde a la pregunta: ¿han cambiado respecto el uno al otro? Su limitación principal: si ambas señales cambian en direcciones opuestas, XOR da 0 y oculta el cambio real que ocurrió.

---

Glosario Extenso — Sistema ZypyZape
11 de noviembre de 2026 — España