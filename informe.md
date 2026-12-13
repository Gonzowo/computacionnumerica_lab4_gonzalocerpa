# Informe del Laboratorio 4: Sistema frontal en la region del Maule

### Autor:
Gonzalo Cerpa Salas
### Asignatura:
Computación Numérica

## Pregunta 1 — Recuperar el dato perdido

### 1.1

**Fórmula utilizada.** Diferencias divididas de Newton, $D_{i,0}=P(x_i)$ y $D_{i,k}=\frac{D_{i+1,k-1}-D_{i,k-1}}{x_{i+k}-x_i}$.

Se usan los nodos $x_0=39$, $x_1=42$, $x_2=45$, $x_3=51$ y $x_4=54$, con el tiempo expresado en horas. La columna de orden cero contiene la lluvia acumulada $P(x_i)$ y las demás se calculan mediante diferencias divididas.

$$
D_{i,0}=P(x_i),\qquad
D_{i,k}=\frac{D_{i+1,k-1}-D_{i,k-1}}{x_{i+k}-x_i},\qquad k\geq 1.
$$

Como los nodos no son equiespaciados, se usa la distancia entre los extremos en cada cálculo. Para la primera fila, los reemplazos son los siguientes.

$$
\begin{aligned}
D_{0,1} &= \frac{77{,}1000-74{,}4000}{42-39}
           = 0{,}9000\ \mathrm{mm/h},\\
D_{0,2} &= \frac{13/30-9/10}{45-39}
           = -\frac{7}{90}\ \mathrm{mm/h^2}
           \approx -0{,}0778\ \mathrm{mm/h^2},\\
D_{0,3} &= \frac{8/45-(-7/90)}{51-39}
           = \frac{23}{1080}\ \mathrm{mm/h^3}
           \approx 0{,}0213\ \mathrm{mm/h^3},\\
D_{0,4} &= \frac{-47/3240-23/1080}{54-39}
           = -\frac{29}{12150}\ \mathrm{mm/h^4}
           \approx -0{,}0024\ \mathrm{mm/h^4}.
\end{aligned}
$$

| $t$ (h) | Orden 0 (mm) | Orden 1 (mm/h) | Orden 2 (mm/h²) | Orden 3 (mm/h³) | Orden 4 (mm/h⁴) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 39,0000 | 74,4000 | 0,9000 | −0,0778 | 0,0213 | −0,0024 |
| 42,0000 | 77,1000 | 0,4333 | 0,1778 | −0,0145 | |
| 45,0000 | 78,4000 | 2,0333 | 0,0037 | | |
| 51,0000 | 90,6000 | 2,0667 | | | |
| 54,0000 | 96,8000 | | | | |


### 1.2

**Fórmula utilizada.** Interpolación de Newton en forma regresiva, $N_4(t)=D_{4,0}+\sum_{k=1}^{4}D_{4-k,k}\prod_{j=0}^{k-1}(t-x_{4-j})$.

El instante buscado está a $|48-39|=9{,}0000\ \mathrm{h}$ de $x_0$ y a $|48-54|=6{,}0000\ \mathrm{h}$ de $x_4$. Como está más cerca de $x_4$, se usa la forma regresiva de Newton, con el último coeficiente disponible de cada columna de la tabla.

$$
N_4(t)=D_{4,0}+\sum_{k=1}^{4}D_{4-k,k}\prod_{j=0}^{k-1}(t-x_{4-j}).
$$

Al sustituir los coeficientes, con $t$ expresado en horas y $N_4(t)$ en milímetros, se obtiene

$$
\begin{aligned}
N_4(t)={}&96{,}8000+\frac{31}{15}(t-54)
+\frac{1}{270}(t-54)(t-51)\\
&-\frac{47}{3240}(t-54)(t-51)(t-45)\\
&-\frac{29}{12150}(t-54)(t-51)(t-45)(t-42).
\end{aligned}
$$

$$
\begin{aligned}
N_4(48)={}&96{,}8000+\frac{31}{15}(-6)+\frac{1}{270}(-6)(-3)\\
&-\frac{47}{3240}(-6)(-3)(3)-\frac{29}{12150}(-6)(-3)(3)(6)\\
={}&82{,}9100\ \mathrm{mm}.
\end{aligned}
$$

La forma progresiva usa los coeficientes de la primera fila y da el mismo valor.

$$
\begin{aligned}
N_4(48)={}&74{,}4000+\frac{9}{10}(9)-\frac{7}{90}(9)(6)\\
&+\frac{23}{1080}(9)(6)(3)-\frac{29}{12150}(9)(6)(3)(-3)\\
={}&82{,}9100\ \mathrm{mm}.
\end{aligned}
$$

La lluvia acumulada estimada a las 00:00 del 24 de junio es de 82,9100 mm.

### 1.3

**Fórmula utilizada.** Término de orden 5 de Newton, $E_{\mathrm{estimado}}(48)=D_{0,5}\prod_{i=0}^{4}(48-x_i)$.

Al agregar $x_5=57\ \mathrm{h}$, con $P(57)=102{,}2000\ \mathrm{mm}$, se obtiene una segunda diferencia dividida de orden 4, $D_{1,4}=17/24300\ \mathrm{mm/h^4}$. Con ella se calcula la diferencia de orden 5.

