# Ficha de especificación

**1. Pregunta.** ¿Cuánto mayor es el gasto en educación de un hogar cuando su ingreso es mayor, y cuánto se debe a participar o al monto?

**2. Datos.** INEGI, ENIGH 2024, `concentradohogar`; extracto en `datos/hogares_educacion.csv.gz` (se lee con `pandas.read_csv`). Unidad: hogar. N esperado: 91,414.

| Variable | Significado | Uso |
|---|---|---|
| `educacion` | Gasto trimestral en educación, pesos | dependiente |
| `ing_cor` | Ingreso corriente trimestral, pesos | en logaritmo |
| `educa_jefe` | Escolaridad del jefe | dummies: 07–08 preparatoria; 09–11 profesional o más |
| `sexo_jefe`, `edad_jefe` | Sexo y edad del jefe | `jefa_mujer` = 1 si es 2 |
| `menores`, `p12_64`, `p65mas` | Integrantes por grupo de edad | controles |
| `tam_loc` | Tamaño de localidad | `rural` = 1 si es 4 |
| `becas` | Ingreso por becas | sensibilidad |
| `upm`, `factor` | Muestreo | agrupar errores; descriptivos y sensibilidad |

**3. Modelo.** Gasto en educación (miles de pesos al trimestre) contra: ln(ingreso), jefe con preparatoria, jefe con profesional o más (base: secundaria o menos), jefa mujer, edad del jefe, integrantes de 0–11, 12–64 y 65+, localidad rural.
- Tobit con censura en cero, por máxima verosimilitud.
- Dos partes: probit (gastar o no) y MCO de ln(gasto) en quienes gastan.
- Errores estándar agrupados por `upm`.

**4. Qué se reporta.** Coeficientes y errores estándar, AME, descomposición de McDonald y Moffitt, elasticidad ingreso (participación, monto y total) con IC 95 %, predicho contra observado, diferencia en pesos, sensibilidad.

**5. Verificación.** Cifras del INEGI, dos implementaciones (dos partes y Tobit) e identidad de McDonald y Moffitt.

**6. Qué no hacer.** No usar lenguaje causal. No eliminar observaciones salvo ingreso cero (reportar cuántas).

**Nota.** La ficha se completó durante el trabajo: las pruebas de heterocedasticidad y de sensibilidad se agregaron después de las primeras estimaciones.
