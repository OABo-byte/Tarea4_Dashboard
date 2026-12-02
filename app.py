
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Configuración general del dashboard
st.set_page_config(
    page_title="Esperanza de vida mundial",
    page_icon="🌍",
    layout="wide"
)

# Estilo visual
sns.set_theme(style="whitegrid")

# Título principal
st.title("🌍 Esperanza de vida: análisis mundial")
st.subheader("Análisis de indicadores de salud y desarrollo (2000–2015)")

st.markdown("""
Este dashboard permite explorar la relación entre diferentes
indicadores sociales, económicos y sanitarios con la esperanza
de vida en distintos países.
""")







# Carga del conjunto de datos
@st.cache_data
def cargar_datos():
    df = pd.read_csv("Life Expectancy Data.csv")

    # Limpiar espacios innecesarios en los nombres de columnas
    df.columns = df.columns.str.strip()

    # Convertir las columnas principales a formato numérico
    df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
    df["Life expectancy"] = pd.to_numeric(
        df["Life expectancy"], errors="coerce"
    )
    df["Schooling"] = pd.to_numeric(
        df["Schooling"], errors="coerce"
    )

    return df


# Ejecutar la carga
try:
    df = cargar_datos()
except Exception as e:
    st.error(f"No fue posible cargar el archivo de datos: {e}")
    st.stop()


# Verificar que el conjunto de datos tenga las columnas necesarias
columnas_requeridas = [
    "Country",
    "Year",
    "Status",
    "Life expectancy",
    "Schooling"
]

columnas_faltantes = [
    columna for columna in columnas_requeridas
    if columna not in df.columns
]

if columnas_faltantes:
    st.error(f"Faltan estas columnas en el archivo: {columnas_faltantes}")
    st.stop()

st.success("Conjunto de datos cargado correctamente.")








# Barra lateral de filtros
st.sidebar.title("Filtros de exploración")

# Filtro por nivel de desarrollo
opciones_status = ["Todos"] + sorted(
    df["Status"].dropna().unique().tolist()
)

status_seleccionado = st.sidebar.selectbox(
    "Selecciona el nivel de desarrollo:",
    opciones_status
)

# Filtro por año
anio_min = int(df["Year"].min())
anio_max = int(df["Year"].max())

rango_anios = st.sidebar.slider(
    "Selecciona el rango de años:",
    min_value=anio_min,
    max_value=anio_max,
    value=(anio_min, anio_max),
    step=1
)

# Aplicar los filtros seleccionados
df_filtrado = df.copy()

if status_seleccionado != "Todos":
    df_filtrado = df_filtrado[
        df_filtrado["Status"] == status_seleccionado
    ]

df_filtrado = df_filtrado[
    (df_filtrado["Year"] >= rango_anios[0]) &
    (df_filtrado["Year"] <= rango_anios[1])
]

# Mostrar información de los filtros activos
st.sidebar.markdown("---")
st.sidebar.caption(
    f"Años seleccionados: {rango_anios[0]}–{rango_anios[1]}"
)
st.sidebar.caption(
    f"Nivel de desarrollo: {status_seleccionado}"
)







# Sección de exploración de datos
st.markdown("---")
st.header("1. Exploración de datos")

st.write(
    "Consulta los registros del conjunto de datos y observa "
    "cómo cambian las principales medidas según los filtros seleccionados."
)

# Calcular métricas sobre los datos filtrados
total_registros = len(df_filtrado)
esperanza_media = df_filtrado["Life expectancy"].mean()
esperanza_desviacion = df_filtrado["Life expectancy"].std()

# Mostrar las métricas principales
col1, col2, col3 = st.columns(3)

col1.metric(
    "Total de registros",
    f"{total_registros:,}"
)

col2.metric(
    "Esperanza de vida promedio",
    f"{esperanza_media:.2f} años"
    if pd.notna(esperanza_media) else "Sin datos"
)

col3.metric(
    "Desviación estándar",
    f"{esperanza_desviacion:.2f}"
    if pd.notna(esperanza_desviacion) else "Sin datos"
)

# Tabla de datos filtrados
st.subheader("Registros del conjunto de datos")

st.dataframe(
    df_filtrado,
    use_container_width=True,
    hide_index=True
)








# Sección de visualizaciones
st.markdown("---")
st.header("2. Visualizaciones")
st.write(
    "Explora el comportamiento de la esperanza de vida "
    "según el desarrollo de los países, la escolaridad y el año."
)

# Preparar dos columnas para organizar los gráficos
col1, col2 = st.columns(2)

# Gráfico 1: Frecuencia según nivel de desarrollo
with col1:
    st.subheader("Registros según nivel de desarrollo")

    conteo_status = df_filtrado["Status"].value_counts()

    fig1, ax1 = plt.subplots(figsize=(7, 5))
    sns.barplot(
        x=conteo_status.index,
        y=conteo_status.values,
        hue=conteo_status.index,
        palette="Blues",
        legend=False,
        ax=ax1
    )

    ax1.set_xlabel("Nivel de desarrollo")
    ax1.set_ylabel("Cantidad de registros")
    ax1.set_title("Cantidad de registros por nivel de desarrollo")
    plt.xticks(rotation=0)
    fig1.tight_layout()

    st.pyplot(fig1)
    plt.close(fig1)