$$
D_{0,5}=\frac{D_{1,4}-D_{0,4}}{x_5-x_0}
=\frac{17/24300-(-29/12150)}{57-39}
=\frac{1}{5832}\ \mathrm{mm/h^5}
\approx 1{,}7147\times 10^{-4}\ \mathrm{mm/h^5}.
$$

El error estimado se obtiene multiplicando ese coeficiente por los factores de los cinco nodos originales.

$$
\begin{aligned}
E_{\mathrm{estimado}}(48) &= D_{0,5}\prod_{i=0}^{4}(48-x_i)\\
&=\frac{1}{5832}(9)(6)(3)(-3)(-6)\ \mathrm{mm}\\
&=+0{,}5000\ \mathrm{mm}.
\end{aligned}
$$

El signo positivo sugiere sumar a la estimación de la lluvia acumulada en 0,5000 mm.

### 1.4

**Fórmulas utilizadas.** $E_{\mathrm{real}}=P(48)-N_4(48)$, $E_{\mathrm{absoluto}}=|E_{\mathrm{real}}|$ y $E_{\mathrm{relativo}}=\frac{E_{\mathrm{absoluto}}}{|P(48)|}\times100\,\%$.

Con el dato recuperado $P(48)=82{,}4000\ \mathrm{mm}$:

$$
\begin{aligned}
E_{\mathrm{real}} &= P(48)-N_4(48)
  =(82{,}4000-82{,}9100)\ \mathrm{mm}=-0{,}5100\ \mathrm{mm},\\
E_{\mathrm{absoluto}} &= |E_{\mathrm{real}}|
  =|-0{,}5100\ \mathrm{mm}|=0{,}5100\ \mathrm{mm},\\
E_{\mathrm{relativo}} &= \frac{E_{\mathrm{absoluto}}}{|P(48)|}\times 100\,\%
  =\frac{0{,}5100\ \mathrm{mm}}{82{,}4000\ \mathrm{mm}}\times 100\,\%
  \approx 0{,}6189\,\%.
\end{aligned}
$$

El error estimado ($+0{,}5000\ \mathrm{mm}$) y el real ($-0{,}5100\ \mathrm{mm}$) tienen signos opuestos y sus magnitudes difieren en 0,0100 mm.

La fórmula teórica del resto de Newton para un polinomio de grado 4 es

$$
P(48)-N_4(48)=\frac{P^{(5)}(\xi)}{5!}\prod_{i=0}^{4}(48-x_i),
\qquad 39<\xi<54.
$$

La fórmula supone que $P$ tiene una quinta derivada continua en el intervalo considerado. La intensidad de la lluvia puede cambiar bruscamente al comenzar o cesar la precipitación, y las observaciones discretas no permiten asegurar esa suavidad. Por ello, la diferencia de orden 5 del inciso 1.3 solo aproxima el factor $P^{(5)}(\xi)/5!$.

Ver la [tabla de diferencias divididas (CSV)](results/p1_diferencias_divididas.csv).

## Pregunta 2 — ¿Cuándo y cuánto fue el peak de la crecida? (Vandermonde y Lagrange)

### 2.1

**Fórmula utilizada.** Sistema de Vandermonde $A\mathbf{a}=\mathbf{q}$, donde la fila $i$ de $A$ es $(t_i^3,t_i^2,t_i,1)$ y $q_i=Q(t_i)$.

Se usan los nodos $t=0,1,2,3$ días, con origen el 22 de junio a las 00:00 GMT. Para $P_3(t)=a_3t^3+a_2t^2+a_1t+a_0$, al exigir $P_3(t_i)=Q(t_i)$ se obtiene el sistema de Vandermonde. Los caudales de la derecha se expresan en $\mathrm{m^3/s}$.

$$
\begin{bmatrix}
0&0&0&1\\
1&1&1&1\\
8&4&2&1\\
27&9&3&1
\end{bmatrix}
\begin{bmatrix}a_3\\a_2\\a_1\\a_0\end{bmatrix}
=
\begin{bmatrix}
1072{,}9900\\3442{,}5000\\5481{,}7700\\5210{,}9500
\end{bmatrix}.
$$

La primera fila da $a_0=1072{,}9900$. Después de sustituirlo en las otras tres ecuaciones, se elimina $a_1$ restando el doble y el triple de la ecuación para $t=1$ a las de $t=2$ y $t=3$, respectivamente.

$$
\begin{aligned}
a_3+a_2+a_1 &= 2369{,}5100,\\
6a_3+2a_2 &= 4408{,}7800-2(2369{,}5100)=-330{,}2400,\\
24a_3+6a_2 &= 4137{,}9600-3(2369{,}5100)=-2970{,}5700.
\end{aligned}
$$

Al restar tres veces la segunda ecuación de la tercera queda $6a_3=-1979{,}8500$. Por sustitución hacia atrás se obtiene

$$
P_3(t)=-329{,}9750t^3+824{,}8050t^2+1874{,}6800t+1072{,}9900.
$$

Cada coeficiente de $t^k$ tiene unidades de $(\mathrm{m^3/s})/\mathrm{día}^k$. El polinomio reproduce los cuatro caudales de entrada.

