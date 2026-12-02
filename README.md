# Dashboard interactivo: Análisis de la esperanza de vida mundial

## Descripción del proyecto

Este proyecto consiste en el desarrollo de un dashboard interactivo utilizando Streamlit, con el propósito de explorar y comunicar los resultados del análisis de datos sobre la esperanza de vida mundial.

Se utiliza el conjunto de datos `Life Expectancy Data.csv`, que contiene información de diferentes países durante el periodo comprendido entre 2000 y 2015. A través del dashboard se pueden consultar indicadores, aplicar filtros y visualizar relaciones entre variables relacionadas con la esperanza de vida.

## Objetivo

Facilitar la exploración y comprensión de los datos mediante visualizaciones interactivas y resultados estadísticos presentados de una manera sencilla, dirigida también a personas que no tienen conocimientos técnicos en estadística.

## Contenido del dashboard

El dashboard incluye:

- Filtros interactivos por estado de desarrollo y año.
- Indicadores generales sobre los registros, el promedio y la desviación estándar.
- Tabla de datos que se actualiza según los filtros seleccionados.
- Visualizaciones sobre el estado de desarrollo, la escolaridad y la esperanza de vida.
- Prueba estadística para comparar la esperanza de vida entre grupos.
- Hallazgos y recomendaciones basados en los resultados del análisis.

## Tecnologías utilizadas

- Python.
- Streamlit.
- Pandas.
- NumPy.
- Matplotlib.
- Seaborn.
- SciPy.

## Archivos del proyecto

- `app.py`: código principal de la aplicación.
- `Life Expectancy Data.csv`: conjunto de datos utilizado.
- `requirements.txt`: dependencias necesarias para ejecutar el proyecto.
- `README.md`: documentación del proyecto.

## Instalación y ejecución

1. Clonar el repositorio:

   ```bash
   git clone https://github.com/OABo-byte/Tarea4_Dashboard.git
   ```

2. Ingresar a la carpeta del proyecto:

   ```bash
   cd Tarea4_Dashboard
   ```

3. Instalar las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

4. Ejecutar el dashboard:

   ```bash
   streamlit run app.py
   ```

## Fuente de los datos

Conjunto de datos: `Life Expectancy Data.csv`.

El análisis se enfoca en explorar los factores relacionados con la esperanza de vida y comunicar los resultados de forma clara mediante un dashboard interactivo.
