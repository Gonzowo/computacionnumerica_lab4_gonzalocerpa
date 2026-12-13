"""Pregunta 2. Estima el peak de la crecida con dos interpolantes."""

import csv
from datetime import datetime, timedelta, timezone
from fractions import Fraction
from math import prod, sqrt
from pathlib import Path

from matplotlib.figure import Figure


DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "caudal_maule.csv"
RESULTS_DIR = DATA_FILE.parent.parent / "results"


def vandermonde(nodes, values):
    """Resuelve el sistema de Vandermonde por eliminación gaussiana."""
    size = len(nodes)
    rows = [
        [Fraction(node**power) for power in range(size - 1, -1, -1)] + [value]
        for node, value in zip(nodes, values, strict=True)
    ]
    for col in range(size):
        pivot = max(range(col, size), key=lambda row: abs(rows[row][col]))
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for row in range(col + 1, size):
            factor = rows[row][col] / rows[col][col]
            rows[row] = [
                entry - factor * pivot_entry
                for entry, pivot_entry in zip(rows[row], rows[col], strict=True)
            ]

    coefficients = [Fraction(0)] * size
    for row in range(size - 1, -1, -1):
        known = sum(rows[row][col] * coefficients[col] for col in range(row + 1, size))
        coefficients[row] = (rows[row][-1] - known) / rows[row][row]
    return coefficients


def evaluate_polynomial(coefficients, t):
    value = 0
    for coefficient in coefficients:
        value = value * t + coefficient
    return value


def evaluate_lagrange(nodes, values, t):
    return sum(
        value * prod((t - other) / (node - other) for other in nodes if node != other)
        for node, value in zip(nodes, values, strict=True)
    )


def peak_date(origin, t):
    # Redondea la hora al minuto más cercano para presentar el peak.
    instant = origin + timedelta(minutes=round(float(t) * 24 * 60))
    return instant.strftime("%Y-%m-%d %H:%M GMT")


def save_peak_plot(nodes, values, models):
    figure = Figure(figsize=(8, 5), layout="constrained")
    axes = figure.subplots()
    for label, coefficients, first_day, peak_time in models:
        times = [first_day + (nodes[-1] - first_day) * i / 200 for i in range(201)]
        curve, = axes.plot(
            times, [evaluate_polynomial(coefficients, t) for t in times], label=label,
        )
        peak_flow = evaluate_polynomial(coefficients, peak_time)
        axes.scatter(
            [float(peak_time)], [float(peak_flow)], marker="D", color=curve.get_color(),
            zorder=4, label=f"Peak {label.lower()}: {float(peak_flow):.4f} m³/s",
        )

    axes.scatter(nodes, [float(value) for value in values], color="black", zorder=5,
                 label="Caudal medio diario")
    axes.set(
        title="Peak interpolado del río Maule",
        xlabel="Tiempo desde el 22 de junio (días)",
        ylabel="Caudal (m³/s)",
        xticks=nodes,
    )
    axes.legend()
    axes.grid(alpha=0.25)
    RESULTS_DIR.mkdir(exist_ok=True)
    figure.savefig(RESULTS_DIR / "p2_peak_maule.png", dpi=150)


def main():
    with DATA_FILE.open(encoding="utf-8", newline="") as file:
        records = {int(row["t_dias"]): row for row in csv.DictReader(file)}
    origin = datetime.fromisoformat(records[0]["fecha_gmt"]).replace(tzinfo=timezone.utc)
    nodes = (0, 1, 2, 3)
    values = [Fraction(records[t]["caudal_m3_s"]) for t in nodes]

    cubic = vandermonde(nodes, values)
    print("2.1 Coeficientes de Vandermonde desde t³ hasta el término constante")
    print(", ".join(f"{value:.4f}" for value in cubic))

    midpoint = Fraction(5, 2)
    value_vandermonde = evaluate_polynomial(cubic, midpoint)
    value_lagrange = evaluate_lagrange(nodes, values, midpoint)
    print(f"2.2 P₃(2,5) por Vandermonde = {value_vandermonde:.4f} m³/s")
    print(f"    P₃(2,5) por Lagrange    = {value_lagrange:.4f} m³/s")

    a, b, c = 3 * cubic[0], 2 * cubic[1], cubic[2]
    discriminant = b**2 - 4 * a * c
    radical = sqrt(discriminant)
    roots = sorted((-b + sign * radical) / (2 * a) for sign in (-1, 1))
    cubic_peak = next(t for t in roots if nodes[0] <= t <= nodes[-1] and 2 * a * t + b < 0)
    cubic_flow = evaluate_polynomial(cubic, cubic_peak)
    print(f"2.3 Raíces de P₃′ en días = {roots[0]:.4f}, {roots[1]:.4f}")
    print(f"    Peak cúbico: t = {cubic_peak:.4f} días, Q = {cubic_flow:.4f} m³/s")
    print(f"    Fecha aproximada: {peak_date(origin, cubic_peak)}")

    quadratic = vandermonde(nodes[1:], values[1:])
    quadratic_peak = -quadratic[1] / (2 * quadratic[0])
    quadratic_flow = evaluate_polynomial(quadratic, quadratic_peak)
    print("2.4 Coeficientes cuadráticos desde t² hasta el término constante")
    print(", ".join(f"{value:.4f}" for value in quadratic))
    print(f"    Peak cuadrático: t = {quadratic_peak:.4f} días, Q = {quadratic_flow:.4f} m³/s")
    print(f"    Fecha aproximada: {peak_date(origin, quadratic_peak)}")
    print(f"    Diferencia (cuadrático - cúbico): {(quadratic_peak - cubic_peak) * 24:.4f} h, "
          f"{quadratic_flow - cubic_flow:.4f} m³/s")
    save_peak_plot(nodes, values, (
        ("Cúbico", cubic, nodes[0], cubic_peak),
        ("Cuadrático", quadratic, nodes[1], quadratic_peak),
    ))


if __name__ == "__main__":
    main()