### 2.2

**Fórmula utilizada.** Interpolación de Lagrange, $P_3(t)=\sum_{i=0}^{3}Q(t_i)L_i(t)$, con $L_i(t)=\prod_{j\ne i}\frac{t-t_j}{t_i-t_j}$.

La forma de Lagrange usa $P_3(t)=\sum_{i=0}^{3}Q(t_i)L_i(t)$, donde $L_i(t)=\prod_{j\ne i}(t-t_j)/(t_i-t_j)$. Al sustituir los cuatro nodos:

$$
\begin{aligned}
P_3(t)={}&1072{,}9900\,\frac{(t-1)(t-2)(t-3)}{-6}\\
&+3442{,}5000\,\frac{t(t-2)(t-3)}{2}\\
&+5481{,}7700\,\frac{t(t-1)(t-3)}{-2}\\
&+5210{,}9500\,\frac{t(t-1)(t-2)}{6}.
\end{aligned}
$$

Para $t=2{,}5$ días, las bases de Lagrange valen $(1,-5,15,5)/16$. La evaluación de ambas expresiones da

$$
\begin{aligned}
P_{3,\mathrm{Lagrange}}(2{,}5)
&=\frac{1072{,}9900-5(3442{,}5000)+15(5481{,}7700)+5(5210{,}9500)}{16}\\
&\approx 5758{,}8619\ \mathrm{m^3/s},\\
P_{3,\mathrm{Vandermonde}}(2{,}5)
&=-329{,}9750(2{,}5)^3+824{,}8050(2{,}5)^2+1874{,}6800(2{,}5)+1072{,}9900\\
&\approx 5758{,}8619\ \mathrm{m^3/s}.
\end{aligned}
$$

La coincidencia verifica que las dos construcciones representan el mismo interpolante.

### 2.3

**Fórmulas utilizadas.** $P'_3(t)=3a_3t^2+2a_2t+a_1$ y $t_{\pm}=\frac{-2a_2\pm\sqrt{(2a_2)^2-12a_3a_1}}{6a_3}$ para resolver $P'_3(t)=0$.

Se deriva $P_3(t)$ y se iguala la derivada a cero. El resultado de la derivada se expresa en $(\mathrm{m^3/s})/\mathrm{día}$.

$$
P_3'(t)=-989{,}9250t^2+1649{,}6100t+1874{,}6800.
$$

Con la fórmula general para la ecuación cuadrática se obtienen las dos raíces:

$$
t_{\pm}=\frac{-1649{,}6100\pm\sqrt{(1649{,}6100)^2-4(-989{,}9250)(1874{,}6800)}}
{2(-989{,}9250)}
\quad\Longrightarrow\quad
t\approx -0{,}7755\ \mathrm{días},\quad t\approx 2{,}4419\ \mathrm{días}.
$$

La raíz negativa cae fuera de $[0,3]$. En la raíz interior, $P_3''(t)=-1979{,}8500t+1649{,}6100<0$, de modo que corresponde al máximo del interpolante en ese intervalo. Al sustituir la raíz sin redondearla:

$$
P_3(t^*)=-329{,}9750(t^*)^3+824{,}8050(t^*)^2+1874{,}6800t^*+1072{,}9900
\approx 5764{,}2986\ \mathrm{m^3/s}.
$$

La parte fraccionaria de $t^*$ equivale aproximadamente a 10 h y 36 min después del comienzo del día 2. Así, el peak cúbico se estima para el **24 de junio de 2023 a las 10:36 GMT**, con un caudal de **5764,2986 m³/s**. La hora surge de interpolar promedios diarios modelados.

### 2.4

**Fórmula utilizada.** Vértice del interpolante cuadrático, $t^*=-\frac{b_1}{2b_2}$, obtenido al igualar $P'_2(t)=2b_2t+b_1$ a cero.

Para $P_2(t)=b_2t^2+b_1t+b_0$ se usan los nodos S = $(1,2,3)$. Al restar las ecuaciones de nodos consecutivos se obtiene

$$
\begin{aligned}
3b_2+b_1 &= 5481{,}7700-3442{,}5000=2039{,}2700,\\
5b_2+b_1 &= 5210{,}9500-5481{,}7700=-270{,}8200.
\end{aligned}
$$

Al resolver y sustituir en $P_2(1)=3442{,}5000$ resulta $P_2(t)=-1155{,}0450t^2+5504{,}4050t-906{,}8600$, en $\mathrm{m^3/s}$.

$$
\begin{aligned}
P_2'(t)&=-2310{,}0900t+5504{,}4050,\\
t^*&=\frac{5504{,}4050}{2310{,}0900}\approx 2{,}3828\ \mathrm{días},\\
P_2(t^*)&=-1155{,}0450(t^*)^2+5504{,}4050t^*-906{,}8600
\approx 5650{,}9958\ \mathrm{m^3/s}.
\end{aligned}
$$

Como $P_2''(t)=-2310{,}0900\ (\mathrm{m^3/s})/\mathrm{día}^2<0$, el peak cuadrático ocurre aproximadamente el **24 de junio de 2023 a las 09:11 GMT**. Con las raíces sin redondear, ocurre **1,4197 h antes** que el cúbico y su caudal es **113,3027 m³/s menor**. Ambos peaks se obtienen por interpolación, porque el cúbico cae dentro de $[0,3]$ y el cuadrático dentro de $[1,3]$.

