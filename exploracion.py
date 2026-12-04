import pandas as pd

print("Iniciando análisis de datos SOAT")

df = pd.read_csv("Data/VEHICULOS_INVOLUCRADOS_EN_UN_ACCIDENTE_DE_TRANSITO_LEY_2251-2022_20261123.csv")

print(df.head())

print(df.shape)

print(df.columns)

print(df["DEPARTAMENTO_ACCIDENTE"].value_counts())

print(df["GRAVEDAD_ACCIDENTE"].value_counts())

heridos = df[df["GRAVEDAD_ACCIDENTE"] == "CON HERIDOS"]

print(heridos.shape)

print(heridos["DEPARTAMENTO_ACCIDENTE"].value_counts())

print(df.dtypes)

print(df["FECHA_ACCIDENTE"].head(10))

print(df["FECHA_ACCIDENTE"].str.len().value_counts())

print(df["FECHA_ACCIDENTE"].unique())

print(df["FECHA_ACCIDENTE"].unique().tolist())

df["FECHA_ACCIDENTE"] = pd.to_datetime(
    df["FECHA_ACCIDENTE"],
    format= "%m/%Y"
)

print(df["FECHA_ACCIDENTE"].dtype)
print(df["FECHA_ACCIDENTE"].head())

df["ANIO_ACCIDENTE"] = df["FECHA_ACCIDENTE"].dt.year

print(df[["FECHA_ACCIDENTE", "ANIO_ACCIDENTE"]].head())

print(df["ANIO_ACCIDENTE"].value_counts().sort_index())

registros_2025 = df[df["ANIO_ACCIDENTE"]  == 2025]
print(registros_2025["FECHA_ACCIDENTE"].value_counts().sort_index())

registros_2024 = df[df["ANIO_ACCIDENTE"] == 2024]
print(registros_2024["FECHA_ACCIDENTE"].value_counts().sort_index())

julio_2024 = df[df["FECHA_ACCIDENTE"] == "2024-07-01"]
print(julio_2024["AUTORIDAD_DE_TRANSITO"].value_counts().head(10))

medellin_2024 = registros_2024[
    registros_2024["AUTORIDAD_DE_TRANSITO"]  == "STRIA DE TTOyTTE MEDELLIN"
]

print(medellin_2024["FECHA_ACCIDENTE"].value_counts().sort_index())

print(julio_2024.duplicated().sum())

medellin_julio = julio_2024[
    julio_2024["AUTORIDAD_DE_TRANSITO"] == "STRIA DE TTOyTTE MEDELLIN"
]
print(medellin_julio.duplicated().sum())

print(medellin_2024.groupby("FECHA_ACCIDENTE").apply(
    lambda grupo: grupo.duplicated().sum(),
    include_groups=False
))

print(medellin_julio.value_counts().head(5))

medellin_junio = medellin_2024[
    medellin_2024["FECHA_ACCIDENTE"] == "2024-06-01"
]
print(medellin_junio.value_counts().head(5))

cundinamarca = df[
    df["DEPARTAMENTO_ACCIDENTE"] == "CUNDINAMARCA"

]

print(cundinamarca["MUNICIPIO_ACCIDENTE"].value_counts().head(15))

cundinamarca_heridos = cundinamarca[
    cundinamarca["GRAVEDAD_ACCIDENTE"] == "CON HERIDOS"
]
print(cundinamarca_heridos.shape)

cundinamarca_heridos = cundinamarca[
    cundinamarca["GRAVEDAD_ACCIDENTE"] == "CON HERIDOS"
]
print(cundinamarca_heridos["MUNICIPIO_ACCIDENTE"].value_counts().head(10))

cundinamarca_heridos_2025 = cundinamarca_heridos[
    cundinamarca_heridos["ANIO_ACCIDENTE"] == 2025

]
print(cundinamarca_heridos_2025.shape)

print(cundinamarca_heridos_2025["MUNICIPIO_ACCIDENTE"].value_counts())

