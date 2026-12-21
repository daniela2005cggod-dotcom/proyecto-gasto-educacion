# ¿Cómo cambia el gasto en educación cuando el hogar tiene más ingreso?
Econometría I — Facultad de Ciencias, UNAM · Semestre 2027-I · Profesor: Benjamín Oliva Vázquez

Alumna: Daniela Colorado Gruintal

## Pregunta empírica
Según la ENIGH 2024, en los hogares de México ¿cuánto mayor es el gasto trimestral en educación cuando el ingreso corriente aumenta, y cuánto de esa diferencia se debe a que ahora más hogares gastan y cuánto a que gastan más los que ya gastaban?

## Datos
| | |
|---|---|
| Fuente | INEGI, ENIGH 2024, tabla `concentradohogar` ([Reporte de resultados](https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2025/enigh/ENIGH2024_RR.pdf)) |
| Archivo | `datos/hogares_educacion.csv.gz` (lo genera `codigo/preparar_datos.py`) |
| Unidad de observación | Hogar |
| N | 91,414; se usan 91,408 (6 reportan ingreso de cero) |
| Periodo | 2024 |

| Variable | Significado | Unidades |
|---|---|---|
| `educacion` | Gasto en educación | pesos al trimestre |
| `ing_cor` | Ingreso corriente | pesos al trimestre |
| `educa_jefe` | Escolaridad del jefe del hogar | categorías 01–11 |
| `sexo_jefe`, `edad_jefe` | Sexo y edad del jefe | categoría, años |
| `menores`, `p12_64`, `p65mas` | Integrantes de 0–11, 12–64 y 65 o más | personas |
| `becas` | Ingreso por becas | pesos al trimestre |
| `tam_loc` | Tamaño de localidad (4 = menos de 2,500 habitantes) | categoría |
| `upm`, `factor` | Unidad primaria de muestreo, factor de expansión | |

## Modelo y estimador
Sea `y` el gasto en educación (miles de pesos) y `x` el logaritmo del ingreso y los controles. El 63.5 % de los hogares tiene `y = 0`.

1. Tobit: `y = max(0, x'β + ε)`, `ε ~ N(0, σ²)`, por máxima verosimilitud.
2. Modelo de dos partes: probit para `P(y > 0 | x)` y MCO de `ln y` sobre `x` en los hogares con `y > 0`.

Errores estándar agrupados por `upm`, porque los hogares de una misma unidad de muestreo comparten entorno y oferta educativa. En los modelos no lineales se reportan efectos marginales promedio. MCO con toda la muestra se muestra sólo como referencia. Las regresiones no usan el factor de expansión.

## Estrategia de identificación
El trabajo es descriptivo. Lo que se mide es cómo cambia `educacion` con `ln(ing_cor)` entre hogares con la misma escolaridad, sexo y edad del jefe, número de integrantes por grupo de edad y condición rural. No es el efecto de dar más dinero a un hogar.

Por qué no es causal. `ing_cor` puede estar relacionado con cosas que no observamos y que también mueven `educacion`: la riqueza acumulada, el interés de la familia por los estudios y la oferta de escuelas privadas cercanas. Además, `ing_cor` incluye `becas`, que sólo recibe un hogar con estudiantes, y un hogar con gastos escolares puede trabajar más para cubrirlos. Además de que hacer trabajos causales es más difícil y requiere de más rigidez en los datos.

Supuestos estadísticos y evidencia:

| Supuesto | Qué lo pondría en duda | Evidencia |
|---|---|---|
| Las becas no generan la asociación | `becas` es parte de `ing_cor` | Al restarlas, la elasticidad total pasa de 0.671 a 0.664 |
| La asociación no se debe sólo a hogares sin niños | Muchos ceros son hogares sin estudiantes | En hogares con menores de 12 es 0.689 |
| Las características del hogar importan | Ingreso ligado a composición y escolaridad | Sin controles sube a 1.076: los controles sí cambian el resultado |
| Varianza constante de `ln y` | Que cambie con el ingreso | Se rechaza (Breusch-Pagan, LM = 210.4). Por eso se interpreta como gasto típico, no promedio |
| Sin selección por no observables (ρ = 0) | Que lo que hace gastar también haga gastar más | No se prueba: no hay una restricción de exclusión creíble para Heckman |