Ver el [gráfico de los peaks interpolados (PNG)](results/p2_peak_maule.png).

## Pregunta 3 — Tasas de variación (Diferenciación numérica)

### 3.1

**Fórmula utilizada.** Diferencia central de tres puntos, $P'(t)\approx\frac{P(t+h)-P(t-h)}{2h}$, con $h=3\ \mathrm{h}$.

La fórmula central de tres puntos con $h=3\ \mathrm{h}$ usa los valores a ambos lados de $t$.

$$
P'(t)\approx \frac{P(t+3)-P(t-3)}{2(3\ \mathrm{h})}.
$$

| $t$ (h) | $P(t-3)$ (mm) | $P(t+3)$ (mm) | Diferencia (mm) | $P'(t)$ (mm/h) |
| ---: | ---: | ---: | ---: | ---: |
| 6,0000 | 1,4000 | 23,6000 | 22,2000 | 3,7000 |
| 18,0000 | 36,7000 | 53,0000 | 16,3000 | 2,7167 |
| 30,0000 | 55,8000 | 70,7000 | 14,9000 | 2,4833 |
| 54,0000 | 90,6000 | 102,2000 | 11,6000 | 1,9333 |
| 78,0000 | 122,7000 | 149,7000 | 27,0000 | 4,5000 |

Por ejemplo, $P'(78)\approx (149{,}7000-122{,}7000)\ \mathrm{mm}/(6\ \mathrm{h})=4{,}5000\ \mathrm{mm/h}$. Es la mayor intensidad entre los instantes evaluados y corresponde al **25 de junio a las 06:00**.

### 3.2

**Fórmula utilizada.** Diferencia central con $h=1\ \mathrm{h}$, $P'(78)\approx\frac{P(79)-P(77)}{2\ \mathrm{h}}$.

Con el registro adicional de las 77 y 79 h, el paso se reduce a $h=1\ \mathrm{h}$.

$$
P'(78)\approx\frac{P(79)-P(77)}{2(1\ \mathrm{h})}
=\frac{(148{,}7000-141{,}5000)\ \mathrm{mm}}{2\ \mathrm{h}}
=3{,}6000\ \mathrm{mm/h}.
$$

Este valor es **0,9000 mm/h menor** que el obtenido con $h=3\ \mathrm{h}$. El paso de 1 h representa mejor la intensidad alrededor de las 06:00 porque promedia un intervalo de 2 h, frente al intervalo de 6 h del otro cálculo. Además, si $P$ es suficientemente suave en ese tramo, el error de truncamiento de la fórmula central es de orden $O(h^2)$.

### 3.3

**Fórmula utilizada.** Tasa volumétrica $\dot V=i_{\max}A$, con la intensidad en $\mathrm{m/h}$ y el área en $\mathrm{m^2}$.

Se multiplica la intensidad máxima del inciso 3.1 por la superficie de Talca. Como $1\ \mathrm{mm}=10^{-3}\ \mathrm{m}$ y $232\ \mathrm{km^2}=232\,000\,000\ \mathrm{m^2}$:

$$
\dot V=iA
=4{,}5000\ \frac{\mathrm{mm}}{\mathrm{h}}
\left(10^{-3}\ \frac{\mathrm{m}}{\mathrm{mm}}\right)
(232\,000\,000\ \mathrm{m^2})
=1\,044\,000{,}0000\ \mathrm{m^3/h}.
$$

La conversión supone que la intensidad estimada para Talca se aplica de manera uniforme a toda la comuna.

### 3.4

**Fórmula utilizada.** Diferencia central de tres puntos, $Q'(t)\approx\frac{Q(t+h)-Q(t-h)}{2h}$, con $h=1\ \text{día}$.

Para el caudal se usa el mismo esquema central con $h=1$ día.

$$
Q'(t)\approx\frac{Q(t+1)-Q(t-1)}{2\ \mathrm{días}}.
$$

| $t$ (días) | $Q(t-1)$ (m³/s) | $Q(t+1)$ (m³/s) | Diferencia (m³/s) | $Q'(t)$ ((m³/s)/día) |
| ---: | ---: | ---: | ---: | ---: |
| 1,0000 | 1072,9900 | 5481,7700 | 4408,7800 | 2204,3900 |
| 2,0000 | 3442,5000 | 5210,9500 | 1768,4500 | 884,2250 |
| 3,0000 | 5481,7700 | 3530,8300 | −1950,9400 | −975,4700 |
| 4,0000 | 5210,9500 | 2414,4600 | −2796,4900 | −1398,2450 |
| 5,0000 | 3530,8300 | 1980,5300 | −1550,3000 | −775,1500 |
| 6,0000 | 2414,4600 | 1658,5900 | −755,8700 | −377,9350 |
| 7,0000 | 1980,5300 | 1457,8100 | −522,7200 | −261,3600 |