poblacion = pd.ExcelFile("Data/PPED-AreaMun-2018-2042_VP.xlsx")

print(poblacion.sheet_names)

df_poblacion = pd.read_excel(
    poblacion,
    sheet_name="PobMunicipalxÁrea"

)

print(df_poblacion.head())

print(df_poblacion.head(12))

df_poblacion = pd.read_excel(
    poblacion,
    sheet_name="PobMunicipalxÁrea",
    header=7
)

print(df_poblacion.head())

print(df_poblacion.columns.tolist())

print(df_poblacion.dtypes)

print(df_poblacion.isna().sum())

print(df_poblacion[df_poblacion["TOTAL"].isna()])

df_poblacion_limpio = df_poblacion.dropna(subset=["TOTAL"])
print(df_poblacion_limpio.isna().sum())

print(df_poblacion_limpio.shape)

print(df_poblacion_limpio["AÑO"].unique())

poblacion_2025 = df_poblacion_limpio[
    df_poblacion_limpio["AÑO"] == 2025
]

print(poblacion_2025.shape)

print(poblacion_2025["ÁREA GEOGRÁFICA"].unique())

poblacion_total_2025 = poblacion_2025[
    poblacion_2025["ÁREA GEOGRÁFICA"] == "Total" 

]
print(poblacion_total_2025.shape)

print(poblacion_total_2025["DPNOM"].unique())

poblacion_cundinamarca_2025 =poblacion_total_2025[
    poblacion_total_2025["DPNOM"] == "Cundinamarca"
]
print(poblacion_cundinamarca_2025.shape)

print(poblacion_cundinamarca_2025["DPMP"].unique())

print(
    poblacion_cundinamarca_2025[
        poblacion_cundinamarca_2025["DPMP"].isin(
            ["Chía", "Cajicá", "Funza", "Mosquera"]
        )

    ] [["DPMP", "TOTAL"]]
)

tasa_cajica = (175/122811 )* 100000

print(tasa_cajica)

tasa_chia = (176/173728) * 100000

print(tasa_chia)

tasa_funza = (75/122260) * 100000

print(tasa_funza)

tasa_mosquera = (138/179940) * 100000

print(tasa_mosquera)

mosquera_2025 = cundinamarca_heridos_2025[
    cundinamarca_heridos_2025["MUNICIPIO_ACCIDENTE"] == "MOSQUERA"


]

print(mosquera_2025.shape)

registros_mosquera = mosquera_2025.shape[0]

print(registros_mosquera)

poblacion_mosquera = poblacion_cundinamarca_2025[
    poblacion_cundinamarca_2025["DPMP"] == "Mosquera"
]

print(poblacion_mosquera[["DPMP", "TOTAL"]])

habitantes_mosquera = poblacion_mosquera["TOTAL"].iloc[0]

print(habitantes_mosquera)

tasa_mosquera = (registros_mosquera/habitantes_mosquera) * 100000

print(tasa_mosquera)

print(round(tasa_mosquera, 2))

cajica_2025 = cundinamarca_heridos_2025[
    cundinamarca_heridos_2025["MUNICIPIO_ACCIDENTE"] == "CAJICA"

]

print(cajica_2025.shape)

registros_cajica =cajica_2025.shape[0]

print(registros_cajica)

poblacion_cajica = poblacion_cundinamarca_2025[
    poblacion_cundinamarca_2025["DPMP"] == "Cajicá"
]

print(poblacion_cajica[["DPMP", "TOTAL"]])

habitantes_cajica = poblacion_cajica["TOTAL"].iloc[0]

print(habitantes_cajica)

tasa_cajica = (registros_cajica/habitantes_cajica) * 100000


print(round(tasa_cajica, 2))

print(len(poblacion_cajica))

chia_2025 = cundinamarca_heridos_2025[
    cundinamarca_heridos_2025["MUNICIPIO_ACCIDENTE"] == "CHIA"

]

print(chia_2025.shape)

registros_chia = chia_2025.shape[0]

print(registros_chia)

