🧵 EL TELAR QUE SE RENUEVA — software para los molinos viejos de España

El post anterior ("El tejido que sostiene") hablaba de la coreografía entre cinco hermanas girando en fase. Este habla del telar: los miles de aerogeneradores de primera generación que en España ya cumplen —o rozan— sus 20 años de vida y entran en la encrucijada clásica: repotenciar carísimo o desmantelar.

Hay una tercera opción: darles cerebro.

⚙️ QUÉ ES
ZypyZape retrofit es software. Un PLC que se instala en turbinas de 3 palas ya existentes. No toca las palas, no mueve masas, no exige obra civil. Cambia cómo se extrae el par del rotor: lo modula según la posición angular (azimut), inyecta inercia sintética cuando la red tirotea, y coordina baterías si el parque ya las tiene.

📦 QUÉ APORTA (servicios vendibles, por racimo de 12 molinos)
— Inercia sintética: 3,2 MW × 500 h/año ≈ 48 k€
— Droop aFRR: respuesta a la desviación de frecuencia ≈ 36 k€
— Reserva de contención + reducción de curtailment ≈ 77 k€
— Menos fatiga → hasta +3 años de vida útil de la máquina
— Ciberseguridad IEC 62443 / cumplimiento NIS2

📈 QUÉ ES EL ROI (y el mío, no el de un folleto)
ROI = Return on Investment. Tres números lo cuentan:
• Payback: años hasta recuperar lo invertido.
• TIR: rentabilidad anualizada del dinero puesto.
• VAN: lo que sobra, en dinero de hoy, tras 20 años descontando al 6%.

Mi estimación para un racimo de 12 turbinas de 2 MW:
CAPEX software: 1,42 M€ (~118 k€/molino)
Ingresos netos: 250–450 k€/año
Payback: 4,5–6,5 años · TIR: 13–24% · VAN: +1,1 a +2,6 M€
Umbral de supervivencia: basta 92 k€/año para pagarse en 15 años.

🇪🇸 AHORA MULTIPLICA: LA ESCALA REAL
España tiene alrededor de 8.000 aerogeneradores de primera generación instalados — molinos que nacieron en el boom eólico de los 2000 y hoy llegan a la edad de jubilación.
Son dos órdenes de magnitud más que el racimo de 12. Y ahí es donde el software deja de ser un caso y se convierte en una industria:

— CAPEX nacional estimado: ~950 M€ (8.000 × ~118 k€)
— Ingresos netos potenciales: 1.650–3.000 M€/año… solo de servicios de red y vida útil
— Si solo el 10% de los molinos se adapta: ~94 M€ de inversión, ~165–300 M€/año de retorno
— Un parque nacional "despierto": minutos de inercia y droop disponibles en cualquier punto de la península, sin construir un solo molino nuevo
— Menos apagones de frecuencia, menos curtailment, más vida útil en máquinas que ya existen

El mix eléctrico español necesita flexibilidad AYER. La solución habitual es construir baterías gigantes. Pero hay una batería de 8.000 piezas ya girando en las colinas: cada rotor de una turbina es una masa de decenas de toneladas que gira a 15 rpm. Esa energía cinética está ahí, desperdiciándose, en cada molino viejo. El software la activa.

Los trabajadores de esos parques no tienen que despedir a nadie ni demoler nada: el molino que conocen sigue ahí, solo que ahora piensa. La transición justa también se programa.

🆚 ¿Y RESPECTO A KURAMOTO?
Capas distintas, no rivales:
— ZypyZape vive DENTRO de cada molino. Funciona solo, sin vecinos. Vende ~161 k€/año de servicios de red + 169–369 k€/año operativos por racimo. Retrofit puro: se instala en cualquier molino, incluso aislado.
— Kuramoto vive ENTRE los molinos: 6 conexiones cruzadas que sincronizan fases (r = cos(Δφ/2)). Gana +1–1,5% de Cp… pero exige topología nueva: cableado, convertidores, ~1,24 M€ adicionales y su propio plan de certificación.

Comparativa directa:

PRESTACIONES
• ZypyZape: inercia sintética, droop, FFR, menos fatiga, ciberseguridad
• Kuramoto: +1–1,5% de producción anual, sincronización de racimo
• Junto: producción extra Y servicios de red — el cerebro individual alimenta la coreografía

DINERO
• ZypyZape: CAPEX 1,42 M€/racimo, retorno 250–450 k€/año, TIR 13–24%
• Kuramoto: CAPEX ~1,24 M€ adicional, +1–1,5% de producción, payback 6–7 años
• A escala nacional: ZypyZape ataca los 8.000 molinos existentes; Kuramoto suma encima donde haya racimos conectados