## Signos esperados y signos estimados

Esta tabla se escribió antes y después de ver los resultados.

| Variable | Signo esperado y razón | Probit (gastar) | Monto (ln gasto) | ¿Coincide? |
|---|---|---|---|---|
| Ingreso (log) | + : con más ingreso el hogar puede pagar colegiaturas, útiles y transporte | + | + | Sí |
| Jefe con preparatoria o más | + : hogares con jefes más educados suelen valorar más la educación | + | + | Sí |
| Jefa mujer | + : la literatura reporta mayor esfuerzo educativo en hogares con jefatura femenina (Rosas-Medina, 2024) | + | + | Sí |
| Edad del jefe | − : jefes mayores tienen menos hijos en edad escolar | − | ≈ 0 | Sólo en la participación |
| Menores de 12 | + : hay hijos que estudian | + | − | Sólo en la participación |
| Integrantes de 12 a 64 | + : incluye jóvenes en bachillerato y universidad, que cuestan más | + | + | Sí |
| Integrantes de 65 o más | 0 o − : no estudian, y ocupan parte del ingreso | + (pequeño) | − | Sólo en el monto |
| Localidad rural | − : menor ingreso y menos oferta de escuelas privadas | − | − | Sí |

**Lo que no coincidió.**
- Los menores de 12 aumentan la probabilidad de gastar, pero se asocian con un monto menor. Una posible razón, que no probamos, es que los hogares con muchos niños pequeños tienen gastos escolares de primaria, que suelen ser menores. No observamos la edad de quienes estudian.
- Los integrantes de 65 o más tienen un efecto pequeño y positivo en la participación, que no esperábamos y no exploramos.
- La edad del jefe sólo importa para gastar o no, no para cuánto se gasta.
  
## Comparación con la literatura

Rosas-Medina (2024) estima curvas de Engel con la ENIGH 2020 usando un Tobit sobre el logaritmo del gasto educativo y concluye que la educación es un bien de lujo en México (elasticidad mayor a 1, que baja hacia 1 en los hogares de mayores ingresos).

Signos. Coinciden con los que reporta ese artículo:

| Variable | Signo en Rosas-Medina (2024) | Nuestro probit (gastar) | Nuestro monto (ln gasto) |
|---|---|---|---|
| Ingreso | + | + | + |
| Escolaridad del jefe | + | + | + |
| Jefa mujer | + | + | + |
| Edad del jefe | − | − | ≈ 0 |
| Tamaño del hogar | + | + (menores y de 12 a 64) | − con menores, + de 12 a 64 |

Magnitud: no coincide. Nuestra elasticidad total es 0.67, menor que 1, lo que sugeriría un bien de necesidad. Posibles explicaciones, que no probamos todas:
1. Ellos estiman un Tobit sobre el logaritmo del gasto. En nuestros datos el Tobit atribuye 65.7% del efecto a la participación, cuando el modelo de dos partes da alrededor de 14%, y predice mal la proporción que gasta (sección 10 del cuaderno). Un Tobit puede inflar la elasticidad.
2. Ellos usan ingreso per cápita y tamaño del hogar. Nosotros usamos ingreso total y controlamos por integrantes por grupo de edad. Sin controles, nuestra elasticidad sube a 1.076 (cuadro de sensibilidad), así que el resultado depende de esa especificación.
3. Usan 2020 y no 2024, recortan 5% de la distribución del ingreso y sólo jefes de 25 a 65 años.

Por estas diferencias, no consideramos que los resultados se contradigan, sino que no son comparables directamente.

## Resultados principales
El gasto típico es la media geométrica entre quienes gastan, multiplicada por la probabilidad de gastar.

1. Un aumento en el ingreso de 1% se asocia con un gasto típico en educación 0.67% mayor (IC 95%: 0.64 a 0.70). Para el gasto promedio la elasticidad podría ser distinta, porque la varianza del error cambia con el ingreso.
2. En pesos: un ingreso 10% mayor se asocia con un gasto típico 6.6% mayor, unos 156 pesos sobre un promedio de 2,368.
3. La mayor parte viene del monto: elasticidad de 0.575 (0.551 a 0.600) entre quienes ya gastan, frente a 0.095 (0.080 a 0.110) en la probabilidad de gastar.

