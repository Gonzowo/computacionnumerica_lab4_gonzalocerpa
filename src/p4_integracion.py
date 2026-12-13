"""Pregunta 4. Integra el caudal del Maule con Newton-Cotes por bloques."""

import csv
from fractions import Fraction
from pathlib import Path


DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "caudal_maule.csv"
RESULTS_DIR = DATA_FILE.parent.parent / "results"
SECONDS_PER_DAY = 86_400
CUBIC_METERS_PER_MM3 = 1_000_000
END_DAY = 12
COLBUN_CAPACITY_MM3 = 1544


def integrate_blocks(flows, weights, factor):
    """Devuelve cada bloque y su volumen en millones de m³."""
    width = len(weights) - 1
    blocks = []
    for start in range(0, END_DAY, width):
        weighted_flow = sum(weight * flows[start + i] for i, weight in enumerate(weights))
        volume = factor * SECONDS_PER_DAY * weighted_flow / CUBIC_METERS_PER_MM3
        blocks.append((start, start + width, volume))
    return blocks


def main():
    with DATA_FILE.open(encoding="utf-8", newline="") as file:
        flows = {int(row["t_dias"]): Fraction(row["caudal_m3_s"]) for row in csv.DictReader(file)}

    rules = (
        ("Trapecio", (1, 1), Fraction(1, 2)),
        ("Simpson 1/3", (1, 4, 1), Fraction(1, 3)),
        ("Simpson 3/8", (1, 3, 3, 1), Fraction(3, 8)),
        ("Newton-Cotes n = 4", (7, 32, 12, 32, 7), Fraction(2, 45)),
    )
    totals = {}
    volume_rows = []
    for i, (name, weights, factor) in enumerate(rules, 1):
        blocks = integrate_blocks(flows, weights, factor)
        totals[name] = sum(volume for _, _, volume in blocks)
        print(f"4.{i} {name}")
        for start, end, volume in blocks:
            print(f"    [{start}, {end}]: {volume:.4f} Mm³")
            volume_rows.append((name, "bloque", start, end, f"{volume:.4f}"))
        print(f"    Total: {totals[name]:.4f} Mm³")
        volume_rows.append((name, "total", 0, END_DAY, f"{totals[name]:.4f}"))

    base_volume = flows[-1] * END_DAY * SECONDS_PER_DAY / CUBIC_METERS_PER_MM3
    excess = totals["Simpson 1/3"] - base_volume
    percentage = 100 * excess / COLBUN_CAPACITY_MM3
    print(f"4.5 Volumen base: {base_volume:.4f} Mm³")
    print(f"    Exceso según Simpson 1/3: {excess:.4f} Mm³ ({percentage:.4f} % de Colbún)")

    RESULTS_DIR.mkdir(exist_ok=True)
    with (RESULTS_DIR / "p4_volumenes_integracion.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(("regla", "alcance", "inicio_dias", "fin_dias", "volumen_millones_m3"))
        writer.writerows(volume_rows)


if __name__ == "__main__":
    main()
