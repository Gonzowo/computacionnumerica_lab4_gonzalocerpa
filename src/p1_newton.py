"""Reconstruye la lluvia acumulada a las 48 h y analiza el error de Newton."""

import csv
from fractions import Fraction
from math import prod
from pathlib import Path


RAIN_FILE = Path(__file__).resolve().parents[1] / "data" / "lluvia_talca.csv"
RESULTS_DIR = RAIN_FILE.parent.parent / "results"
NODES = (39, 42, 45, 51, 54)
TARGET_TIME = 48
EXTRA_NODE = 57
RECOVERED_RAIN = Fraction("82.4")


def load_rainfall(path):
    """Lee las observaciones disponibles sin reemplazar el dato faltante."""
    with path.open(encoding="utf-8", newline="") as file:
        return {
            int(row["t_h"]): Fraction(row["lluvia_acumulada_mm"])
            for row in csv.DictReader(file)
            if row["lluvia_acumulada_mm"]
        }


def divided_differences(nodes, values):
    """Devuelve la tabla triangular organizada por columnas de orden creciente."""
    columns = [list(values)]
    for order in range(1, len(nodes)):
        previous = columns[-1]
        columns.append([
            (previous[i + 1] - previous[i]) / (nodes[i + order] - nodes[i])
            for i in range(len(nodes) - order)
        ])
    return columns


def evaluate_newton(t, nodes, coefficients):
    """Evalúa el polinomio de Newton en forma anidada."""
    value = coefficients[-1]
    for i in range(len(coefficients) - 2, -1, -1):
        value = coefficients[i] + (t - nodes[i]) * value
    return value


def format_number(value):
    if 0 < abs(value) < Fraction(1, 10_000):
        return f"{float(value):.4e}"
    return f"{float(value):.4f}"


def newton_expression(nodes, coefficients, argument):
    terms = [format_number(coefficients[0])]
    factors = []
    for node, coefficient in zip(nodes, coefficients[1:]):
        factors.append(f"({argument} - {node})")
        operator = "+" if coefficient >= 0 else "-"
        terms.append(f"{operator} ({abs(coefficient)}){''.join(factors)}")
    return " ".join(terms)


def output_divided_differences(nodes, columns):
    units = ["mm", "mm/h", "mm/h²", "mm/h³", "mm/h⁴"]
    headers = ["t (h)"] + [f"Orden {order} ({unit})" for order, unit in enumerate(units)]
    rows = []
    for i, node in enumerate(nodes):
        cells = [format_number(column[i]) if i < len(column) else "" for column in columns]
        rows.append([format_number(node), *cells])

    print("| " + " | ".join(headers) + " |")
    print("| " + " | ".join(["---:"] * len(headers)) + " |")
    for row in rows:
        print("| " + " | ".join(row) + " |")

    RESULTS_DIR.mkdir(exist_ok=True)
    with (RESULTS_DIR / "p1_diferencias_divididas.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(rows)


def main():
    rainfall = load_rainfall(RAIN_FILE)
    columns = divided_differences(NODES, [rainfall[node] for node in NODES])
    forward = [column[0] for column in columns]
    backward = [column[-1] for column in columns]
    reverse_nodes = NODES[::-1]
    estimate = evaluate_newton(TARGET_TIME, reverse_nodes, backward)
    forward_estimate = evaluate_newton(TARGET_TIME, NODES, forward)

    print("## 1.1 Diferencias divididas")
    print()
    print("D[i,0] = P(x_i). Para k ≥ 1, D[i,k] = (D[i+1,k-1] - D[i,k-1]) / (x_(i+k) - x_i).")
    print("Los intervalos entre nodos son 3 h, 3 h, 6 h y 3 h.")
    print(f"Ejemplo de orden 1: ({rainfall[42]:.4f} - {rainfall[39]:.4f}) mm "
          f"/ (42 - 39) h = {columns[1][0]:.4f} mm/h.")
    print()
    output_divided_differences(NODES, columns)

    print("\n## 1.2 Estimación a las 48 h")
    print()
    left_distance = TARGET_TIME - NODES[0]
    right_distance = NODES[-1] - TARGET_TIME
    print(f"Distancia a x₀: {left_distance:.4f} h. Distancia a x₄: {right_distance:.4f} h.")
    print("Se usa la forma regresiva porque 48 h está más cerca de x₄ = 54 h.")
    print(f"N(t) = {newton_expression(reverse_nodes, backward, 't')}")
    print(f"N(48) = {newton_expression(reverse_nodes, backward, '48')} ≈ {estimate:.4f} mm.")
    print(f"Forma progresiva: N(48) = {forward_estimate:.4f} mm.")
    print("Ambas formas representan el mismo polinomio de grado a lo sumo 4, único para los cinco nodos.")

    extended_nodes = (*NODES, EXTRA_NODE)
    extended = divided_differences(extended_nodes, [rainfall[node] for node in extended_nodes])
    fifth_difference = extended[-1][0]
    differences = [TARGET_TIME - node for node in NODES]
    estimated_error = fifth_difference * prod(differences)

    print("\n## 1.3 Estimación del error de interpolación")
    print()
    print(f"Nodo adicional: P({EXTRA_NODE} h) = {rainfall[EXTRA_NODE]:.4f} mm.")
    left, right = extended[-2]
    span = extended_nodes[-1] - extended_nodes[0]
    print(f"P[x₀,…,x₅] = ({right} - ({left})) mm/h⁴ / {span:.4f} h "
          f"= ({fifth_difference}) mm/h⁵.")
    factors = " × ".join(f"({difference:.4f})" for difference in differences)
    print("E_estimado = P[x₀,…,x₅] × ∏(48 - xᵢ), para i = 0,…,4.")
    print(f"E_estimado = ({fifth_difference}) mm/h⁵ × {factors} h⁵ "
          f"= {estimated_error:+.4f} mm.")

    real_error = RECOVERED_RAIN - estimate
    absolute_error = abs(real_error)
    relative_error = 100 * absolute_error / RECOVERED_RAIN

    print("\n## 1.4 Comparación con el dato recuperado")
    print()
    print(f"Error real con signo = P(48) - N(48) = ({RECOVERED_RAIN:.4f} - {estimate:.4f}) mm "
          f"= {real_error:+.4f} mm.")
    print(f"Error absoluto = |{real_error:+.4f}| mm = {absolute_error:.4f} mm.")
    print(f"Error relativo = ({absolute_error:.4f} mm / {RECOVERED_RAIN:.4f} mm) × 100 "
          f"= {relative_error:.4f} %.")
    print(f"El error estimado es {estimated_error:+.4f} mm (magnitud {abs(estimated_error):.4f} mm). "
          f"El error real es {real_error:+.4f} mm (magnitud {absolute_error:.4f} mm).")
    print(f"Tienen signos opuestos y sus magnitudes difieren en "
          f"{abs(absolute_error - abs(estimated_error)):.4f} mm.")
    print("El resto de Newton supone una quinta derivada continua en el intervalo de los nodos y 48 h. "
          "Los cambios bruscos de intensidad entre periodos secos y de lluvia hacen que esa suavidad "
          "no esté garantizada. El nodo de 57 h solo aporta una aproximación del resto.")
    print("\nLos resultados se calcularon con fracciones exactas y se redondearon al mostrarlos.")


if __name__ == "__main__":
    main()