Por ejemplo, $Q'(1)\approx(5481{,}7700-1072{,}9900)\,(\mathrm{m^3/s})/(2\ \mathrm{días})=2204{,}3900\ (\mathrm{m^3/s})/\mathrm{día}$. El ascenso más rápido de la tabla ocurre el **23 de junio** ($t=1$) y el descenso más rápido, el **26 de junio** ($t=4$). El signo pasa de positivo a negativo entre el **24 y el 25 de junio** ($t=2$ y $t=3$), el intervalo donde caen ambos peaks de la Pregunta 2.

Ver las tablas de [intensidad de lluvia (CSV)](results/p3_intensidad_lluvia.csv) y [variación del caudal (CSV)](results/p3_variacion_caudal.csv), y el [gráfico de la variación del caudal (PNG)](results/p3_variacion_caudal.png).

## Pregunta 4 — ¿Cuántos metros cúbicos evacuó el Maule? (Integración de Newton-Cotes por tramos)

En los incisos siguientes, $Q_i=Q(i)$ está en $\mathrm{m^3/s}$ y el paso de integración es $h=86\,400\ \mathrm{s}$. Cada fórmula da un volumen en $\mathrm{m^3}$, que se divide por $10^6$ para expresarlo en $\mathrm{Mm^3}$. Los totales se calculan antes de redondear cada tramo o bloque.

### 4.1

**Fórmula utilizada.** Regla compuesta del trapecio, $V=\sum_{i=0}^{11}\frac{h}{2}(Q_i+Q_{i+1})$.

Se aplica la regla del trapecio a cada uno de los 12 tramos y luego se suman los volúmenes.

$$
T_i=\frac{h}{2}(Q_i+Q_{i+1}),\qquad
V_{\mathrm{trapecio}}=\sum_{i=0}^{11}T_i.
$$

Para el primer tramo, $T_0=\frac{86\,400}{2}(1072{,}9900+3442{,}5000)/10^6\approx195{,}0692\ \mathrm{Mm^3}$.

| Tramo (días) | Volumen (Mm³) |
| :--- | ---: |
| [0, 1] | 195,0692 |
| [1, 2] | 385,5285 |
| [2, 3] | 461,9255 |
| [3, 4] | 377,6449 |
| [4, 5] | 256,8365 |
| [5, 6] | 189,8636 |
| [6, 7] | 157,2100 |
| [7, 8] | 134,6285 |
| [8, 9] | 120,4096 |
| [9, 10] | 116,8845 |
| [10, 11] | 125,7047 |
| [11, 12] | 130,5495 |
| **Total** | **2652,2549** |

El tramo con mayor volumen estimado por trapecio es $[2,3]$, que coincide con el intervalo del peak interpolado.

### 4.2

**Fórmula utilizada.** Simpson 1/3 por bloque, $S_i=\frac{h}{3}(Q_i+4Q_{i+1}+Q_{i+2})$.

Simpson 1/3 usa seis bloques de dos tramos.

$$
S_i=\frac{h}{3}(Q_i+4Q_{i+1}+Q_{i+2}),\qquad i=0,2,4,6,8,10.
$$

Para el primer bloque, $S_0=\frac{86\,400}{3}[1072{,}9900+4(3442{,}5000)+5481{,}7700]/10^6\approx585{,}3531\ \mathrm{Mm^3}$.

| Bloque (días) | Volumen (Mm³) |
| :--- | ---: |
| [0, 2] | 585,3531 |
| [2, 4] | 859,8643 |
| [4, 6] | 436,8730 |
| [6, 8] | 290,0938 |
| [8, 10] | 234,7724 |
| [10, 12] | 259,1726 |
| **Total** | **2666,1292** |

Con Simpson 1/3, el bloque $[2,4]$ aporta el mayor volumen de los seis.

### 4.3

**Fórmula utilizada.** Simpson 3/8 por bloque, $C_i=\frac{3h}{8}(Q_i+3Q_{i+1}+3Q_{i+2}+Q_{i+3})$.

Simpson 3/8 usa cuatro bloques de tres tramos.

$$
C_i=\frac{3h}{8}(Q_i+3Q_{i+1}+3Q_{i+2}+Q_{i+3}),\qquad i=0,3,6,9.
$$

Para el primer bloque, la sustitución es

$$
C_0=\frac{3(86\,400)}{8}\,
\frac{1072{,}9900+3(3442{,}5000)+3(5481{,}7700)+5210{,}9500}{10^6}
\approx1071{,}0387\ \mathrm{Mm^3}.
$$

| Bloque (días) | Volumen (Mm³) |
| :--- | ---: |
| [0, 3] | 1071,0387 |
| [3, 6] | 810,8861 |
| [6, 9] | 410,1574 |
| [9, 12] | 374,1325 |
| **Total** | **2666,2148** |

El total de Simpson 3/8 es muy cercano al que da Simpson 1/3, aunque las dos reglas agrupan los tramos de manera distinta.

### 4.4

**Fórmula utilizada.** Regla cerrada de Newton-Cotes con $n=4$, $B_i=\frac{2h}{45}(7Q_i+32Q_{i+1}+12Q_{i+2}+32Q_{i+3}+7Q_{i+4})$.

La regla cerrada de Newton-Cotes con $n=4$ usa tres bloques de cuatro tramos y cinco nodos por bloque.

