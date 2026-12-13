# Evaluación 4: Sistema frontal de junio 2023 en el Maule
Universidad Católica del Maule - Lab evaluado 4

### Autor:
Gonzalo Cerpa Salas
### Asignatura:
Computación Numérica Seccion 2
### Repositorio de GitHub:
[GitHub computacionnumerica_lab4_gonzalocerpa](https://github.com/Gonzowo/computacionnumerica_lab4_gonzalocerpa)

## Breve descripcion del repositorio y de donde salen los datos
Este repositorio analiza el sistema frontal que afectó a la region del Maule mediante interpolación, diferenciación e integración numérica.
Los datos fueron extraidos del archivo de laboratorio, aunque sus fuentes oficiales como la lluvia acumulada en Talca provienen del reanalisis ERA5 y el caudal medio diario del río Maule cerca de Constitución, del modelo GloFAS. Ambas series fueron estimaciones obtenidas mediante Open-Meteo. 
Para los calculos se usaron además la superficie de Talca publicada por la BCN y la capacidad del embalse Colbún informada por la DGA.

## Estructura de carpetas
El repositorio se divide en `data/` (CSV de las tablas 1 y 2), `src/` (scripts en Python estándar y Matplotlib), `results/` (tablas y gráficos generados) y los archivos principales en la raíz.

~~~text
computacionnumerica_lab4_gonzalocerpa/
├── README.md
├── informe.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── lluvia_talca.csv
│   └── caudal_maule.csv
├── src/
│   ├── p1_newton.py
│   ├── p2_vandermonde_lagrange.py
│   ├── p3_derivacion.py
│   ├── p4_integracion.py
│   └── p5_volumenes.py
└── results/
    └── (tablas CSV y gráficos PNG)
~~~

## Como ejecutar
### Requisitos
- Python 3.12 o superior
- Matplotlib

Para instalar las dependencias desde la raíz del repositorio:
`python -m pip install -r requirements.txt`

### Ejecucion
Ejecutar los scripts desde la carpeta raíz del proyecto:

~~~bash
python src/p1_newton.py
python src/p2_vandermonde_lagrange.py
python src/p3_derivacion.py
python src/p4_integracion.py
python src/p5_volumenes.py
~~~

Los resultados se muestran por terminal. Las tablas CSV y los gráficos PNG se guardan en `results/`.

## Uso de IA
Se utilizó ChatGPT-6.2 Sol esfuerzo medio (OpenAI) para:
- Transcripción de las tablas contenidas en el archivo PDF a formato CSV.
- Apoyo para la resolucion parcial y del formato Markdown de formulas.
- Generacion de codigo para la generacion de tablas, graficos y datos
- Consulta de dudas, verificacion y contraste con lo planteado de forma personal
