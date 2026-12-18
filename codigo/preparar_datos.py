"""Crea datos/hogares_educacion.csv.gz a partir de concentradohogar.dta (ENIGH 2024, INEGI).

Sólo se ejecuta si se quiere rehacer el extracto: coloque concentradohogar.dta en datos/.
El extracto conserva todos los hogares y sólo las columnas que usa el proyecto.
"""
from pathlib import Path
import pandas as pd

DATOS = Path(__file__).resolve().parent.parent / "datos"
columnas = ["folioviv", "foliohog", "upm", "factor", "tam_loc", "sexo_jefe", "edad_jefe",
            "educa_jefe", "menores", "p12_64", "p65mas", "ing_cor", "becas", "educacion", "educa_espa"]

df = pd.read_stata(DATOS / "concentradohogar.dta", columns=columnas, convert_categoricals=False)
df.to_csv(DATOS / "hogares_educacion.csv.gz", index=False)
print("Hogares guardados:", len(df))