$$
B_i=\frac{2h}{45}(7Q_i+32Q_{i+1}+12Q_{i+2}+32Q_{i+3}+7Q_{i+4}),
\qquad i=0,4,8.
$$

Para el primer bloque, la sustitución es

$$
\begin{aligned}
B_0={}&\frac{2(86\,400)}{45\cdot10^6}
\big[7(1072{,}9900)+32(3442{,}5000)+12(5481{,}7700)\\
&\qquad+32(5210{,}9500)+7(3530{,}8300)\big]
\approx1439{,}6866\ \mathrm{Mm^3}.
\end{aligned}
$$

| Bloque (días) | Volumen (Mm³) |
| :--- | ---: |
| [0, 4] | 1439,6866 |
| [4, 8] | 725,8538 |
| [8, 12] | 494,4228 |
| **Total** | **2659,9633** |

El bloque $[0,4]$, que incluye los días de la crecida, aporta más de la mitad del volumen estimado con esta regla.

### 4.5

**Fórmulas utilizadas.** $V_{\mathrm{base}}=Q_{\mathrm{base}}\Delta t$, $V_{\mathrm{exceso}}=V_{\mathrm{Simpson}}-V_{\mathrm{base}}$ y $\frac{V_{\mathrm{exceso}}}{V_{\text{Colbún}}}\times100\,\%$, con los volúmenes en unidades consistentes.

El volumen base corresponde a un caudal constante de $268{,}1500\ \mathrm{m^3/s}$ durante los 12 días. Se resta del total de Simpson 1/3 y se compara el exceso con los $1544{,}0000\ \mathrm{Mm^3}$ de capacidad de Colbún.

$$
\begin{aligned}
V_{\mathrm{base}}&=\frac{268{,}1500(12)(86\,400)}{10^6}
\approx278{,}0179\ \mathrm{Mm^3},\\
V_{\mathrm{exceso}}&=V_{\mathrm{Simpson\ 1/3}}-V_{\mathrm{base}}
\approx(2666{,}1292-278{,}0179)\ \mathrm{Mm^3}
=2388{,}1113\ \mathrm{Mm^3},\\
\frac{V_{\mathrm{exceso}}}{V_{\text{Colbún}}}\times100\,\%
&\approx\frac{2388{,}1113}{1544{,}0000}\times100\,\%
\approx154{,}6704\,\%.
\end{aligned}
$$

El volumen atribuido al exceso sobre el caudal base equivale al **154,6704 % de la capacidad del embalse Colbún**.

Ver la [tabla de volúmenes por bloque y por regla (CSV)](results/p4_volumenes_integracion.csv).

## Pregunta 5 — Metros cúbicos llovidos sobre Talca y análisis crítico

### 5.1

**Fórmulas utilizadas.** Volumen llovido $V=\Delta P\,A$ con $\Delta P$ en metros y equivalencia $N=V/V_{\mathrm{piscina}}$.

La lluvia acumulada en los cuatro días fue $P(96)-P(0)=155{,}8000\ \mathrm{mm}$. El volumen se obtiene al multiplicar esa altura de agua, expresada en metros, por la superficie de Talca. Como $1\ \mathrm{mm}=10^{-3}\ \mathrm{m}$ y $1\ \mathrm{km^2}=10^6\ \mathrm{m^2}$, resulta

$$
\begin{aligned}
V&=\Delta P\,A\\
&=(155{,}8000\ \mathrm{mm})
\left(10^{-3}\ \frac{\mathrm{m}}{\mathrm{mm}}\right)
(232\ \mathrm{km^2})
\left(10^6\ \frac{\mathrm{m^2}}{\mathrm{km^2}}\right)\\
&=36\,145\,600{,}0000\ \mathrm{m^3}.
\end{aligned}
$$

Al dividir por la capacidad de una piscina olímpica se obtiene

$$
N=\frac{V}{2500\ \mathrm{m^3/piscina}}
=\frac{36\,145\,600{,}0000\ \mathrm{m^3}}{2500\ \mathrm{m^3/piscina}}
=14\,458{,}2400\ \text{piscinas}.
$$

Este volumen supone que la altura de lluvia del registro de Talca se distribuye uniformemente sobre la comuna.

### 5.2

**Fórmulas utilizadas.** Diferencias de acumulados $L_{23}=P(48)-P(24)$ y $L_{24}=P(72)-P(48)$.

La lluvia de cada día es la diferencia entre el acumulado a las 00:00 del día siguiente y el acumulado al comenzar ese día.

$$
L_{23}=P(48)-P(24),\qquad L_{24}=P(72)-P(48).
$$

Se usan $P(24)=54{,}6000\ \mathrm{mm}$ y $P(72)=114{,}8000\ \mathrm{mm}$. Primero se sustituye $P(48)$ por los $82{,}9100\ \mathrm{mm}$ estimados en la Pregunta 1 y luego por los $82{,}4000\ \mathrm{mm}$ del dato recuperado.

| Día | Con $P(48)$ estimado (mm) | Con $P(48)$ recuperado (mm) | Cambio (recuperado menos estimado, en mm) |
| :--- | ---: | ---: | ---: |
| 23 de junio | $82{,}9100-54{,}6000=28{,}3100$ | $82{,}4000-54{,}6000=27{,}8000$ | −0,5100 |
| 24 de junio | $114{,}8000-82{,}9100=31{,}8900$ | $114{,}8000-82{,}4000=32{,}4000$ | +0,5100 |