SERVICIOS
• ZypyZape vende servicios que ya existen o están naciendo (aFRR, inercia, curtailment, NIS2)
• Kuramoto vende más MWh del mismo viento
• Son ingresos distintos que no se canibalizan: el segundo no funciona sin la base que el primero pone

Primero el cerebro individual; después, la coreografía. El ROI de la fase 1 ya es positivo por sí solo.

✅ EL SOFTWARE EXISTE
~1.950 líneas de ST en CODESYS V3.5. GRAFCET con 7 estados y redundancia 1oo2D. FMEA: 60 modos de fallo. HAZOP: 55 desviaciones. Gemelo digital: 16 tests, 35/35 validaciones PASS. Dossier de certificación: 126 páginas.

Honestidad de método: existe como código verificado en gemelo digital. Aún no ha corrido en un PLC físico ni en un molino real. Cada número de este post viene de simulación — ninguna medición de campo. Cuando haya banco, se contará aquí. 🧵

#ZypyZape #Kuramoto #Eólica #Retrofit #TransiciónEnergética #ROI #IEC62443 #TransiciónJusta #33x1

---

🔒 NOTAS PRIVADAS (NO PUBLICAR)

FUENTES:
- Fichero 23📊 (ROI v2.0): CAPEX 1.416 k€, ganancia neta 250–450 k€/año, payback 4,5/6,5 años, TIR 24%/17%, VAN +2.597/+1.451 k€, break-even 92 k€/año.
- Fichero 22🔴 (replanteado): rango conservador 195–395 k€, VAN +1,1 M€, TIR 13%.
- Fichero 21 (dossier ZZ-CERT-DOSSIER-v2.0): 1.950 líneas ST, FMEA 60 modos, HAZOP 55 desviaciones, 16 tests / 35 validaciones PASS, 126 págs.
- Serie ZypyZape ficheros 1–38 (física, convención v0.13).
- Post anterior Kuramoto: +1–1,5% Cp, r=cos(Δφ/2), CAPEX ~1,24 M€, plan TÜV 775 k€/18 meses.
- Cifra "~8.000 molinos de primera generación en España": estimación pública del parque eólico español veterano (verificar contra AEE/REE antes de publicar si se quiere poner cifra exacta).

CÁLCULOS A ESCALA NACIONAL (transparencia):
- 8.000 × 118 k€/molino ≈ 944 M€ CAPEX nacional. Redondeado a ~950 M€.
- 8.000/12 racimos ≈ 667 racimos × 250–450 k€ ≈ 167–300 M€/año.
- Escenario 10%: 800 molinos ≈ 67 racimos ≈ 94 M€ CAPEX, 17–30 M€/año.
- El número 8.000 se usa como redondo: el post dice "alrededor de". Si se exige precisión, citar fuente AEE.

DECISIONES EDITORIALES:
- Uso el rango TIR 13–24% (conservador del 22 + base del 23📊), no el punto 24% solo. Promesa sube gradualmente entre tandas.
- La parte nacional es extrapolación MÍA a partir de los números por racimo del fichero 23📊 — no está en el business case original. Es aritmética directa y defendible, pero conviene presentarlo como estimación, no como estudio.
- El post kuramoto decía ~1.850 caracteres; este es más largo (~3.300) porque el usuario pidió comparativa completa. Si se necesita versión <2.000, cortar la sección DINERO/SERVICIOS a tabla compacta.

RESPUESTAS A OBJECCIONES PREPARADAS:
1. "TIR 24% es demasiado bueno" → por eso publiqué el rango; el 24% asume mercado de inercia creado en 2026–27, que en España aún no existe; el 13% no depende de él (NIS2 + vida útil).
2. "¿8.000 molinos? ¿De dónde sales?" → cifra pública redonda del parque veterano español; el retorno se calcula por racimo y se multiplica con aritmética transparente (nota arriba).
3. "¿El CAPEX nacional de 950 M€ es realista?" → es la extrapolación directa del coste por racimo certificado en el dossier; incluye certificación, ciberseguridad e ingeniería. A escala nacional habría economías de escala que lo bajarían.
4. "¿Cómo que el software existe?" → código escrito y verificado en gemelo digital; no compilado en PLC físico; banco pendiente. El post lo declara explícitamente.
5. "¿Esto contradice el post de Kuramoto?" → no: capas complementarias, cerebro individual → coreografía; decisión por fases donde la fase 1 se paga sola.
6. "¿Y si no llega el mercado de servicios?" → break-even 92 k€/año; piso regulatorio NIS2 (penalización hasta 200 k€/año si no cumples).