# Gráfico 2: Escolaridad y esperanza de vida
with col2:
    st.subheader("Escolaridad y esperanza de vida")

    datos_escolaridad = df_filtrado.dropna(
        subset=["Schooling", "Life expectancy"]
    )

    fig2, ax2 = plt.subplots(figsize=(7, 5))

    sns.scatterplot(
        data=datos_escolaridad,
        x="Schooling",
        y="Life expectancy",
        hue="Status",
        palette="Set1",
        alpha=0.7,
        ax=ax2
    )

    ax2.set_xlabel("Años de escolaridad")
    ax2.set_ylabel("Esperanza de vida (años)")
    ax2.set_title("Relación entre escolaridad y esperanza de vida")
    fig2.tight_layout()

    st.pyplot(fig2)
    plt.close(fig2)


# Gráfico 3: Evolución de la esperanza de vida
st.subheader("Evolución de la esperanza de vida a través de los años")

promedio_anual = (
    df_filtrado.groupby("Year")["Life expectancy"]
    .mean()
    .dropna()
)

fig3, ax3 = plt.subplots(figsize=(12, 5))

sns.lineplot(
    x=promedio_anual.index,
    y=promedio_anual.values,
    marker="o",
    color="steelblue",
    ax=ax3
)

ax3.set_xlabel("Año")
ax3.set_ylabel("Esperanza de vida promedio (años)")
ax3.set_title("Evolución del promedio de esperanza de vida")
ax3.set_xticks(promedio_anual.index)
plt.xticks(rotation=45)
fig3.tight_layout()

st.pyplot(fig3)
plt.close(fig3)






# Sección de análisis estadístico
st.markdown("---")
st.header("3. Análisis estadístico")

st.write(
    "Se utiliza la prueba t de Welch para comparar la esperanza "
    "de vida promedio entre países desarrollados y países en desarrollo."
)

# Preparar los datos para la prueba
datos_prueba = df[
    ["Status", "Life expectancy"]
].dropna()

desarrollados = datos_prueba[
    datos_prueba["Status"] == "Developed"
]["Life expectancy"]

en_desarrollo = datos_prueba[
    datos_prueba["Status"] == "Developing"
]["Life expectancy"]

# Aplicar la prueba t de Welch
resultado_t = stats.ttest_ind(
    desarrollados,
    en_desarrollo,
    equal_var=False
)

promedio_desarrollados = desarrollados.mean()
promedio_en_desarrollo = en_desarrollo.mean()

# Mostrar los resultados
col1, col2, col3 = st.columns(3)

col1.metric(
    "Promedio países desarrollados",
    f"{promedio_desarrollados:.2f} años"
)

col2.metric(
    "Promedio países en desarrollo",
    f"{promedio_en_desarrollo:.2f} años"
)

col3.metric(
    "Estadístico t",
    f"{resultado_t.statistic:.2f}"
)

# Mostrar el valor p
if resultado_t.pvalue < 0.001:
    valor_p = "Menor que 0.001"
else:
    valor_p = f"{resultado_t.pvalue:.6f}"

st.write(f"**Valor p:** {valor_p}")

# Interpretación del resultado
if resultado_t.pvalue < 0.05:
    st.success(
        "Existe una diferencia estadísticamente significativa "
        "en la esperanza de vida promedio entre ambos grupos. "
        "En este conjunto de datos, los países desarrollados "
        "presentan un promedio mayor."
    )
else:
    st.info(
        "No se encontró una diferencia estadísticamente "
        "significativa entre los promedios de ambos grupos."
    )

st.caption(
    "Nota: esta prueba identifica diferencias entre los grupos, "
    "pero no demuestra que el nivel de desarrollo sea la causa "
    "de esas diferencias."
)





# Sección de hallazgos y recomendaciones
st.markdown("---")
st.header("4. Hallazgos y recomendaciones")

st.markdown("""
En este análisis se estudió la esperanza de vida de diferentes
países entre los años 2000 y 2015, teniendo en cuenta indicadores
relacionados con la salud, la educación y el desarrollo.

Uno de los resultados más importantes es la relación positiva
entre los años de escolaridad y la esperanza de vida. La
correlación obtenida en el análisis anterior fue de 0.752, lo
que indica que los países con mayores niveles de escolaridad
tienden a presentar una esperanza de vida más alta. Sin embargo,
esta relación no significa que la educación sea la única causa
de una mayor longevidad.

También se encontró una relación negativa entre la mortalidad
adulta y la esperanza de vida, con una correlación de -0.696.
Esto refleja que, cuando aumenta la mortalidad adulta, la
esperanza de vida generalmente tiende a disminuir.

La comparación estadística entre países desarrollados y países
en desarrollo mostró diferencias significativas en sus promedios
de esperanza de vida. Además, la evolución anual permite observar
cómo ha cambiado este indicador durante el periodo estudiado.

Estos resultados muestran la importancia de considerar diferentes
factores para comprender las condiciones de salud de una población.
Por eso, se recomienda fortalecer el acceso a la educación, mejorar
los servicios de salud y desarrollar estrategias de prevención
de enfermedades. También es importante continuar monitoreando
estos indicadores para identificar necesidades y orientar
mejor las decisiones relacionadas con el bienestar de la población.
""")





# Información complementaria
st.markdown("---")
st.header("5. Acerca del conjunto de datos")

col1, col2 = st.columns(2)

with col1:
    st.write("**Fuente de los datos:**")
    st.write(
        "Organización Mundial de la Salud (OMS), "
        "conjunto de datos de esperanza de vida."
    )

    st.write("**Periodo analizado:** 2000–2015")

with col2:
    st.write("**Registros originales:**", f"{len(df):,}")
    st.write("**Países incluidos:**", df["Country"].nunique())

st.markdown(
    "[Consultar el conjunto de datos en Kaggle]"
    "(https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who)"
)

st.caption(
    "Dashboard académico elaborado para analizar indicadores "
    "relacionados con la esperanza de vida."
)