El dato recuperado reduce la lluvia asignada al día 23 en 0,5100 mm y aumenta la del día 24 en la misma cantidad. El total de los dos días sigue siendo $P(72)-P(24)=60{,}2000\ \mathrm{mm}$, porque $P(48)$ se cancela al sumar las diferencias.

### 5.3

**Fórmula utilizada.** Teorema Fundamental del Cálculo, $\int_0^{96\,\mathrm{h}}i(t)\,\mathrm{d}t=P(96)-P(0)$, con $i(t)=P'(t)$.

La intensidad $i(t)$ es la derivada del acumulado $P(t)$. Por el Teorema Fundamental del Cálculo, integrar esta intensidad recupera el cambio del acumulado en el intervalo.

$$
\begin{aligned}
\int_0^{96\,\mathrm{h}} i(t)\,\mathrm{d}t
&=\int_0^{96\,\mathrm{h}} P'(t)\,\mathrm{d}t\\
&=P(96)-P(0)=(155{,}8000-0{,}0000)\ \mathrm{mm}\\
&=155{,}8000\ \mathrm{mm}.
\end{aligned}
$$

En la Pregunta 3 se aproximó $P'(t)$ con diferencias centrales para pasar de lluvia acumulada en mm a intensidad en mm/h. Aquí, al integrar la intensidad en horas, se recuperan los mm acumulados. En la Pregunta 4 se aplica la misma relación entre una tasa y su acumulado: se integra el caudal en $\mathrm{m^3/s}$ respecto del tiempo en segundos para obtener el volumen en $\mathrm{m^3}$.

### 5.4

**Órdenes de error utilizados.** Para un caudal suave, el orden del error compuesto es $O(h^2)$ en trapecio, $O(h^4)$ en ambas reglas de Simpson y $O(h^6)$ en Newton-Cotes con $n=4$.

Elegiría el volumen del trapecio, **2652,2549 Mm³**, porque cada tramo tarda un día y usa solo dos promedios diarios seguidos.
Los promedios diarios no permiten conocer la evolución del caudal dentro de cada día, por lo que el mayor orden formal no garantiza una mejor estimación para estos datos.

Ver la [tabla comparativa de lluvia diaria (CSV)](results/p5_lluvia_diaria.csv).

## Prompts utilizados