poblacion_chia = poblacion_cundinamarca_2025[
    poblacion_cundinamarca_2025["DPMP"] == "Chía"
]

print(poblacion_chia [["DPMP", "TOTAL" ]])

habitantes_chia = poblacion_chia["TOTAL"].iloc[0]


print(habitantes_chia)

tasa_chia = (registros_chia/habitantes_chia) * 100000

print(tasa_chia)

print(round(tasa_chia, 2))

funza_2025 = cundinamarca_heridos_2025[
    cundinamarca_heridos_2025["MUNICIPIO_ACCIDENTE"] == "FUNZA"
]

print(funza_2025.shape)

registros_funza = funza_2025.shape[0]

print(registros_funza)

poblacion_funza = poblacion_cundinamarca_2025[
    poblacion_cundinamarca_2025["DPMP"] == "Funza"
]

print(poblacion_funza[["DPMP", "TOTAL"]])

habitantes_funza = poblacion_funza["TOTAL"].iloc[0]

print(habitantes_funza)

tasa_funza = (registros_funza/habitantes_funza) * 100000

print(tasa_funza)

print(round(tasa_funza, 2))

municipio_funza = {
    "nombre": "Funza",
    "registros": registros_funza,
    "habitantes": habitantes_funza,
    "tasa": tasa_funza
}

print(municipio_funza)


municipio_cajica = {
    "nombre": "Cajicá",
    "registros": registros_cajica,
    "habitantes": habitantes_cajica,
    "tasa": tasa_cajica
}

print(municipio_cajica)

municipio_chia = {
    "nombre": "Chía",
    "registros": registros_chia,
    "habitantes": habitantes_chia,
    "tasa": tasa_chia
}

print(municipio_chia)

municipio_mosquera = {
    "nombre": "Mosquera",
    "registros": registros_mosquera,
    "habitantes": habitantes_mosquera,
    "tasa": tasa_mosquera
}

print(municipio_mosquera)

df_comparativo = pd.DataFrame([
    municipio_cajica,
    municipio_chia,
    municipio_mosquera,
    municipio_funza

])

print(df_comparativo)

df_ordenado = df_comparativo.sort_values(
    by="tasa",
    ascending=False
)
print(df_ordenado)

df_ordenado = df_ordenado.reset_index(drop=True)

print(df_ordenado)

df_ordenado["tasa"] = df_ordenado["tasa"].round(2)

print(df_ordenado)

df_ordenado.to_csv(
    "reports/comparativo_municipios_2025.csv",
    index=False
)
print(df_ordenado.to_markdown(index=False))

with open("reports/comparativo_2025.md", "w", encoding="utf-8") as archivo:
    archivo.write("# Comparación de municipios — 2025\n\n")
    archivo.write(df_ordenado.to_markdown(index=False))


    municipios = [
    "CAJICA",
    "CHIA",
    "MOSQUERA",
    "FUNZA",
    "SOACHA",
    "MADRID",
    "FACATATIVA",
    "COTA",
    "ZIPAQUIRA",
    "TOCANCIPA",
    "SOPO",
    "TENJO"
]

print(len(municipios))

for municipio in municipios:
    datos_municipio = cundinamarca_heridos_2025[
         cundinamarca_heridos_2025["MUNICIPIO_ACCIDENTE"] == municipio
         
    ]

    print(municipio,datos_municipio.shape[0])


print(
    df[df["MUNICIPIO_ACCIDENTE"] == "TOCANCIPA"].shape[0]
)


tocancipa = df[df["MUNICIPIO_ACCIDENTE"] == "TOCANCIPA"]

print(tocancipa["ANIO_ACCIDENTE"].value_counts())

print(poblacion_cundinamarca_2025[["DPMP", "TOTAL"]])



poblacion_seleccionada = poblacion_cundinamarca_2025[
    poblacion_cundinamarca_2025["DPMP"].isin(
        ["Cajicá", "Chía", "Mosquera", "Funza"]
    )
]

print(poblacion_seleccionada[["DPMP", "TOTAL"]])