# Informe del Laboratorio 4: Sistema frontal en la region del Maule

## Pregunta 1 — Recuperar el dato perdido (Interpolación de Newton)

### 1.1

### 1.2

### 1.3

### 1.4

## Pregunta 2 — ¿Cuándo y cuánto fue el peak de la crecida? (Vandermonde y Lagrange)

### 2.1

### 2.2

### 2.3

### 2.4

## Pregunta 3 — Tasas de variación (Diferenciación numérica)

### 3.1

### 3.2

### 3.3

### 3.4

## Pregunta 4 — ¿Cuántos metros cúbicos evacuó el Maule? (Integración de Newton-Cotes por tramos)

### 4.1

### 4.2

### 4.3

### 4.4

### 4.5

## Pregunta 5 — Metros cúbicos llovidos sobre Talca y análisis crítico

### 5.1

### 5.2

### 5.3

### 5.4

## Prompts utilizados

| N° | Pregunta e inciso | Herramienta y modelo | Prompt (textual) | Qué usó de la respuesta | Cómo lo verificó |
| --- | --- | --- | --- | --- | --- |
| 1 | Preparación de datos | GPT-Sol 6.2 medio | puedes agregar a la carpeta data las tablas en csv? con encabezados y unidades | Los dos CSV generados con encabezados y unidades. | Revision manual de las tablas para confirmar que coinciden con los datos entregados |
| 2 | P1.1–P1.4 | GPT-Sol 6.2 medio | podrias explicarme como se responde cada sub problema del enunciado "problema 1"?  | La explicación paso a paso de los cuatro incisos y de las fórmulas usadas para calcular las diferencias divididas, aplicar la interpolación de Newton y estimar y comparar los errores. | Se contrasta con las formulas utilizadas en la evaluacion 4 de catedra |
| 3 | P1.1–P1.4 | GPT-Sol 6.2 medio | ahora necesito que crees el codigo necesario para resolver la pregunta numero 1 y sus subproblemas en base a las formulas planteadas anteriormente | La implementación en Python de las fórmulas de diferencias divididas, interpolación de Newton y cálculo de errores en `src/p1_newton.py`. | Se ejecutó el script y contrastó la estimación con un cálculo independiente mediante Lagrange |