| N° | Pregunta e inciso | Herramienta y modelo | Prompt (textual) | Qué usó de la respuesta | Cómo lo verificó |
| --- | --- | --- | --- | --- | --- |
| 1 | Preparación de datos | GPT-Sol 6.2 medio | puedes agregar a la carpeta data las tablas en csv? con encabezados y unidades | Los dos CSV generados con encabezados y unidades. | Revision manual de las tablas para confirmar que coinciden con los datos entregados |
| 2 | P1.1–P1.4 | GPT-Sol 6.2 medio | podrias explicarme comenzar el primer sub problema del enunciado problema 1? | La explicación paso a paso de los cuatro incisos y de las fórmulas usadas para calcular las diferencias divididas, aplicar la interpolación de Newton y estimar y comparar los errores. | Se contrasta con las formulas utilizadas en la evaluacion 4 de catedra |
| 3 | P1.1–P1.4 | GPT-Sol 6.2 medio | ahora necesito que crees el codigo necesario para resolver la pregunta numero 1 en considerando sus subproblemas | La implementación en Python de las diferencias divididas, la interpolación de Newton y la estimación y comparación de errores. | Codex ejecutó el script y contrastó la estimación de P(48) con un cálculo independiente mediante Lagrange. |
| 4 | P1.1–P1.4 | GPT-Sol 6.2 medio | quiero construir la tabla de diferencias con los nodos 39-42-45-51-54 (horas), puedes revisar como tome los coeficientes de la tabla y comparar el error estimado con el real? | 	La revisión de los coeficientes de Newton para estimar la lluvia a las 48 h y la comparación entre el error estimado y el error real. | Codex comprobó que las formas progresiva y regresiva dan 82,9100 mm. Al comparar con el dato recuperado de 82,4000 mm, obtuvo un error real de −0,5100 mm frente al error estimado de +0,5000 mm. |
| 5 | P2.1–P2.4 | GPT-Sol 6.2 medio | ayudame a implementar en Python la pregunta 2. ya se que debo resolver el sistema de vandermonde, comprobar el cubico y derivar los interpolantes para encontrar sus peaks. quiero que el script tambien lea el caudal desde el CSV y exporte una tabla con los peaks y un gráfico con los datos y las curvas dentro de sus intervalos | El código para calcular el instante y el caudal máximo de los interpolantes cúbico y cuadrático, los resultados mostrados en la terminal y el gráfico que compara ambos peaks. | Codex comprobó que los interpolantes reproducen los caudales de sus nodos y que Vandermonde y Lagrange dan el mismo valor en t = 2,5 días: 5758,8619 m³/s. |
| 6 | P2.1–P2.4,| GPT-Sol 6.2 medio | quiero verificar el cubico comparandolo con lagrange en t = 2,5. puedes verificar qué raiz corresponde a cada peak solo para verificar? hazlo de manera independiente | La revisión del sistema, la comparación con Lagrange y el criterio para seleccionar el máximo de cada polinomio. | Sustituyo los nodos en los polinomios, comparo las dos fórmulas cúbicas en t = 2,5 y compruebo que cada peak cae dentro del intervalo, anula la primera derivada y tiene segunda derivada negativa. Convierto la fracción de dias a horas y minutos. |
| 7 | P3.1–P3.4 | GPT-Sol 6.2 medio | ayudame a escribir el script de la pregunta 3 usando la formula central de tres puntos. aplica h = 3 h para la lluvia h = 1 h al repetir el calculo en t = 78 h y h = 1  para el caudal. Guarda en la carpeta results las tablas de p(prima) y q(prima)y un gráfico de q(prima) con una línea en cero para analizar el cambio de signo. | La función de diferencia central, la conversión de la intensidad máxima a m³/h y la exportación de las tasas. | Recalcularía P′(78) con ambos pasos a partir del CSV y comprobaría la conversión de unidades y los signos de Q′ en los días 2 y 3. |
| 8 | P3.1–P3.4 | GPT-Sol 6.2 medio | Voy a aplicar la formula de la captura de pantalla que te envie, con h = 3 para la lluvia y h = 1 para el caudal. en t = 78 h voy a repetir el cálculo con h = 1 h. me ayudas a revisar los reemplazos, la conversión a m(cubicos)/h sobre talca y si es que lo que plantee del cambio de signo de Q(prima)de(t) es correcto? | La revisión de los valores a cada lado del punto, la conversión de intensidad a volumen por hora y la interpretación del signo de Q′. | Recalculo P′(78) con ambos pasos usando el CSV, verifico la conversión de mm a m y de km² a m², y compruebo los signos de Q′ en los días 2 y 3. |
| 9 | P4.1–P4.5 | GPT-Sol 6.2 medio | ayudame a programar la pregunta 4 con trapecio, Simpson 1/3, Simpson 3/8 y newton-cotes cerrada con n = 4. considera usar h = 86 400 s. calcula tambien el exceso sobre el caudal base con Simpson 1/3. asegurate que el resultado se exporte a la carpeta resultados una tabla de volumenes por bloque y un gr<fico que compare los cuatro totales en mm(cubicos). | La implementación de los pesos y bloques, el cálculo del exceso y la comparación de los volúmenes. | Calcularía a mano el primer bloque de cada regla, comprobaría que cada método cubre los 12 tramos y recalcularía el exceso y su porcentaje respecto de Colbún. |
| 10 | P4.1–P4.5 | GPT-Sol 6.2 medio | si uso h = 86 400 en simpson 1/3, 3/8, y al sumar los volumenes antes de redondear. puedes verificar los pesos de cada regla y comprobar cuanto representa? y con colbun el exceso que obtengo al restar el caudal base al resultado de Simpson 1/3? | La revisión de los pesos y los bloques, la conversión a Mm³ y el cálculo del porcentaje respecto de Colbún. | Calculo a mano el primer bloque de cada regla, compruebo que cada conjunto de bloques cubra los 12 tramos y recalculo el volumen base, el exceso y el porcentaje con los valores sin redondear. |
| 11 | P5.1–P5.4 | GPT-Sol 6.2 medio | ayudame a implementar la pregunta 5 reutilizando el P(48) calculado por Newton y los volumenes de la pregunta 4. Convierte la lluvia acumulada a m(cubicos) y piscinas olimpicas como pide el documento, y calcula la lluvia del 23 y 24 de junio con el dato estimado y el recuperado. Guarda en la carpeta resultados una tabla y un grafico de barras que comparen la lluvia diaria en ambos casos. | La reutilización de los resultados previos, las conversiones de volumen y la comparación visual de los acumulados diarios. | Verificaría a mano la conversión de mm a m³ y a piscinas. También comprobaría que la suma de las lluvias de ambos días es P(72)−P(24) tanto con el dato estimado como con el recuperado. |
| 12 | P5.1–P5.4 | GPT-Sol 6.2 medio | al convertir P(96)−P(0) a metros, multiplicarlo por la superficie de talca y usar las dos versiones de P(48), me ayudas a verificar las unidades y ayudarme a explicar por que un método de integración de mayor orden no garantiza una mejor estimacion forzosamente?? | La revisión de la conversión a volumen y piscinas, la comparación de lluvias diarias y la interpretación de los órdenes de error para promedios diarios. | Recalculo el volumen a partir de la altura de lluvia y el área, y verifico que los dos totales diarios sumen P(72)−P(24) con ambas versiones de P(48). Contrasto los órdenes de error con los apuntes y reviso cómo define el enunciado los datos de caudal. |
| 13 | P1.1–P5.4 | GPT-Sol 6.2 medio | podrias ayudarme a incluir al principio de cada inciso, la formula principal utilizada en la resolucion de las mismas? | La identificación y presentación de la fórmula principal al comienzo de cada inciso, antes de reemplazar los valores. | Se comprobó que los 21 incisos comienzan con su fórmula o criterio. |