![Gasto en educación por decil de ingreso](resultados/figura_deciles.png)

La figura muestra, que del decil 1 al 10 suben tanto la proporción de hogares que gasta como el gasto de quienes gastan.

## Por qué el modelo de dos partes y no otro
- MCO con los ceros no respeta que el gasto no puede ser negativo.
- Tobit atribuye 65.7% del efecto a la participación, predice que gasta el 31.0% (se observa 36.5%) y un gasto medio de 2,978 pesos (se observa 2,368). Además, `menores` tiene coeficiente positivo en el probit (0.425) y negativo en el monto (−0.074), ambos con errores estándar pequeños, el Tobit obliga a que tengan el mismo signo.
- Regresión truncada en niveles para el monto: no da una estimación útil (sigma de 41,467 miles de pesos).
- Heckman: requiere una variable que afecte gastar pero no cuánto, y no la tenemos.

## Verificación
| Qué se comprueba | Cómo | Resultado |
|---|---|---|
| Resultado principal (dos partes) | Segunda implementación: verosimilitud del probit escrita a mano, efecto marginal con su fórmula y MCO con ecuaciones normales | Participación 0.095444 y monto 0.575180 en ambas; diferencia menor a 0.000001 |
| Tobit | Implementación propia contra `tobit.py` del curso | Diferencia máxima 0.006 (tolerancia 0.02) |
| Descomposición de McDonald y Moffitt | Identidad: suma de canales igual a β·Φ promedio | Ambas 1.1221 |
| Lectura de datos y factor de expansión | [Reporte del INEGI](https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2025/enigh/ENIGH2024_RR.pdf) | Ingreso 77,863.8 contra 77,864; educación y esparcimiento 4,592.8 contra 4,593 |

## Limitaciones
No se sabe cuántos integrantes estudian y los grupos de edad son amplios. Las regresiones no usan el factor de expansión, así que describen a los hogares de la muestra, no a todos los de México. La elasticidad del gasto promedio no se estima.

## Cómo reproducir
Con Python 3.12:

```
git clone https://github.com/daniela2005cggod-dotcom/proyecto-gasto-educacion
cd proyecto-gasto-educacion
pip install -r requirements.txt
cd codigo
jupyter nbconvert --to notebook --execute --inplace 01_gasto_educacion.ipynb
```

El cuaderno escribe los cuadros y la figura en `resultados/`. No hay aleatoriedad.
`preparar_datos.py` sólo hace falta para rehacer el extracto a partir de `concentradohogar.dta`.

## Declaración de uso de IA
Usé Claude para ayudarme con partes del código, que me ayudara a encontrar con mayor rapidez las cifras a destacar entre mi trabajo y los resultados del INEGI, que le diera un formato más formal al documento, y a redactar mejor. Los números salen de ejecutar el código. Si bien me ayudó mucho hubieron momentos donde no me daba exactamente lo que necesitaba de acuerdo a la rúbrica de evaluación.

## Contribuciones
Realicé el trabajo completo de manera independiente.

## Referencias
- INEGI (2025). Reporte de resultados de la ENIGH 2024.
- INEGI (2025). Encuesta Nacional de Ingresos y Gastos de los Hogares (ENIGH) 2024, base de datos «concentradohogar». https://www.inegi.org.mx/programas/enigh/nc/2024/default.html#microdatos. Consultado el 03/12/2026.
- INEGI (2025). Descripción de la base de datos ENIGH 2024 (diccionario de variables). https://www.inegi.org.mx/contenidos/programas/enigh/nc/2024/microdatos/889463924494.pdf
- Notas de Clase de Econometría I.
- Rosas-Medina, P. I. (2024). Entre necesidades y lujos: el gasto educativo de los hogares en México. Revista Mexicana de Investigación Educativa, 29(102), 631-655. https://scielo.org.mx/pdf/rmie/v29n102/1405-6666-rmie-29-102-631.pdf
